# Backend Test Suite

Comprehensive test suite for Homefy AI Family Assistant backend.

## Test Structure

```
tests/
├── conftest.py              # Pytest fixtures and configuration
├── test_auth.py             # Authentication tests (✓ Complete)
├── test_documents.py        # Document API tests (Template)
├── test_tasks.py            # Task API tests (Template)
├── test_finance.py          # Finance API tests (Template)
├── test_ai_classification.py # AI service tests (Template)
└── utils/
    ├── factories.py         # Test data factories
    └── test_helpers.py      # Helper functions
```

## Running Tests

### Run All Tests
```bash
cd backend
pytest
```

### Run Specific Test File
```bash
pytest tests/test_auth.py -v
```

### Run Tests by Marker
```bash
pytest -m unit          # Run only unit tests
pytest -m integration   # Run only integration tests
pytest -m auth          # Run only authentication tests
pytest -m slow          # Run only slow tests
```

### Run with Coverage
```bash
pytest --cov=app --cov-report=html
open htmlcov/index.html  # View coverage report
```

### Run Specific Test
```bash
pytest tests/test_auth.py::TestUserLogin::test_login_success -v
```

## Test Markers

- `@pytest.mark.unit` - Fast, isolated unit tests
- `@pytest.mark.integration` - Tests involving database/external services
- `@pytest.mark.slow` - Slow running tests
- `@pytest.mark.auth` - Authentication related tests
- `@pytest.mark.documents` - Document management tests
- `@pytest.mark.tasks` - Task management tests
- `@pytest.mark.finance` - Finance tracking tests
- `@pytest.mark.ai` - AI classification tests
- `@pytest.mark.api` - API endpoint tests

## Test Database

Tests use a separate test database to avoid affecting development data.

### Setup Test Database
```bash
# Create test database
createdb homefy_test

# Or set custom test database URL
export TEST_DATABASE_URL="postgresql+asyncpg://user:pass@localhost/homefy_test"
```

### Database Isolation
- Each test runs in a transaction that is rolled back
- Database state is reset between tests
- No test data persists after test completion

## Fixtures

### Database Fixtures
- `test_engine` - Test database engine (session-scoped)
- `db_session` - Database session for each test (rolled back after test)
- `client` - Async HTTP client for API testing
- `sync_client` - Synchronous HTTP client

### Authentication Fixtures
- `test_household` - Test household
- `test_user` - Test user with credentials (test@example.com / TestPassword123!)
- `test_user_2` - Second test user in same household
- `inactive_user` - Inactive user account
- `access_token` - Valid access token for test_user
- `refresh_token` - Valid refresh token for test_user
- `expired_access_token` - Expired access token
- `auth_headers` - Authorization headers with access token

### Mock Data Fixtures
- `valid_user_registration_data` - Valid registration data
- `valid_login_data` - Valid login credentials
- `invalid_password_data` - Invalid password for testing
- `sample_document_data` - Sample document data
- `sample_task_data` - Sample task data
- `sample_expense_data` - Sample expense data
- `mock_file_upload` - Mock PDF file upload
- `mock_image_upload` - Mock image file upload

## Test Data Factories

Use factories to generate realistic test data:

```python
from tests.utils.factories import UserFactory, DocumentFactory, TaskFactory

# Create single item
user_data = UserFactory.create_data()
document_data = DocumentFactory.create_receipt_data()

# Create multiple items
users = UserFactory.create_multiple(count=5)
documents = DocumentFactory.create_multiple(count=10)
```

Available factories:
- `UserFactory` - User data
- `HouseholdFactory` - Household data
- `DocumentFactory` - Document data (general, receipts, bills)
- `TaskFactory` - Task data
- `ExpenseFactory` - Expense data
- `BudgetFactory` - Budget data
- `CalendarEventFactory` - Calendar event data

## Helper Functions

```python
from tests.utils.test_helpers import (
    assert_success_response,
    assert_error_response,
    assert_validation_error,
    extract_token,
    assert_dict_contains,
)

# Assert response status and structure
data = assert_success_response(response, status_code=200)

# Assert error response
assert_error_response(response, status_code=400, error_message="Invalid")

# Extract data from response
token = extract_token(response)
user_id = extract_user_id(response)
```

## Writing New Tests

### Example Test Structure

```python
import pytest
from httpx import AsyncClient

from tests.utils.factories import UserFactory
from tests.utils.test_helpers import assert_success_response

pytestmark = pytest.mark.asyncio


@pytest.mark.unit
@pytest.mark.documents
class TestDocumentCreation:
    """Test document creation functionality."""

    async def test_create_document_success(
        self,
        client: AsyncClient,
        auth_headers: dict
    ):
        """Test successful document creation."""
        document_data = DocumentFactory.create_data()

        response = await client.post(
            "/api/v1/documents",
            json=document_data,
            headers=auth_headers
        )

        data = assert_success_response(response, status_code=201)
        assert data["title"] == document_data["title"]
```

## Coverage Goals

- **Target**: ≥70% code coverage
- **Critical paths**: 100% coverage for authentication, authorization
- **API endpoints**: ≥80% coverage
- **Business logic**: ≥90% coverage

## Continuous Integration

Tests run automatically on:
- Every push to any branch
- Every pull request
- Before deployment

CI will fail if:
- Any test fails
- Coverage drops below 70%
- Code quality checks fail

## Troubleshooting

### Tests Hanging
```bash
# Check for database connection issues
pytest tests/test_auth.py -v -s

# Ensure test database exists
createdb homefy_test
```

### Import Errors
```bash
# Ensure you're in the backend directory
cd backend

# Install dependencies
pip install -r requirements.txt
```

### Database Errors
```bash
# Reset test database
dropdb homefy_test
createdb homefy_test
```

## Best Practices

1. **Use fixtures** - Don't create test data manually
2. **Use factories** - Generate realistic test data
3. **Test one thing** - Each test should verify one behavior
4. **Use descriptive names** - Test names should describe what they test
5. **Use markers** - Tag tests appropriately for filtering
6. **Clean up** - Tests should not leave side effects
7. **Mock external services** - Don't call real APIs in tests
8. **Test edge cases** - Include boundary conditions and error cases
9. **Keep tests fast** - Use `@pytest.mark.slow` for slow tests
10. **Maintain independence** - Tests should not depend on each other

## Test Coverage Report

Generate and view coverage report:

```bash
pytest --cov=app --cov-report=html --cov-report=term
open htmlcov/index.html
```

Current coverage (as of last run):
- **Overall**: Target 70%+
- **Authentication**: 95%+ (Complete)
- **Documents**: 0% (Template only)
- **Tasks**: 0% (Template only)
- **Finance**: 0% (Template only)
