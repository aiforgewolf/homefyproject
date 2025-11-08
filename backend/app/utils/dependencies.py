"""FastAPI dependencies"""

from fastapi import Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from uuid import UUID

from ..core.database import get_db
from ..core.security import get_current_user
from ..models.user import User, Household, HouseholdMember
from ..utils.exceptions import ResourceNotFoundException, PermissionDeniedException
from sqlalchemy import select


async def get_current_active_household(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> Household:
    """
    Get current user's active household

    Returns the first household the user is a member of
    """
    # Get user's household memberships
    result = await db.execute(
        select(HouseholdMember)
        .where(HouseholdMember.user_id == current_user.id)
        .limit(1)
    )
    membership = result.scalar_one_or_none()

    if not membership:
        raise ResourceNotFoundException("Household", "You are not a member of any household")

    # Get the household
    result = await db.execute(
        select(Household).where(Household.id == membership.household_id)
    )
    household = result.scalar_one_or_none()

    if not household:
        raise ResourceNotFoundException("Household")

    return household


async def verify_household_access(
    household_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> Household:
    """
    Verify user has access to specified household

    Args:
        household_id: UUID of the household
        current_user: Current authenticated user
        db: Database session

    Returns:
        Household if user has access

    Raises:
        PermissionDeniedException if user doesn't have access
    """
    # Check if user is member of this household
    result = await db.execute(
        select(HouseholdMember).where(
            HouseholdMember.household_id == household_id,
            HouseholdMember.user_id == current_user.id
        )
    )
    membership = result.scalar_one_or_none()

    if not membership:
        raise PermissionDeniedException("You do not have access to this household")

    # Get the household
    result = await db.execute(
        select(Household).where(Household.id == household_id)
    )
    household = result.scalar_one_or_none()

    if not household:
        raise ResourceNotFoundException("Household")

    return household


async def verify_household_admin(
    household_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
) -> Household:
    """
    Verify user is admin/owner of household

    Args:
        household_id: UUID of the household
        current_user: Current authenticated user
        db: Database session

    Returns:
        Household if user is admin/owner

    Raises:
        PermissionDeniedException if user is not admin/owner
    """
    # Get household
    result = await db.execute(
        select(Household).where(Household.id == household_id)
    )
    household = result.scalar_one_or_none()

    if not household:
        raise ResourceNotFoundException("Household")

    # Check if user is owner
    if household.owner_id == current_user.id:
        return household

    # Check if user is admin member
    result = await db.execute(
        select(HouseholdMember).where(
            HouseholdMember.household_id == household_id,
            HouseholdMember.user_id == current_user.id,
            HouseholdMember.role.in_(["owner", "admin"])
        )
    )
    membership = result.scalar_one_or_none()

    if not membership:
        raise PermissionDeniedException("You must be an admin to perform this action")

    return household


class PaginationParams:
    """Pagination parameters"""

    def __init__(
        self,
        page: int = Query(1, ge=1, description="Page number (1-indexed)"),
        per_page: int = Query(20, ge=1, le=100, description="Items per page")
    ):
        self.page = page
        self.per_page = per_page
        self.skip = (page - 1) * per_page


class SortParams:
    """Sorting parameters"""

    def __init__(
        self,
        sort: str = Query("-created_at", description="Sort field (prefix with - for descending)")
    ):
        self.sort = sort
        self.is_descending = sort.startswith("-")
        self.field = sort.lstrip("-+")


class DateRangeParams:
    """Date range filter parameters"""

    def __init__(
        self,
        start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
        end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
    ):
        self.start_date = start_date
        self.end_date = end_date
