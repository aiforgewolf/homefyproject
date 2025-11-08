"""
Authentication API Tests

Tests for user authentication endpoints including:
- User registration
- Login
- Token refresh
- Logout
- Protected endpoint access

Run with: pytest tests/test_auth.py -v
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from tests.utils.factories import UserFactory
from tests.utils.test_helpers import (
    assert_success_response,
    assert_error_response,
    assert_validation_error,
    assert_unauthorized_response,
    extract_token,
    extract_user_id,
)


pytestmark = pytest.mark.asyncio


# ============================================================================
# User Registration Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.api
class TestUserRegistration:
    """Test user registration endpoint."""

    async def test_register_user_success(
        self,
        client: AsyncClient,
        valid_user_registration_data: dict
    ):
        """Test successful user registration."""
        response = await client.post("/api/v1/auth/register", json=valid_user_registration_data)

        data = assert_success_response(response, status_code=201)

        # Check response structure
        assert "user" in data
        assert "data" in data  # Contains tokens

        # Check user data
        user = data["user"]
        assert user["email"] == valid_user_registration_data["email"]
        assert user["full_name"] == valid_user_registration_data["full_name"]
        assert "id" in user
        assert user["is_active"] is True

        # Check tokens
        tokens = data["data"]
        assert "access_token" in tokens
        assert "refresh_token" in tokens
        assert tokens["token_type"] == "bearer"

        # Password should not be in response
        assert "password" not in user
        assert "hashed_password" not in user

    async def test_register_duplicate_email(
        self,
        client: AsyncClient,
        test_user: User
    ):
        """Test registration with duplicate email fails."""
        registration_data = {
            "email": test_user.email,  # Already exists
            "password": "NewPassword123!",
            "full_name": "Another User",
        }

        response = await client.post("/api/v1/auth/register", json=registration_data)

        assert_error_response(response, status_code=400, error_message="already registered")

    async def test_register_invalid_email(self, client: AsyncClient):
        """Test registration with invalid email format fails."""
        registration_data = {
            "email": "not-an-email",
            "password": "TestPassword123!",
            "full_name": "Test User",
        }

        response = await client.post("/api/v1/auth/register", json=registration_data)

        assert_validation_error(response, field="email")

    async def test_register_weak_password(
        self,
        client: AsyncClient,
        invalid_password_data: dict
    ):
        """Test registration with weak password fails."""
        response = await client.post("/api/v1/auth/register", json=invalid_password_data)

        assert_validation_error(response, field="password")

    @pytest.mark.parametrize("password", [
        "short",           # Too short
        "nouppercase123",  # No uppercase
        "NOLOWERCASE123",  # No lowercase
        "NoNumbers",       # No numbers
    ])
    async def test_register_invalid_password_patterns(
        self,
        client: AsyncClient,
        password: str
    ):
        """Test various invalid password patterns."""
        registration_data = {
            "email": "user@example.com",
            "password": password,
            "full_name": "Test User",
        }

        response = await client.post("/api/v1/auth/register", json=registration_data)

        # Should fail validation
        assert response.status_code in [400, 422]

    async def test_register_missing_fields(self, client: AsyncClient):
        """Test registration with missing required fields fails."""
        response = await client.post("/api/v1/auth/register", json={})

        assert_validation_error(response)

    async def test_register_creates_household(
        self,
        client: AsyncClient,
        valid_user_registration_data: dict,
        db_session: AsyncSession
    ):
        """Test that registration creates a default household."""
        response = await client.post("/api/v1/auth/register", json=valid_user_registration_data)

        data = assert_success_response(response, status_code=201)

        # Verify household was created
        user_id = data["user"]["id"]

        from sqlalchemy import select
        from app.models.user import Household

        result = await db_session.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one()

        assert user.household_id is not None
        assert user.household is not None


# ============================================================================
# User Login Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.api
class TestUserLogin:
    """Test user login endpoint."""

    async def test_login_success(
        self,
        client: AsyncClient,
        valid_login_data: dict
    ):
        """Test successful login with valid credentials."""
        response = await client.post("/api/v1/auth/login", json=valid_login_data)

        data = assert_success_response(response)

        # Check response structure
        assert "user" in data
        assert "data" in data  # Contains tokens

        # Check tokens
        tokens = data["data"]
        assert "access_token" in tokens
        assert "refresh_token" in tokens
        assert tokens["token_type"] == "bearer"

    async def test_login_wrong_password(
        self,
        client: AsyncClient,
        test_user: User
    ):
        """Test login with incorrect password fails."""
        login_data = {
            "email": test_user.email,
            "password": "WrongPassword123!",
        }

        response = await client.post("/api/v1/auth/login", json=login_data)

        assert_unauthorized_response(response)

    async def test_login_nonexistent_user(self, client: AsyncClient):
        """Test login with non-existent user fails."""
        login_data = {
            "email": "nonexistent@example.com",
            "password": "TestPassword123!",
        }

        response = await client.post("/api/v1/auth/login", json=login_data)

        assert_unauthorized_response(response)

    async def test_login_inactive_user(
        self,
        client: AsyncClient,
        inactive_user: User
    ):
        """Test login with inactive user account fails."""
        login_data = {
            "email": inactive_user.email,
            "password": "TestPassword123!",
        }

        response = await client.post("/api/v1/auth/login", json=login_data)

        assert_error_response(response, status_code=400, error_message="inactive")

    async def test_login_case_insensitive_email(
        self,
        client: AsyncClient,
        test_user: User
    ):
        """Test login with different email case works."""
        login_data = {
            "email": test_user.email.upper(),  # Different case
            "password": "TestPassword123!",
        }

        response = await client.post("/api/v1/auth/login", json=login_data)

        # Should succeed (email is case-insensitive)
        data = assert_success_response(response)
        assert data["user"]["email"] == test_user.email.lower()

    async def test_login_missing_credentials(self, client: AsyncClient):
        """Test login with missing credentials fails."""
        response = await client.post("/api/v1/auth/login", json={})

        assert_validation_error(response)


# ============================================================================
# Token Refresh Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.api
class TestTokenRefresh:
    """Test token refresh endpoint."""

    async def test_refresh_token_success(
        self,
        client: AsyncClient,
        refresh_token: str
    ):
        """Test successful token refresh."""
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": refresh_token}
        )

        data = assert_success_response(response)

        # Should return new tokens
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"

    async def test_refresh_with_expired_token(
        self,
        client: AsyncClient,
        expired_access_token: str
    ):
        """Test refresh with expired token fails."""
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": expired_access_token}
        )

        assert_unauthorized_response(response)

    async def test_refresh_with_invalid_token(self, client: AsyncClient):
        """Test refresh with invalid token fails."""
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": "invalid-token"}
        )

        assert_unauthorized_response(response)

    async def test_refresh_with_access_token(
        self,
        client: AsyncClient,
        access_token: str
    ):
        """Test refresh with access token instead of refresh token fails."""
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": access_token}
        )

        # Should fail - access tokens can't be used for refresh
        assert response.status_code in [401, 400]


# ============================================================================
# Logout Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.api
class TestUserLogout:
    """Test user logout endpoint."""

    async def test_logout_success(
        self,
        client: AsyncClient,
        refresh_token: str
    ):
        """Test successful logout."""
        response = await client.post(
            "/api/v1/auth/logout",
            json={"refresh_token": refresh_token}
        )

        data = assert_success_response(response)
        assert "message" in data

    async def test_logout_revokes_token(
        self,
        client: AsyncClient,
        refresh_token: str
    ):
        """Test that logout revokes the refresh token."""
        # First logout
        response = await client.post(
            "/api/v1/auth/logout",
            json={"refresh_token": refresh_token}
        )
        assert_success_response(response)

        # Try to use the same token for refresh
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": refresh_token}
        )

        # Should fail - token was revoked
        assert_unauthorized_response(response)

    async def test_logout_with_invalid_token(self, client: AsyncClient):
        """Test logout with invalid token."""
        response = await client.post(
            "/api/v1/auth/logout",
            json={"refresh_token": "invalid-token"}
        )

        # Should handle gracefully
        assert response.status_code in [200, 401]


# ============================================================================
# Protected Endpoint Access Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.api
class TestProtectedEndpoints:
    """Test access to protected endpoints with authentication."""

    async def test_access_with_valid_token(
        self,
        client: AsyncClient,
        auth_headers: dict,
        test_user: User
    ):
        """Test accessing protected endpoint with valid token."""
        response = await client.get("/api/v1/auth/me", headers=auth_headers)

        data = assert_success_response(response)

        # Should return current user info
        assert data["email"] == test_user.email
        assert data["full_name"] == test_user.full_name

    async def test_access_without_token(self, client: AsyncClient):
        """Test accessing protected endpoint without token fails."""
        response = await client.get("/api/v1/auth/me")

        assert_unauthorized_response(response)

    async def test_access_with_invalid_token(self, client: AsyncClient):
        """Test accessing protected endpoint with invalid token fails."""
        headers = {"Authorization": "Bearer invalid-token"}
        response = await client.get("/api/v1/auth/me", headers=headers)

        assert_unauthorized_response(response)

    async def test_access_with_expired_token(
        self,
        client: AsyncClient,
        expired_access_token: str
    ):
        """Test accessing protected endpoint with expired token fails."""
        headers = {"Authorization": f"Bearer {expired_access_token}"}
        response = await client.get("/api/v1/auth/me", headers=headers)

        assert_unauthorized_response(response)

    async def test_access_with_malformed_header(self, client: AsyncClient):
        """Test accessing protected endpoint with malformed auth header fails."""
        # Missing 'Bearer' prefix
        headers = {"Authorization": "some-token"}
        response = await client.get("/api/v1/auth/me", headers=headers)

        assert_unauthorized_response(response)

    async def test_access_with_inactive_user(
        self,
        client: AsyncClient,
        inactive_user: User
    ):
        """Test accessing protected endpoint as inactive user fails."""
        from app.core.security import create_access_token

        # Create token for inactive user
        token = create_access_token(
            data={"sub": inactive_user.email, "user_id": str(inactive_user.id)}
        )
        headers = {"Authorization": f"Bearer {token}"}

        response = await client.get("/api/v1/auth/me", headers=headers)

        # Should fail - user is inactive
        assert response.status_code in [401, 403]


# ============================================================================
# Integration Tests
# ============================================================================

@pytest.mark.auth
@pytest.mark.integration
class TestAuthenticationFlow:
    """Test complete authentication flows."""

    async def test_complete_registration_login_flow(self, client: AsyncClient):
        """Test complete flow: register -> login -> access protected endpoint."""
        # Step 1: Register
        registration_data = UserFactory.create_registration_data()
        response = await client.post("/api/v1/auth/register", json=registration_data)
        register_data = assert_success_response(response, status_code=201)

        access_token = register_data["data"]["access_token"]

        # Step 2: Access protected endpoint with registration token
        headers = {"Authorization": f"Bearer {access_token}"}
        response = await client.get("/api/v1/auth/me", headers=headers)
        assert_success_response(response)

        # Step 3: Logout
        refresh_token = register_data["data"]["refresh_token"]
        response = await client.post(
            "/api/v1/auth/logout",
            json={"refresh_token": refresh_token}
        )
        assert_success_response(response)

        # Step 4: Login again
        login_data = {
            "email": registration_data["email"],
            "password": registration_data["password"],
        }
        response = await client.post("/api/v1/auth/login", json=login_data)
        assert_success_response(response)

    async def test_token_refresh_flow(self, client: AsyncClient, valid_login_data: dict):
        """Test token refresh flow."""
        # Step 1: Login
        response = await client.post("/api/v1/auth/login", json=valid_login_data)
        login_data = assert_success_response(response)

        old_access_token = login_data["data"]["access_token"]
        refresh_token = login_data["data"]["refresh_token"]

        # Step 2: Refresh token
        response = await client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": refresh_token}
        )
        refresh_data = assert_success_response(response)

        new_access_token = refresh_data["access_token"]

        # Step 3: Verify new token is different
        assert new_access_token != old_access_token

        # Step 4: New token should work for protected endpoints
        headers = {"Authorization": f"Bearer {new_access_token}"}
        response = await client.get("/api/v1/auth/me", headers=headers)
        assert_success_response(response)

    async def test_multiple_concurrent_logins(
        self,
        client: AsyncClient,
        valid_login_data: dict
    ):
        """Test that user can have multiple active sessions."""
        # Login multiple times
        tokens = []

        for _ in range(3):
            response = await client.post("/api/v1/auth/login", json=valid_login_data)
            data = assert_success_response(response)
            tokens.append(data["data"]["access_token"])

        # All tokens should be valid
        for token in tokens:
            headers = {"Authorization": f"Bearer {token}"}
            response = await client.get("/api/v1/auth/me", headers=headers)
            assert_success_response(response)
