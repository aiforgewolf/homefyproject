"""Task schemas"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date, time
from uuid import UUID


# Task Category Schemas
class TaskCategoryBase(BaseModel):
    """Base task category schema"""
    name: str
    slug: str
    description: Optional[str] = None
    color: str = "#6B7280"
    icon: Optional[str] = None


class TaskCategoryResponse(TaskCategoryBase):
    """Task category response"""
    id: UUID
    sort_order: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# Task Schemas
class TaskBase(BaseModel):
    """Base task schema"""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: str = Field(default="pending", pattern="^(pending|in_progress|completed|cancelled)$")
    priority: str = Field(default="medium", pattern="^(low|medium|high|urgent)$")
    due_date: Optional[date] = None
    due_time: Optional[time] = None
    estimated_duration: Optional[int] = None  # minutes
    tags: Optional[List[str]] = None


class TaskCreate(TaskBase):
    """Task creation schema"""
    household_id: UUID
    assigned_to: Optional[UUID] = None
    category_id: Optional[UUID] = None
    linked_document_id: Optional[UUID] = None
    reminder_enabled: bool = False
    reminder_datetime: Optional[datetime] = None
    is_recurring: bool = False
    recurrence_pattern: Optional[dict] = None


class TaskUpdate(BaseModel):
    """Task update schema"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    status: Optional[str] = Field(None, pattern="^(pending|in_progress|completed|cancelled)$")
    priority: Optional[str] = Field(None, pattern="^(low|medium|high|urgent)$")
    assigned_to: Optional[UUID] = None
    category_id: Optional[UUID] = None
    due_date: Optional[date] = None
    due_time: Optional[time] = None
    estimated_duration: Optional[int] = None
    tags: Optional[List[str]] = None
    reminder_enabled: Optional[bool] = None
    reminder_datetime: Optional[datetime] = None


class TaskCompleteRequest(BaseModel):
    """Request to mark task as complete"""
    notes: Optional[str] = None


class TaskAssignRequest(BaseModel):
    """Request to assign task to user"""
    assigned_to: UUID


class TaskResponse(TaskBase):
    """Complete task response"""
    id: UUID
    household_id: UUID
    created_by: UUID
    assigned_to: Optional[UUID] = None
    category_id: Optional[UUID] = None
    linked_document_id: Optional[UUID] = None
    completed_at: Optional[datetime] = None
    is_recurring: bool
    recurrence_pattern: Optional[dict] = None
    parent_task_id: Optional[UUID] = None
    reminder_enabled: bool
    reminder_datetime: Optional[datetime] = None
    reminder_sent: bool
    created_at: datetime
    updated_at: datetime
    is_deleted: bool

    # Related data
    category: Optional[TaskCategoryResponse] = None
    creator_name: Optional[str] = None
    assignee_name: Optional[str] = None

    model_config = {"from_attributes": True}


class TaskListResponse(BaseModel):
    """Task list response with pagination"""
    success: bool = True
    data: List[TaskResponse]
    pagination: dict


class TaskDetailResponse(BaseModel):
    """Single task detail response"""
    success: bool = True
    data: TaskResponse


# Task Comment Schemas
class TaskCommentCreate(BaseModel):
    """Task comment creation"""
    comment: str = Field(..., min_length=1)


class TaskCommentResponse(BaseModel):
    """Task comment response"""
    id: UUID
    task_id: UUID
    user_id: UUID
    comment: str
    created_at: datetime
    updated_at: datetime
    user_name: Optional[str] = None

    model_config = {"from_attributes": True}


class TaskCalendarRequest(BaseModel):
    """Request for calendar view of tasks"""
    start_date: date
    end_date: date
    household_id: UUID
    assigned_to: Optional[UUID] = None
    status: Optional[List[str]] = None
