"""
Performance Testing with Locust

Load testing for Homefy API endpoints to ensure performance targets:
- API response time: p95 <500ms
- Document upload time: <3s for 5MB file
- AI classification time: <5s per document
- Dashboard load time: <2s
- Task list rendering: <1s for 100 tasks

Run with:
    locust -f performance/locustfile.py --host=http://localhost:8000

Usage:
    # Test with 10 users ramping up over 5 seconds
    locust -f performance/locustfile.py --host=http://localhost:8000 -u 10 -r 2 --headless

    # Run with web UI
    locust -f performance/locustfile.py --host=http://localhost:8000
"""

from locust import HttpUser, task, between, events
import random
import json
from datetime import datetime, timedelta


class HomefyUser(HttpUser):
    """
    Simulates a Homefy user performing typical operations.

    Wait time between tasks: 1-3 seconds (simulating user think time)
    """

    wait_time = between(1, 3)

    def on_start(self):
        """
        Called when a user starts - performs login.
        """
        # Login to get access token
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"testuser{random.randint(1, 100)}@example.com",
            "password": "TestPassword123!"
        })

        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get("data", {}).get("access_token")
            self.headers = {"Authorization": f"Bearer {self.access_token}"}
        else:
            # If login fails, register new user
            self.register_and_login()

    def register_and_login(self):
        """Register a new user and login."""
        email = f"user{random.randint(1000, 9999)}@example.com"

        # Register
        self.client.post("/api/v1/auth/register", json={
            "email": email,
            "password": "TestPassword123!",
            "full_name": "Test User"
        })

        # Login
        response = self.client.post("/api/v1/auth/login", json={
            "email": email,
            "password": "TestPassword123!"
        })

        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get("data", {}).get("access_token")
            self.headers = {"Authorization": f"Bearer {self.access_token}"}

    @task(10)
    def view_dashboard(self):
        """
        View dashboard - most common operation.
        Target: <2s response time
        """
        with self.client.get(
            "/api/v1/dashboard",
            headers=self.headers,
            catch_response=True,
            name="Dashboard Load"
        ) as response:
            if response.elapsed.total_seconds() > 2:
                response.failure(f"Dashboard load took {response.elapsed.total_seconds():.2f}s (target: <2s)")

    @task(8)
    def list_documents(self):
        """
        List documents with pagination.
        Target: p95 <500ms
        """
        params = {
            "page": random.randint(1, 5),
            "page_size": 20
        }

        with self.client.get(
            "/api/v1/documents",
            headers=self.headers,
            params=params,
            catch_response=True,
            name="List Documents"
        ) as response:
            if response.elapsed.total_seconds() > 0.5:
                response.failure(f"List documents took {response.elapsed.total_seconds():.2f}s (target: <500ms)")

    @task(6)
    def list_tasks(self):
        """
        List tasks.
        Target: <1s for 100 tasks
        """
        with self.client.get(
            "/api/v1/tasks",
            headers=self.headers,
            catch_response=True,
            name="List Tasks"
        ) as response:
            if response.elapsed.total_seconds() > 1:
                response.failure(f"List tasks took {response.elapsed.total_seconds():.2f}s (target: <1s)")

    @task(5)
    def list_expenses(self):
        """
        List expenses with filtering.
        Target: p95 <500ms
        """
        params = {
            "category": random.choice(["groceries", "dining", "utilities", None]),
            "start_date": (datetime.now() - timedelta(days=30)).isoformat(),
            "end_date": datetime.now().isoformat()
        }

        self.client.get(
            "/api/v1/expenses",
            headers=self.headers,
            params={k: v for k, v in params.items() if v is not None},
            name="List Expenses"
        )

    @task(3)
    def create_task(self):
        """
        Create a new task.
        Target: p95 <500ms
        """
        task_data = {
            "title": f"Test Task {random.randint(1, 1000)}",
            "description": "Load test task",
            "priority": random.choice(["low", "medium", "high"]),
            "status": "todo",
            "due_date": (datetime.now() + timedelta(days=random.randint(1, 30))).isoformat()
        }

        self.client.post(
            "/api/v1/tasks",
            headers=self.headers,
            json=task_data,
            name="Create Task"
        )

    @task(3)
    def create_expense(self):
        """
        Create a new expense.
        Target: p95 <500ms
        """
        expense_data = {
            "amount": round(random.uniform(10, 500), 2),
            "category": random.choice(["groceries", "dining", "utilities", "transportation"]),
            "merchant": f"Merchant {random.randint(1, 100)}",
            "description": "Load test expense",
            "date": datetime.now().isoformat()
        }

        self.client.post(
            "/api/v1/expenses",
            headers=self.headers,
            json=expense_data,
            name="Create Expense"
        )

    @task(2)
    def update_task(self):
        """Update an existing task."""
        # Get task list first
        response = self.client.get(
            "/api/v1/tasks",
            headers=self.headers,
            params={"page_size": 1}
        )

        if response.status_code == 200:
            data = response.json()
            items = data.get("items", [])

            if items:
                task_id = items[0]["id"]

                self.client.put(
                    f"/api/v1/tasks/{task_id}",
                    headers=self.headers,
                    json={"status": "completed"},
                    name="Update Task"
                )

    @task(1)
    def search_documents(self):
        """
        Search documents.
        Target: p95 <500ms
        """
        search_terms = ["receipt", "bill", "medical", "tax", "grocery"]

        self.client.get(
            "/api/v1/documents/search",
            headers=self.headers,
            params={"q": random.choice(search_terms)},
            name="Search Documents"
        )


class AdminUser(HttpUser):
    """
    Simulates admin user performing administrative operations.
    Less frequent, more intensive operations.
    """

    wait_time = between(5, 10)
    weight = 1  # Fewer admin users compared to regular users

    def on_start(self):
        """Login as admin."""
        response = self.client.post("/api/v1/auth/login", json={
            "email": "admin@example.com",
            "password": "AdminPassword123!"
        })

        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get("data", {}).get("access_token")
            self.headers = {"Authorization": f"Bearer {self.access_token}"}

    @task
    def view_household_data(self):
        """View household-wide data and analytics."""
        self.client.get(
            "/api/v1/household/analytics",
            headers=self.headers,
            name="Household Analytics"
        )

    @task
    def export_data(self):
        """Export household data (intensive operation)."""
        self.client.get(
            "/api/v1/export/all",
            headers=self.headers,
            name="Export Data"
        )


# Performance thresholds for reporting
@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Print performance targets when test starts."""
    print("\n" + "="*80)
    print("PERFORMANCE TARGETS:")
    print("  - API response time (p95): <500ms")
    print("  - Document upload: <3s for 5MB file")
    print("  - AI classification: <5s per document")
    print("  - Dashboard load: <2s")
    print("  - Task list (100 items): <1s")
    print("="*80 + "\n")


@events.quitting.add_listener
def on_quitting(environment, **kwargs):
    """Check if performance targets were met."""
    print("\n" + "="*80)
    print("PERFORMANCE TEST SUMMARY")
    print("="*80)

    stats = environment.stats

    # Check p95 response times
    for name, stat in stats.entries.items():
        if stat.num_requests > 0:
            p95 = stat.get_response_time_percentile(0.95)
            target = 500  # Default target

            if "Dashboard" in name:
                target = 2000
            elif "Tasks" in name:
                target = 1000

            status = "✓ PASS" if p95 < target else "✗ FAIL"
            print(f"{status} - {name}: p95={p95:.0f}ms (target: <{target}ms)")

    print("="*80 + "\n")
