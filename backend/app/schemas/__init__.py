"""
Pydantic schemas for request/response validation

Import all schemas for easy access
"""

from .common import (
    ErrorResponse,
    SuccessResponse,
    PaginationMeta,
    PaginatedResponse,
    MessageResponse,
    HealthCheckResponse,
    PaginationParams,
    SortParams,
    DateRangeParams,
    SearchParams,
)

from .auth import (
    UserRegister,
    UserLogin,
    TokenResponse,
    TokenRefresh,
    PasswordResetRequest,
    PasswordReset,
    UserResponse,
    AuthResponse,
)

from .user import (
    UserCreate,
    UserUpdate,
    UserInDB,
    UserPublic,
    HouseholdCreate,
    HouseholdUpdate,
    HouseholdInDB,
    HouseholdResponse,
    HouseholdMemberResponse,
    HouseholdJoinRequest,
    HouseholdMemberAdd,
    HouseholdMemberUpdate,
)

from .document import (
    DocumentCategoryResponse,
    DocumentCreate,
    DocumentUpdate,
    DocumentUploadResponse,
    DocumentResponse,
    DocumentListResponse,
    DocumentDetailResponse,
    DocumentClassifyRequest,
    DocumentSearchRequest,
)

from .task import (
    TaskCategoryResponse,
    TaskCreate,
    TaskUpdate,
    TaskCompleteRequest,
    TaskAssignRequest,
    TaskResponse,
    TaskListResponse,
    TaskDetailResponse,
    TaskCommentCreate,
    TaskCommentResponse,
    TaskCalendarRequest,
)

from .finance import (
    ExpenseCategoryResponse,
    ExpenseCategoryCreate,
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse,
    ExpenseListResponse,
    IncomeCreate,
    IncomeUpdate,
    IncomeResponse,
    IncomeListResponse,
    BudgetCreate,
    BudgetUpdate,
    BudgetResponse,
    BudgetListResponse,
    SpendingAnalyticsResponse,
    BudgetSummaryResponse,
)

__all__ = [
    # Common
    "ErrorResponse",
    "SuccessResponse",
    "PaginationMeta",
    "MessageResponse",
    # Auth
    "UserRegister",
    "UserLogin",
    "TokenResponse",
    "AuthResponse",
    # User & Household
    "UserCreate",
    "UserUpdate",
    "HouseholdCreate",
    "HouseholdResponse",
    # Document
    "DocumentCreate",
    "DocumentUpdate",
    "DocumentResponse",
    "DocumentListResponse",
    # Task
    "TaskCreate",
    "TaskUpdate",
    "TaskResponse",
    "TaskListResponse",
    # Finance
    "ExpenseCreate",
    "ExpenseUpdate",
    "ExpenseResponse",
    "IncomeCreate",
    "IncomeResponse",
    "BudgetCreate",
    "BudgetResponse",
]
