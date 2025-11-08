"""
Homefy Backend Test Suite

This package contains all tests for the Homefy backend application.

Test Structure:
- Unit tests: Fast, isolated tests for individual functions/classes
- Integration tests: Tests involving database, external services
- API tests: End-to-end API endpoint tests

Test Markers:
- @pytest.mark.unit: Unit tests
- @pytest.mark.integration: Integration tests
- @pytest.mark.slow: Slow running tests
- @pytest.mark.auth: Authentication tests
- @pytest.mark.documents: Document management tests
- @pytest.mark.tasks: Task management tests
- @pytest.mark.finance: Finance tracking tests
- @pytest.mark.ai: AI classification tests

Run specific test categories:
    pytest -m unit          # Run only unit tests
    pytest -m integration   # Run only integration tests
    pytest -m auth          # Run only auth tests
"""
