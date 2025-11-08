"""Finance schemas: Expenses, Income, and Budgets"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal


# Expense Category Schemas
class ExpenseCategoryBase(BaseModel):
    """Base expense category schema"""
    name: str
    slug: str
    description: Optional[str] = None
    color: str = "#6B7280"
    icon: Optional[str] = None


class ExpenseCategoryCreate(ExpenseCategoryBase):
    """Expense category creation"""
    household_id: Optional[UUID] = None  # NULL for global categories
    parent_id: Optional[UUID] = None


class ExpenseCategoryResponse(ExpenseCategoryBase):
    """Expense category response"""
    id: UUID
    household_id: Optional[UUID] = None
    parent_id: Optional[UUID] = None
    sort_order: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# Expense Schemas
class ExpenseBase(BaseModel):
    """Base expense schema"""
    amount: Decimal = Field(..., gt=0, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    description: Optional[str] = None
    merchant: Optional[str] = None
    expense_date: date
    payment_method: Optional[str] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None


class ExpenseCreate(ExpenseBase):
    """Expense creation schema"""
    household_id: UUID
    category_id: UUID
    receipt_document_id: Optional[UUID] = None
    is_recurring: bool = False
    recurrence_pattern: Optional[dict] = None


class ExpenseUpdate(BaseModel):
    """Expense update schema"""
    amount: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    description: Optional[str] = None
    merchant: Optional[str] = None
    category_id: Optional[UUID] = None
    expense_date: Optional[date] = None
    payment_method: Optional[str] = None
    receipt_document_id: Optional[UUID] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None


class ExpenseResponse(ExpenseBase):
    """Complete expense response"""
    id: UUID
    household_id: UUID
    created_by: UUID
    category_id: UUID
    receipt_document_id: Optional[UUID] = None
    is_recurring: bool
    recurrence_pattern: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    is_deleted: bool

    # Related data
    category: Optional[ExpenseCategoryResponse] = None
    creator_name: Optional[str] = None

    model_config = {"from_attributes": True}


class ExpenseListResponse(BaseModel):
    """Expense list response with pagination"""
    success: bool = True
    data: List[ExpenseResponse]
    pagination: dict


# Income Schemas
class IncomeBase(BaseModel):
    """Base income schema"""
    amount: Decimal = Field(..., gt=0, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    source: str = Field(..., min_length=1)
    description: Optional[str] = None
    income_date: date
    tags: Optional[List[str]] = None
    notes: Optional[str] = None


class IncomeCreate(IncomeBase):
    """Income creation schema"""
    household_id: UUID
    is_recurring: bool = False
    recurrence_pattern: Optional[dict] = None


class IncomeUpdate(BaseModel):
    """Income update schema"""
    amount: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    source: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    income_date: Optional[date] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None


class IncomeResponse(IncomeBase):
    """Complete income response"""
    id: UUID
    household_id: UUID
    created_by: UUID
    is_recurring: bool
    recurrence_pattern: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    is_deleted: bool

    # Related data
    creator_name: Optional[str] = None

    model_config = {"from_attributes": True}


class IncomeListResponse(BaseModel):
    """Income list response with pagination"""
    success: bool = True
    data: List[IncomeResponse]
    pagination: dict


# Budget Schemas
class BudgetBase(BaseModel):
    """Base budget schema"""
    monthly_limit: Decimal = Field(..., gt=0, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    alert_threshold: Decimal = Field(default=Decimal("0.80"), ge=0, le=1)
    alert_enabled: bool = True


class BudgetCreate(BudgetBase):
    """Budget creation schema"""
    household_id: UUID
    category_id: UUID
    start_date: date
    end_date: Optional[date] = None


class BudgetUpdate(BaseModel):
    """Budget update schema"""
    monthly_limit: Optional[Decimal] = Field(None, gt=0, decimal_places=2)
    alert_threshold: Optional[Decimal] = Field(None, ge=0, le=1)
    alert_enabled: Optional[bool] = None
    end_date: Optional[date] = None


class BudgetResponse(BudgetBase):
    """Complete budget response"""
    id: UUID
    household_id: UUID
    category_id: UUID
    start_date: date
    end_date: Optional[date] = None
    created_at: datetime
    updated_at: datetime

    # Related data
    category: Optional[ExpenseCategoryResponse] = None

    model_config = {"from_attributes": True}


class BudgetListResponse(BaseModel):
    """Budget list response"""
    success: bool = True
    data: List[BudgetResponse]


# Analytics Schemas
class CategorySpending(BaseModel):
    """Spending by category"""
    category_id: UUID
    category_name: str
    category_color: str
    total_amount: Decimal
    transaction_count: int
    percentage: Decimal


class MonthlySpending(BaseModel):
    """Monthly spending summary"""
    month: str  # YYYY-MM format
    total_expenses: Decimal
    total_income: Decimal
    net: Decimal
    expense_count: int
    income_count: int


class BudgetVsActual(BaseModel):
    """Budget vs actual spending"""
    category_id: UUID
    category_name: str
    category_color: str
    budget_amount: Decimal
    actual_amount: Decimal
    remaining: Decimal
    percentage_used: Decimal
    is_over_budget: bool


class SpendingAnalyticsResponse(BaseModel):
    """Spending analytics response"""
    success: bool = True
    data: dict
    period: dict  # start_date, end_date


class BudgetSummaryResponse(BaseModel):
    """Monthly budget summary"""
    success: bool = True
    data: dict
    month: str
    total_budget: Decimal
    total_spent: Decimal
    total_remaining: Decimal
    categories: List[BudgetVsActual]
