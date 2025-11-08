"""
Data factories for generating test data using Faker.

These factories create realistic test data for models and schemas.
Usage:
    from tests.utils.factories import UserFactory, DocumentFactory

    user = UserFactory.create()
    document = DocumentFactory.create(user_id=user.id)
"""

from datetime import datetime, timedelta
from typing import Optional
from uuid import uuid4
import random

from faker import Faker

from app.core.security import get_password_hash


fake = Faker()


class UserFactory:
    """Factory for creating test user data."""

    @staticmethod
    def create_data(
        email: Optional[str] = None,
        password: str = "TestPassword123!",
        full_name: Optional[str] = None,
        role: str = "member",
        is_active: bool = True,
    ) -> dict:
        """Create user data dictionary."""
        return {
            "email": email or fake.email(),
            "password": password,
            "hashed_password": get_password_hash(password),
            "full_name": full_name or fake.name(),
            "role": role,
            "is_active": is_active,
        }

    @staticmethod
    def create_registration_data(
        email: Optional[str] = None,
        password: str = "TestPassword123!",
        full_name: Optional[str] = None,
    ) -> dict:
        """Create user registration data."""
        return {
            "email": email or fake.email(),
            "password": password,
            "full_name": full_name or fake.name(),
        }

    @staticmethod
    def create_multiple(count: int = 3) -> list[dict]:
        """Create multiple user data dictionaries."""
        return [UserFactory.create_data() for _ in range(count)]


class HouseholdFactory:
    """Factory for creating test household data."""

    @staticmethod
    def create_data(
        name: Optional[str] = None,
        timezone: str = "America/New_York",
    ) -> dict:
        """Create household data dictionary."""
        return {
            "name": name or f"{fake.last_name()} Family",
            "timezone": timezone,
        }

    @staticmethod
    def create_multiple(count: int = 3) -> list[dict]:
        """Create multiple household data dictionaries."""
        return [HouseholdFactory.create_data() for _ in range(count)]


class DocumentFactory:
    """Factory for creating test document data."""

    CATEGORIES = ["receipt", "bill", "tax", "medical", "warranty", "id", "other"]
    TAGS = ["important", "urgent", "personal", "business", "archived", "review"]

    @staticmethod
    def create_data(
        title: Optional[str] = None,
        category: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[list[str]] = None,
        file_path: Optional[str] = None,
        file_type: str = "application/pdf",
    ) -> dict:
        """Create document data dictionary."""
        return {
            "title": title or fake.catch_phrase(),
            "category": category or random.choice(DocumentFactory.CATEGORIES),
            "description": description or fake.sentence(),
            "tags": tags or random.sample(DocumentFactory.TAGS, k=2),
            "file_path": file_path or f"documents/{uuid4()}/file.pdf",
            "file_type": file_type,
            "file_size": random.randint(10000, 5000000),
            "metadata": {
                "merchant": fake.company(),
                "amount": round(random.uniform(10, 500), 2),
                "date": fake.date_this_year().isoformat(),
            }
        }

    @staticmethod
    def create_receipt_data() -> dict:
        """Create receipt-specific document data."""
        return DocumentFactory.create_data(
            title=f"{fake.company()} Receipt",
            category="receipt",
            metadata={
                "merchant": fake.company(),
                "amount": round(random.uniform(10, 200), 2),
                "date": fake.date_this_year().isoformat(),
                "payment_method": random.choice(["credit_card", "debit_card", "cash"]),
            }
        )

    @staticmethod
    def create_bill_data() -> dict:
        """Create bill-specific document data."""
        return DocumentFactory.create_data(
            title=f"{fake.company()} Bill",
            category="bill",
            metadata={
                "merchant": fake.company(),
                "amount": round(random.uniform(50, 300), 2),
                "due_date": (datetime.now() + timedelta(days=random.randint(5, 30))).isoformat(),
                "account_number": fake.uuid4(),
            }
        )

    @staticmethod
    def create_multiple(count: int = 5) -> list[dict]:
        """Create multiple document data dictionaries."""
        return [DocumentFactory.create_data() for _ in range(count)]


class TaskFactory:
    """Factory for creating test task data."""

    PRIORITIES = ["low", "medium", "high", "urgent"]
    STATUSES = ["todo", "in_progress", "completed", "cancelled"]
    CATEGORIES = ["household", "personal", "work", "health", "financial"]

    @staticmethod
    def create_data(
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        status: str = "todo",
        category: Optional[str] = None,
        due_date: Optional[datetime] = None,
    ) -> dict:
        """Create task data dictionary."""
        return {
            "title": title or fake.sentence(nb_words=5),
            "description": description or fake.paragraph(),
            "priority": priority or random.choice(TaskFactory.PRIORITIES),
            "status": status,
            "category": category or random.choice(TaskFactory.CATEGORIES),
            "due_date": due_date or (datetime.now() + timedelta(days=random.randint(1, 30))),
            "is_recurring": random.choice([True, False]),
        }

    @staticmethod
    def create_urgent_task() -> dict:
        """Create urgent task data."""
        return TaskFactory.create_data(
            priority="urgent",
            due_date=datetime.now() + timedelta(days=1),
        )

    @staticmethod
    def create_multiple(count: int = 5) -> list[dict]:
        """Create multiple task data dictionaries."""
        return [TaskFactory.create_data() for _ in range(count)]


class ExpenseFactory:
    """Factory for creating test expense data."""

    CATEGORIES = ["groceries", "dining", "utilities", "transportation", "healthcare", "entertainment", "shopping"]
    PAYMENT_METHODS = ["credit_card", "debit_card", "cash", "bank_transfer"]

    @staticmethod
    def create_data(
        amount: Optional[float] = None,
        category: Optional[str] = None,
        merchant: Optional[str] = None,
        description: Optional[str] = None,
        payment_method: Optional[str] = None,
        date: Optional[datetime] = None,
    ) -> dict:
        """Create expense data dictionary."""
        return {
            "amount": amount or round(random.uniform(5, 500), 2),
            "category": category or random.choice(ExpenseFactory.CATEGORIES),
            "merchant": merchant or fake.company(),
            "description": description or fake.sentence(),
            "payment_method": payment_method or random.choice(ExpenseFactory.PAYMENT_METHODS),
            "date": date or fake.date_time_this_month(),
            "is_recurring": random.choice([True, False]),
        }

    @staticmethod
    def create_grocery_expense() -> dict:
        """Create grocery-specific expense data."""
        return ExpenseFactory.create_data(
            amount=round(random.uniform(50, 200), 2),
            category="groceries",
            merchant=random.choice(["Whole Foods", "Trader Joe's", "Safeway"]),
        )

    @staticmethod
    def create_multiple(count: int = 10) -> list[dict]:
        """Create multiple expense data dictionaries."""
        return [ExpenseFactory.create_data() for _ in range(count)]


class BudgetFactory:
    """Factory for creating test budget data."""

    @staticmethod
    def create_data(
        category: Optional[str] = None,
        amount: Optional[float] = None,
        period: str = "monthly",
    ) -> dict:
        """Create budget data dictionary."""
        return {
            "category": category or random.choice(ExpenseFactory.CATEGORIES),
            "amount": amount or round(random.uniform(100, 2000), 2),
            "period": period,
            "start_date": datetime.now().replace(day=1),
            "end_date": datetime.now().replace(day=28),
        }

    @staticmethod
    def create_multiple(count: int = 5) -> list[dict]:
        """Create multiple budget data dictionaries."""
        return [BudgetFactory.create_data() for _ in range(count)]


class CalendarEventFactory:
    """Factory for creating test calendar event data."""

    EVENT_TYPES = ["appointment", "reminder", "task", "meeting", "personal"]

    @staticmethod
    def create_data(
        title: Optional[str] = None,
        description: Optional[str] = None,
        event_type: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        location: Optional[str] = None,
    ) -> dict:
        """Create calendar event data dictionary."""
        start = start_time or (datetime.now() + timedelta(days=random.randint(1, 30)))
        end = end_time or (start + timedelta(hours=random.randint(1, 4)))

        return {
            "title": title or fake.sentence(nb_words=4),
            "description": description or fake.paragraph(),
            "event_type": event_type or random.choice(CalendarEventFactory.EVENT_TYPES),
            "start_time": start,
            "end_time": end,
            "location": location or fake.address(),
            "is_all_day": False,
            "is_recurring": random.choice([True, False]),
        }

    @staticmethod
    def create_multiple(count: int = 5) -> list[dict]:
        """Create multiple calendar event data dictionaries."""
        return [CalendarEventFactory.create_data() for _ in range(count)]


# Helper functions for creating complete test scenarios

def create_test_user_with_household() -> tuple[dict, dict]:
    """Create user data with associated household."""
    household = HouseholdFactory.create_data()
    user = UserFactory.create_data()
    return user, household


def create_test_expense_with_document() -> tuple[dict, dict]:
    """Create expense data with associated receipt document."""
    document = DocumentFactory.create_receipt_data()
    expense = ExpenseFactory.create_data(
        amount=document["metadata"]["amount"],
        merchant=document["metadata"]["merchant"],
    )
    return expense, document


def create_test_task_with_event() -> tuple[dict, dict]:
    """Create task data with associated calendar event."""
    task = TaskFactory.create_data()
    event = CalendarEventFactory.create_data(
        title=task["title"],
        description=task["description"],
        start_time=task["due_date"],
    )
    return task, event
