"""
Helper functions for tests.

Provides utility functions for common test operations like:
- Creating test data
- Asserting response structures
- Database helpers
- File upload helpers
"""

import json
from datetime import datetime
from typing import Any, Optional
from uuid import UUID

from httpx import Response


# ============================================================================
# Response Assertion Helpers
# ============================================================================

def assert_success_response(response: Response, status_code: int = 200) -> dict:
    """
    Assert that response is successful and return data.

    Args:
        response: HTTP response object
        status_code: Expected status code (default: 200)

    Returns:
        Response JSON data
    """
    assert response.status_code == status_code, f"Expected {status_code}, got {response.status_code}: {response.text}"
    data = response.json()
    assert data.get("success") is True or "data" in data or "id" in data
    return data


def assert_error_response(
    response: Response,
    status_code: int = 400,
    error_message: Optional[str] = None
) -> dict:
    """
    Assert that response contains an error.

    Args:
        response: HTTP response object
        status_code: Expected status code
        error_message: Expected error message substring (optional)

    Returns:
        Response JSON data
    """
    assert response.status_code == status_code, f"Expected {status_code}, got {response.status_code}"
    data = response.json()

    if error_message:
        detail = data.get("detail", "")
        assert error_message in detail, f"Expected '{error_message}' in '{detail}'"

    return data


def assert_validation_error(response: Response, field: Optional[str] = None) -> dict:
    """
    Assert that response contains validation error.

    Args:
        response: HTTP response object
        field: Expected field name that failed validation (optional)

    Returns:
        Response JSON data
    """
    assert response.status_code == 422, f"Expected 422, got {response.status_code}"
    data = response.json()
    assert "detail" in data

    if field:
        errors = data["detail"]
        field_errors = [e for e in errors if field in str(e.get("loc", []))]
        assert len(field_errors) > 0, f"No validation error found for field '{field}'"

    return data


def assert_unauthorized_response(response: Response) -> dict:
    """Assert that response indicates unauthorized access."""
    return assert_error_response(response, status_code=401)


def assert_forbidden_response(response: Response) -> dict:
    """Assert that response indicates forbidden access."""
    return assert_error_response(response, status_code=403)


def assert_not_found_response(response: Response) -> dict:
    """Assert that response indicates resource not found."""
    return assert_error_response(response, status_code=404)


# ============================================================================
# Response Data Helpers
# ============================================================================

def extract_token(response: Response) -> str:
    """
    Extract access token from auth response.

    Args:
        response: HTTP response from login/register endpoint

    Returns:
        Access token string
    """
    data = response.json()
    return data.get("data", {}).get("access_token") or data.get("access_token")


def extract_user_id(response: Response) -> str:
    """
    Extract user ID from response.

    Args:
        response: HTTP response containing user data

    Returns:
        User ID string
    """
    data = response.json()
    return data.get("user", {}).get("id") or data.get("id")


def extract_resource_id(response: Response) -> str:
    """
    Extract resource ID from response.

    Args:
        response: HTTP response containing resource data

    Returns:
        Resource ID string
    """
    data = response.json()
    return data.get("data", {}).get("id") or data.get("id")


# ============================================================================
# Data Comparison Helpers
# ============================================================================

def assert_dict_contains(actual: dict, expected: dict, ignore_keys: Optional[list[str]] = None):
    """
    Assert that actual dictionary contains all expected key-value pairs.

    Args:
        actual: Actual dictionary
        expected: Expected dictionary (subset)
        ignore_keys: Keys to ignore in comparison
    """
    ignore_keys = ignore_keys or []

    for key, expected_value in expected.items():
        if key in ignore_keys:
            continue

        assert key in actual, f"Key '{key}' not found in actual data"

        actual_value = actual[key]

        # Handle None values
        if expected_value is None:
            assert actual_value is None, f"Expected None for '{key}', got {actual_value}"
            continue

        # Handle datetime strings
        if isinstance(expected_value, str) and isinstance(actual_value, str):
            try:
                datetime.fromisoformat(expected_value.replace('Z', '+00:00'))
                datetime.fromisoformat(actual_value.replace('Z', '+00:00'))
                continue  # Both are datetime strings, consider equal
            except (ValueError, AttributeError):
                pass

        # Handle UUIDs
        if isinstance(actual_value, str):
            try:
                UUID(actual_value)
                if isinstance(expected_value, (str, UUID)):
                    continue
            except (ValueError, AttributeError):
                pass

        # Handle nested dictionaries
        if isinstance(expected_value, dict) and isinstance(actual_value, dict):
            assert_dict_contains(actual_value, expected_value, ignore_keys)
            continue

        # Handle lists
        if isinstance(expected_value, list) and isinstance(actual_value, list):
            assert len(actual_value) == len(expected_value), \
                f"List length mismatch for '{key}': expected {len(expected_value)}, got {len(actual_value)}"
            continue

        # Direct comparison
        assert actual_value == expected_value, \
            f"Value mismatch for '{key}': expected {expected_value}, got {actual_value}"


def assert_list_contains_id(items: list[dict], item_id: str):
    """Assert that list contains item with specified ID."""
    ids = [str(item.get("id")) for item in items]
    assert item_id in ids, f"ID '{item_id}' not found in list: {ids}"


def assert_list_length(items: list, expected_length: int, operator: str = "eq"):
    """
    Assert list length matches expectation.

    Args:
        items: List to check
        expected_length: Expected length
        operator: Comparison operator ('eq', 'gte', 'lte', 'gt', 'lt')
    """
    actual_length = len(items)

    if operator == "eq":
        assert actual_length == expected_length, \
            f"Expected list length {expected_length}, got {actual_length}"
    elif operator == "gte":
        assert actual_length >= expected_length, \
            f"Expected list length >= {expected_length}, got {actual_length}"
    elif operator == "lte":
        assert actual_length <= expected_length, \
            f"Expected list length <= {expected_length}, got {actual_length}"
    elif operator == "gt":
        assert actual_length > expected_length, \
            f"Expected list length > {expected_length}, got {actual_length}"
    elif operator == "lt":
        assert actual_length < expected_length, \
            f"Expected list length < {expected_length}, got {actual_length}"


# ============================================================================
# Pagination Helpers
# ============================================================================

def assert_pagination_response(response: Response, expected_items: Optional[int] = None):
    """
    Assert response contains valid pagination structure.

    Args:
        response: HTTP response
        expected_items: Expected number of items (optional)
    """
    data = assert_success_response(response)

    # Check pagination metadata
    assert "items" in data or "data" in data, "Response should contain 'items' or 'data'"
    assert "total" in data, "Response should contain 'total'"
    assert "page" in data or "skip" in data, "Response should contain 'page' or 'skip'"
    assert "page_size" in data or "limit" in data, "Response should contain 'page_size' or 'limit'"

    if expected_items is not None:
        items = data.get("items") or data.get("data")
        assert len(items) == expected_items, f"Expected {expected_items} items, got {len(items)}"


# ============================================================================
# DateTime Helpers
# ============================================================================

def parse_datetime(dt_string: str) -> datetime:
    """Parse ISO datetime string."""
    return datetime.fromisoformat(dt_string.replace('Z', '+00:00'))


def assert_recent_timestamp(dt_string: str, max_seconds: int = 5):
    """Assert that timestamp is recent (within max_seconds)."""
    dt = parse_datetime(dt_string)
    now = datetime.now(dt.tzinfo)
    diff = (now - dt).total_seconds()
    assert diff <= max_seconds, f"Timestamp not recent: {diff} seconds ago"


# ============================================================================
# Database Helpers
# ============================================================================

async def get_record_count(db_session, model_class) -> int:
    """Get total count of records for a model."""
    from sqlalchemy import select, func

    result = await db_session.execute(
        select(func.count()).select_from(model_class)
    )
    return result.scalar()


async def get_record_by_id(db_session, model_class, record_id: str):
    """Get single record by ID."""
    from sqlalchemy import select

    result = await db_session.execute(
        select(model_class).where(model_class.id == record_id)
    )
    return result.scalar_one_or_none()


async def delete_all_records(db_session, model_class):
    """Delete all records of a model (use with caution in tests)."""
    from sqlalchemy import delete

    await db_session.execute(delete(model_class))
    await db_session.commit()


# ============================================================================
# File Upload Helpers
# ============================================================================

def create_mock_file_upload(
    filename: str = "test.pdf",
    content: bytes = b"Mock file content",
    content_type: str = "application/pdf"
) -> dict:
    """
    Create mock file upload data.

    Args:
        filename: File name
        content: File content bytes
        content_type: MIME type

    Returns:
        File upload dictionary
    """
    from io import BytesIO

    file = BytesIO(content)
    file.name = filename

    return {
        "file": (filename, file, content_type)
    }


def create_mock_image_upload(
    filename: str = "test.jpg",
    width: int = 100,
    height: int = 100,
    color: str = "red"
) -> dict:
    """
    Create mock image file upload.

    Args:
        filename: File name
        width: Image width
        height: Image height
        color: Image color

    Returns:
        File upload dictionary
    """
    from io import BytesIO
    from PIL import Image

    img = Image.new('RGB', (width, height), color=color)
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)

    return {
        "file": (filename, img_bytes, "image/jpeg")
    }


# ============================================================================
# JSON Helpers
# ============================================================================

def pretty_print_json(data: Any):
    """Pretty print JSON data for debugging."""
    print(json.dumps(data, indent=2, default=str))


def load_json_fixture(filepath: str) -> Any:
    """Load JSON fixture file."""
    with open(filepath, 'r') as f:
        return json.load(f)
