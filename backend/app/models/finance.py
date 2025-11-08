"""Finance models: Expenses, Income, and Budgets"""

from sqlalchemy import Column, String, Boolean, DateTime, Date, ForeignKey, Text, ARRAY, DECIMAL, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from ..core.database import Base


class Expense(Base):
    """Expense tracking model"""

    __tablename__ = "expenses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=False, index=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=False, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("expense_categories.id", ondelete="RESTRICT"), nullable=False, index=True)

    # Expense details
    amount = Column(DECIMAL(12, 2), nullable=False)
    currency = Column(String(3), default="USD", nullable=False)
    description = Column(Text, nullable=True)
    merchant = Column(String(255), nullable=True)

    # Date
    expense_date = Column(Date, nullable=False, index=True)

    # Payment method
    payment_method = Column(String(50), nullable=True)  # cash, credit_card, debit_card, bank_transfer, etc.

    # Related documents
    receipt_document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id", ondelete="SET NULL"), nullable=True, index=True)

    # Metadata
    tags = Column(ARRAY(Text), nullable=True)
    notes = Column(Text, nullable=True)
    is_recurring = Column(Boolean, default=False, nullable=False)
    recurrence_pattern = Column(Text, nullable=True)  # JSON as text

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Soft delete
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    household = relationship("Household", back_populates="expenses")
    creator = relationship("User", back_populates="created_expenses", foreign_keys=[created_by])
    category = relationship("ExpenseCategory", back_populates="expenses")
    receipt_document = relationship("Document", back_populates="linked_expenses")

    def __repr__(self):
        return f"<Expense(id={self.id}, amount={self.amount}, date={self.expense_date})>"


class Income(Base):
    """Income tracking model"""

    __tablename__ = "income"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=False, index=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=False, index=True)

    # Income details
    amount = Column(DECIMAL(12, 2), nullable=False)
    currency = Column(String(3), default="USD", nullable=False)
    source = Column(String(255), nullable=False)  # salary, freelance, investment, gift, etc.
    description = Column(Text, nullable=True)

    # Date
    income_date = Column(Date, nullable=False, index=True)

    # Metadata
    tags = Column(ARRAY(Text), nullable=True)
    notes = Column(Text, nullable=True)
    is_recurring = Column(Boolean, default=False, nullable=False)
    recurrence_pattern = Column(Text, nullable=True)  # JSON as text

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Soft delete
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    household = relationship("Household", back_populates="income")
    creator = relationship("User", back_populates="created_income", foreign_keys=[created_by])

    def __repr__(self):
        return f"<Income(id={self.id}, amount={self.amount}, source={self.source})>"


class Budget(Base):
    """Monthly budget limits by category"""

    __tablename__ = "budgets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=False, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("expense_categories.id", ondelete="CASCADE"), nullable=False, index=True)

    # Budget details
    monthly_limit = Column(DECIMAL(12, 2), nullable=False)
    currency = Column(String(3), default="USD", nullable=False)

    # Time period
    start_date = Column(Date, nullable=False, index=True)
    end_date = Column(Date, nullable=True)  # NULL = ongoing

    # Alerts
    alert_threshold = Column(DECIMAL(5, 2), default=0.80, nullable=False)  # Alert at 80% of budget
    alert_enabled = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    household = relationship("Household", back_populates="budgets")
    category = relationship("ExpenseCategory", back_populates="budgets")

    def __repr__(self):
        return f"<Budget(id={self.id}, category_id={self.category_id}, limit={self.monthly_limit})>"


class ActivityLog(Base):
    """Activity log for tracking important user actions"""

    __tablename__ = "activity_log"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=True, index=True)
    action = Column(String(100), nullable=False, index=True)  # 'document.upload', 'task.create', 'expense.create'
    entity_type = Column(String(50), nullable=True)  # 'document', 'task', 'expense'
    entity_id = Column(UUID(as_uuid=True), nullable=True)
    metadata_json = Column(Text, default="{}", nullable=False)  # JSON as text (renamed from metadata to avoid SQLAlchemy conflict)
    ip_address = Column(String(45), nullable=True)  # IPv6 max length
    user_agent = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)

    def __repr__(self):
        return f"<ActivityLog(id={self.id}, action={self.action})>"
