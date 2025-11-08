"""
Pytest configuration and fixtures for Homefy Backend tests

This module provides shared fixtures for all tests including:
- Test database setup/teardown
- Test client for API requests
- Authentication tokens and users
- Mock data factories
"""

import asyncio
import os
from typing import AsyncGenerator, Generator
from datetime import datetime, timedelta

import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from httpx import AsyncClient
from sqlalchemy import event, pool
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    AsyncEngine,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import SessionLocal

from app.main import app
from app.core.config import settings
from app.core.database import Base, get_db
from app.core.security import create_access_token, create_refresh_token, get_password_hash
from app.models.user import User, Household


# Test Database Configuration
TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+asyncpg://postgres:postgres@localhost:5432/homefy_test"
)


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """
    Create event loop for async tests.
    Session-scoped to avoid creating new loop for each test.
    """
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def test_engine() -> AsyncGenerator[AsyncEngine, None]:
    """
    Create test database engine.
    Session-scoped - created once for all tests.
    """
    engine = create_async_engine(
        TEST_DATABASE_URL,
        poolclass=pool.NullPool,  # Disable connection pooling for tests
        echo=False,  # Set to True to see SQL queries
    )

    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    # Cleanup - drop all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest_asyncio.fixture(scope="function")
async def db_session(test_engine: AsyncEngine) -> AsyncGenerator[AsyncSession, None]:
    """
    Create a new database session for each test.
    Rolls back all changes after test completes.
    """
    # Create session factory
    async_session_maker = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with async_session_maker() as session:
        # Begin transaction
        await session.begin()

        yield session

        # Rollback transaction after test
        await session.rollback()
        await session.close()


@pytest.fixture(scope="function")
def override_get_db(db_session: AsyncSession):
    """
    Override the get_db dependency to use test database.
    """
    async def _override_get_db():
        yield db_session

    return _override_get_db


@pytest_asyncio.fixture(scope="function")
async def client(override_get_db) -> AsyncGenerator[AsyncClient, None]:
    """
    Create async test client for API requests.
    Automatically uses test database.
    """
    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def sync_client(override_get_db) -> Generator[TestClient, None, None]:
    """
    Create synchronous test client for API requests.
    Use for non-async tests.
    """
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()


# ============================================================================
# User & Authentication Fixtures
# ============================================================================

@pytest_asyncio.fixture
async def test_household(db_session: AsyncSession) -> Household:
    """Create a test household."""
    household = Household(
        name="Test Family",
        timezone="America/New_York",
    )
    db_session.add(household)
    await db_session.commit()
    await db_session.refresh(household)
    return household


@pytest_asyncio.fixture
async def test_user(db_session: AsyncSession, test_household: Household) -> User:
    """
    Create a test user with hashed password.

    Credentials:
        email: test@example.com
        password: TestPassword123!
    """
    user = User(
        email="test@example.com",
        hashed_password=get_password_hash("TestPassword123!"),
        full_name="Test User",
        household_id=test_household.id,
        role="admin",
        is_active=True,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def test_user_2(db_session: AsyncSession, test_household: Household) -> User:
    """
    Create a second test user in the same household.

    Credentials:
        email: test2@example.com
        password: TestPassword123!
    """
    user = User(
        email="test2@example.com",
        hashed_password=get_password_hash("TestPassword123!"),
        full_name="Test User 2",
        household_id=test_household.id,
        role="member",
        is_active=True,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest_asyncio.fixture
async def inactive_user(db_session: AsyncSession, test_household: Household) -> User:
    """Create an inactive test user."""
    user = User(
        email="inactive@example.com",
        hashed_password=get_password_hash("TestPassword123!"),
        full_name="Inactive User",
        household_id=test_household.id,
        role="member",
        is_active=False,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture
def access_token(test_user: User) -> str:
    """Generate access token for test user."""
    return create_access_token(
        data={"sub": test_user.email, "user_id": str(test_user.id)}
    )


@pytest.fixture
def refresh_token(test_user: User) -> str:
    """Generate refresh token for test user."""
    return create_refresh_token(
        data={"sub": test_user.email, "user_id": str(test_user.id)}
    )


@pytest.fixture
def expired_access_token(test_user: User) -> str:
    """Generate expired access token for testing token expiration."""
    return create_access_token(
        data={"sub": test_user.email, "user_id": str(test_user.id)},
        expires_delta=timedelta(minutes=-5)  # Already expired
    )


@pytest.fixture
def auth_headers(access_token: str) -> dict:
    """Generate authorization headers with access token."""
    return {"Authorization": f"Bearer {access_token}"}


@pytest.fixture
def auth_headers_user_2(test_user_2: User) -> dict:
    """Generate authorization headers for second test user."""
    token = create_access_token(
        data={"sub": test_user_2.email, "user_id": str(test_user_2.id)}
    )
    return {"Authorization": f"Bearer {token}"}


# ============================================================================
# Mock Data Fixtures
# ============================================================================

@pytest.fixture
def valid_user_registration_data() -> dict:
    """Valid user registration data for testing."""
    return {
        "email": "newuser@example.com",
        "password": "SecurePassword123!",
        "full_name": "New User",
    }


@pytest.fixture
def valid_login_data() -> dict:
    """Valid login credentials for test user."""
    return {
        "email": "test@example.com",
        "password": "TestPassword123!",
    }


@pytest.fixture
def invalid_password_data() -> dict:
    """Invalid password data for testing validation."""
    return {
        "email": "user@example.com",
        "password": "weak",  # Too short
        "full_name": "User",
    }


@pytest.fixture
def sample_document_data() -> dict:
    """Sample document data for testing."""
    return {
        "title": "Test Document",
        "category": "receipt",
        "description": "Test receipt document",
        "tags": ["grocery", "food"],
        "metadata": {
            "merchant": "Test Store",
            "amount": 45.99,
            "date": "2024-01-15",
        }
    }


@pytest.fixture
def sample_task_data() -> dict:
    """Sample task data for testing."""
    return {
        "title": "Test Task",
        "description": "This is a test task",
        "priority": "medium",
        "status": "todo",
        "due_date": "2024-12-31T23:59:59",
        "category": "household",
    }


@pytest.fixture
def sample_expense_data() -> dict:
    """Sample expense data for testing."""
    return {
        "amount": 125.50,
        "category": "groceries",
        "merchant": "Whole Foods",
        "description": "Weekly grocery shopping",
        "date": "2024-01-15T10:30:00",
        "payment_method": "credit_card",
    }


# ============================================================================
# Helper Fixtures
# ============================================================================

@pytest.fixture
def mock_file_upload():
    """Mock file upload for document testing."""
    from io import BytesIO

    file_content = b"Mock PDF content"
    file = BytesIO(file_content)
    file.name = "test_document.pdf"

    return {
        "file": ("test_document.pdf", file, "application/pdf")
    }


@pytest.fixture
def mock_image_upload():
    """Mock image upload for document testing."""
    from io import BytesIO
    from PIL import Image

    # Create a simple test image
    img = Image.new('RGB', (100, 100), color='red')
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)

    return {
        "file": ("test_image.jpg", img_bytes, "image/jpeg")
    }


# ============================================================================
# Cleanup Fixtures
# ============================================================================

@pytest.fixture(autouse=True)
def reset_environment():
    """Reset environment variables after each test."""
    original_env = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_env)


# ============================================================================
# Pytest Configuration Hooks
# ============================================================================

def pytest_configure(config):
    """Pytest configuration hook."""
    # Set testing environment variable
    os.environ["TESTING"] = "1"
    os.environ["ENVIRONMENT"] = "testing"


def pytest_unconfigure(config):
    """Pytest cleanup hook."""
    del os.environ["TESTING"]
    del os.environ["ENVIRONMENT"]
