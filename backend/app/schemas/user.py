"""User and household schemas"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


# User Schemas
class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    full_name: str


class UserCreate(UserBase):
    """User creation schema"""
    password: str = Field(..., min_length=8)


class UserUpdate(BaseModel):
    """User update schema"""
    full_name: Optional[str] = None
    avatar_url: Optional[str] = None


class UserInDB(UserBase):
    """User in database schema"""
    id: UUID
    avatar_url: Optional[str] = None
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class UserPublic(BaseModel):
    """Public user information"""
    id: UUID
    full_name: str
    avatar_url: Optional[str] = None

    model_config = {"from_attributes": True}


# Household Schemas
class HouseholdBase(BaseModel):
    """Base household schema"""
    name: str = Field(..., min_length=1, max_length=255)


class HouseholdCreate(HouseholdBase):
    """Household creation schema"""
    pass


class HouseholdUpdate(BaseModel):
    """Household update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    settings: Optional[dict] = None


class HouseholdInDB(HouseholdBase):
    """Household in database schema"""
    id: UUID
    owner_id: UUID
    invite_code: Optional[str] = None
    settings: dict
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class HouseholdMemberResponse(BaseModel):
    """Household member response"""
    id: UUID
    user_id: UUID
    household_id: UUID
    role: str
    nickname: Optional[str] = None
    joined_at: datetime
    user: UserPublic

    model_config = {"from_attributes": True}


class HouseholdResponse(HouseholdInDB):
    """Complete household response with members"""
    members: List[HouseholdMemberResponse] = []
    member_count: int = 0


class HouseholdJoinRequest(BaseModel):
    """Request to join household via invite code"""
    invite_code: str = Field(..., min_length=8, max_length=8)


class HouseholdMemberAdd(BaseModel):
    """Add member to household"""
    user_email: EmailStr
    role: str = Field(default="member", pattern="^(admin|member|viewer)$")
    nickname: Optional[str] = None


class HouseholdMemberUpdate(BaseModel):
    """Update household member"""
    role: Optional[str] = Field(None, pattern="^(admin|member|viewer)$")
    nickname: Optional[str] = None
