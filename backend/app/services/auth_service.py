"""Authentication service"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta
import hashlib

from ..models.user import User, Household, HouseholdMember, RefreshToken
from ..core.security import hash_password, verify_password, create_access_token, create_refresh_token
from ..core.config import settings
from ..utils.exceptions import (
    DuplicateResourceException,
    ResourceNotFoundException,
    InvalidTokenException,
)


class AuthService:
    """Authentication service for user management"""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def register_user(self, email: str, password: str, full_name: str) -> User:
        """
        Register a new user and create their first household

        Args:
            email: User email
            password: Plain text password
            full_name: User full name

        Returns:
            Created User object

        Raises:
            DuplicateResourceException: If email already exists
        """
        # Check if email already exists
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise DuplicateResourceException("User", "email", email)

        # Create user
        user = User(
            email=email,
            hashed_password=hash_password(password),
            full_name=full_name,
            is_active=True,
            is_verified=False,
        )
        self.db.add(user)
        await self.db.flush()  # Flush to get user.id

        # Create default household for user
        household = Household(
            name=f"{full_name}'s Household",
            owner_id=user.id,
            settings="{}"
        )
        self.db.add(household)
        await self.db.flush()

        # Add user as member of their household
        member = HouseholdMember(
            household_id=household.id,
            user_id=user.id,
            role="owner",
            nickname=full_name
        )
        self.db.add(member)

        await self.db.commit()
        await self.db.refresh(user)

        return user

    async def authenticate_user(self, email: str, password: str) -> User:
        """
        Authenticate user by email and password

        Args:
            email: User email
            password: Plain text password

        Returns:
            User object if authentication successful

        Raises:
            ResourceNotFoundException: If user not found or password incorrect
        """
        # Get user by email
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        user = result.scalar_one_or_none()

        if not user:
            raise ResourceNotFoundException("User", "Invalid email or password")

        # Verify password
        if not verify_password(password, user.hashed_password):
            raise ResourceNotFoundException("User", "Invalid email or password")

        # Check if user is active
        if not user.is_active:
            raise InvalidTokenException("User account is inactive")

        # Update last login
        user.last_login_at = datetime.utcnow()
        await self.db.commit()
        await self.db.refresh(user)

        return user

    async def create_tokens(self, user: User) -> dict:
        """
        Create access and refresh tokens for user

        Args:
            user: User object

        Returns:
            Dictionary with access_token, refresh_token, token_type, expires_in
        """
        # Create access token
        access_token = create_access_token(
            data={"sub": str(user.id), "email": user.email}
        )

        # Create refresh token
        refresh_token_str = create_refresh_token(
            data={"sub": str(user.id)}
        )

        # Store refresh token in database
        token_hash = hashlib.sha256(refresh_token_str.encode()).hexdigest()
        refresh_token = RefreshToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
        )
        self.db.add(refresh_token)
        await self.db.commit()

        return {
            "access_token": access_token,
            "refresh_token": refresh_token_str,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }

    async def refresh_access_token(self, refresh_token_str: str) -> dict:
        """
        Refresh access token using refresh token

        Args:
            refresh_token_str: Refresh token string

        Returns:
            New access and refresh tokens

        Raises:
            InvalidTokenException: If refresh token is invalid or expired
        """
        # Verify refresh token
        from ..core.security import verify_token
        try:
            payload = verify_token(refresh_token_str, token_type="refresh")
            user_id = payload.get("sub")
        except Exception:
            raise InvalidTokenException("Invalid refresh token")

        # Check if token exists in database and is not revoked
        token_hash = hashlib.sha256(refresh_token_str.encode()).hexdigest()
        result = await self.db.execute(
            select(RefreshToken).where(
                RefreshToken.token_hash == token_hash,
                RefreshToken.is_revoked == False
            )
        )
        refresh_token = result.scalar_one_or_none()

        if not refresh_token:
            raise InvalidTokenException("Refresh token not found or revoked")

        # Check if token is expired
        if refresh_token.expires_at < datetime.utcnow():
            raise InvalidTokenException("Refresh token has expired")

        # Get user
        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()

        if not user or not user.is_active:
            raise InvalidTokenException("User not found or inactive")

        # Revoke old refresh token
        refresh_token.is_revoked = True

        # Create new tokens
        tokens = await self.create_tokens(user)
        await self.db.commit()

        return tokens

    async def logout_user(self, refresh_token_str: str) -> bool:
        """
        Logout user by revoking refresh token

        Args:
            refresh_token_str: Refresh token string

        Returns:
            True if successful
        """
        token_hash = hashlib.sha256(refresh_token_str.encode()).hexdigest()

        result = await self.db.execute(
            select(RefreshToken).where(RefreshToken.token_hash == token_hash)
        )
        refresh_token = result.scalar_one_or_none()

        if refresh_token:
            refresh_token.is_revoked = True
            await self.db.commit()

        return True
