"""Authentication API endpoints"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...core.security import get_current_user
from ...services.auth_service import AuthService
from ...schemas.auth import (
    UserRegister,
    UserLogin,
    TokenResponse,
    TokenRefresh,
    AuthResponse,
    UserResponse,
)
from ...utils.exceptions import ResourceNotFoundException


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserRegister,
    db: AsyncSession = Depends(get_db)
):
    """
    Register a new user account

    Creates a new user, their default household, and returns JWT tokens.

    - **email**: Valid email address (unique)
    - **password**: Minimum 8 characters with uppercase, lowercase, and digit
    - **full_name**: User's full name

    Returns user data and authentication tokens.
    """
    auth_service = AuthService(db)

    # Register user
    user = await auth_service.register_user(
        email=user_data.email,
        password=user_data.password,
        full_name=user_data.full_name
    )

    # Create tokens
    tokens = await auth_service.create_tokens(user)

    # Build response
    user_response = UserResponse.model_validate(user)

    return {
        "success": True,
        "data": tokens,
        "user": user_response
    }


@router.post("/login", response_model=AuthResponse)
async def login(
    credentials: UserLogin,
    db: AsyncSession = Depends(get_db)
):
    """
    Login with email and password

    Authenticates user and returns JWT tokens.

    - **email**: User email address
    - **password**: User password

    Returns user data and authentication tokens.
    """
    auth_service = AuthService(db)

    # Authenticate user
    user = await auth_service.authenticate_user(
        email=credentials.email,
        password=credentials.password
    )

    # Create tokens
    tokens = await auth_service.create_tokens(user)

    # Build response
    user_response = UserResponse.model_validate(user)

    return {
        "success": True,
        "data": tokens,
        "user": user_response
    }


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    token_data: TokenRefresh,
    db: AsyncSession = Depends(get_db)
):
    """
    Refresh access token

    Uses refresh token to obtain a new access token.

    - **refresh_token**: Valid refresh token

    Returns new access and refresh tokens.
    """
    auth_service = AuthService(db)

    # Refresh tokens
    tokens = await auth_service.refresh_access_token(token_data.refresh_token)

    return tokens


@router.post("/logout")
async def logout(
    token_data: TokenRefresh,
    db: AsyncSession = Depends(get_db)
):
    """
    Logout user

    Revokes refresh token to prevent further use.

    - **refresh_token**: Refresh token to revoke
    """
    auth_service = AuthService(db)

    await auth_service.logout_user(token_data.refresh_token)

    return {
        "success": True,
        "message": "Successfully logged out"
    }


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user = Depends(get_current_user)
):
    """
    Get current authenticated user information

    Requires valid access token in Authorization header.
    """
    return UserResponse.model_validate(current_user)
