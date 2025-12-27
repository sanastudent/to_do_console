"""
Test Suite for Todo Console Application - Phase 1

This package contains all test modules following TDD (Test-Driven Development):
- test_task_model.py: Task dataclass unit tests
- test_storage.py: InMemoryTaskStorage unit tests
- test_service.py: TaskService business logic tests
- test_cli.py: TodoCLI integration tests

Running Tests:
    # Run all tests
    python -m unittest discover tests

    # Run specific test module
    python -m unittest tests.test_task_model
    python -m unittest tests.test_storage
    python -m unittest tests.test_service
    python -m unittest tests.test_cli

    # Run specific test class
    python -m unittest tests.test_task_model.TestTask

    # Run specific test method
    python -m unittest tests.test_task_model.TestTask.test_task_creation

Testing Framework: unittest (Python standard library)
Test Coverage: Follows Red-Green-Refactor TDD workflow
"""

# Test suite metadata
__test_framework__ = "unittest"
__test_approach__ = "TDD (Red-Green-Refactor)"
