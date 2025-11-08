"""Task models"""

from sqlalchemy import Column, String, Boolean, DateTime, Date, Time, Integer, ForeignKey, Text, ARRAY, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from ..core.database import Base


class Task(Base):
    """Task model for household task management"""

    __tablename__ = "tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=False, index=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=False, index=True)
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("task_categories.id", ondelete="SET NULL"), nullable=True, index=True)

    # Task details
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="pending", nullable=False, index=True)  # pending, in_progress, completed, cancelled
    priority = Column(String(50), default="medium", nullable=False, index=True)  # low, medium, high, urgent

    # Dates
    due_date = Column(Date, nullable=True, index=True)
    due_time = Column(Time, nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    # Recurrence (for recurring tasks)
    is_recurring = Column(Boolean, default=False, nullable=False)
    recurrence_pattern = Column(Text, nullable=True)  # JSON as text: {frequency: 'daily|weekly|monthly', interval: 1, days: [0,1,2...]}
    parent_task_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id", ondelete="SET NULL"), nullable=True)

    # Related documents
    linked_document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id", ondelete="SET NULL"), nullable=True)

    # Reminders
    reminder_enabled = Column(Boolean, default=False, nullable=False)
    reminder_datetime = Column(DateTime(timezone=True), nullable=True)
    reminder_sent = Column(Boolean, default=False, nullable=False)

    # Metadata
    estimated_duration = Column(Integer, nullable=True)  # Minutes
    tags = Column(ARRAY(Text), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Soft delete
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    household = relationship("Household", back_populates="tasks")
    creator = relationship("User", back_populates="created_tasks", foreign_keys=[created_by])
    assignee = relationship("User", back_populates="assigned_tasks", foreign_keys=[assigned_to])
    category = relationship("TaskCategory", back_populates="tasks")
    linked_document = relationship("Document", back_populates="linked_tasks")
    comments = relationship("TaskComment", back_populates="task", cascade="all, delete-orphan")
    parent_task = relationship("Task", remote_side=[id], back_populates="subtasks")
    subtasks = relationship("Task", back_populates="parent_task")

    def __repr__(self):
        return f"<Task(id={self.id}, title={self.title}, status={self.status})>"


class TaskComment(Base):
    """Task comments for collaboration"""

    __tablename__ = "task_comments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    task_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=False, index=True)
    comment = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    task = relationship("Task", back_populates="comments")

    def __repr__(self):
        return f"<TaskComment(id={self.id}, task_id={self.task_id})>"
