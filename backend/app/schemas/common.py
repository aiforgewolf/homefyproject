"""Common schemas and utilities"""

from pydantic import BaseModel, Field
from typing import Optional, Any, List, Generic, TypeVar
from datetime import datetime


# Generic type for data
T = TypeVar("T")


class ErrorDetail(BaseModel):
    """Error detail in validation errors"""
    field: str
    message: str
    code: str
    value: Optional[Any] = None


class ErrorResponse(BaseModel):
    """Standard error response format"""
    success: bool = False
    error: dict


class SuccessResponse(BaseModel):
    """Standard success response format"""
    success: bool = True
    data: Any
    message: Optional[str] = None


class PaginationMeta(BaseModel):
    """Pagination metadata"""
    total: int = Field(..., ge=0)
    page: int = Field(..., ge=1)
    per_page: int = Field(..., ge=1, le=100)
    total_pages: int = Field(..., ge=0)
    has_next: bool = False
    has_prev: bool = False
    next_page: Optional[int] = None
    prev_page: Optional[int] = None


class PaginatedResponse(BaseModel, Generic[T]):
    """Generic paginated response"""
    success: bool = True
    data: List[T]
    pagination: PaginationMeta


class MessageResponse(BaseModel):
    """Simple message response"""
    success: bool = True
    message: str


class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    timestamp: datetime
    version: str
    database: str
    environment: str


# Query parameter models
class PaginationParams(BaseModel):
    """Standard pagination query parameters"""
    page: int = Field(default=1, ge=1, description="Page number (1-indexed)")
    per_page: int = Field(default=20, ge=1, le=100, description="Items per page")


class SortParams(BaseModel):
    """Standard sorting query parameters"""
    sort: str = Field(
        default="-created_at",
        description="Sort field (prefix with - for descending)"
    )


class DateRangeParams(BaseModel):
    """Date range filter parameters"""
    start_date: Optional[datetime] = Field(None, description="Start date (inclusive)")
    end_date: Optional[datetime] = Field(None, description="End date (inclusive)")


class SearchParams(BaseModel):
    """Search query parameters"""
    q: Optional[str] = Field(None, min_length=1, description="Search query")
