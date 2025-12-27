"""
Unit tests for TaskService (business logic layer)

Tests the service layer implementation with focus on:
- create_task(description: str) -> Task
- get_task(task_id: int) -> Optional[Task]
- update_task(task_id: int, description: str) -> Task
- delete_task(task_id: int) -> bool
- mark_complete(task_id: int) -> Task
- list_tasks() -> List[Task]

TDD Approach: RED phase - these tests will FAIL until TaskService is implemented
"""

import unittest
from datetime import datetime
from src.todo_app import Task, InMemoryTaskStorage, TaskService


class TestTaskService(unittest.TestCase):
    """Test suite for TaskService class"""

    def setUp(self):
        """Set up fresh storage and service for each test"""
        self.storage = InMemoryTaskStorage()
        self.service = TaskService(self.storage)

    def test_service_initialization(self):
        """Test that service initializes with storage"""
        # Arrange & Act
        service = TaskService(InMemoryTaskStorage())

        # Assert
        self.assertIsNotNone(service)
        # Service should have access to storage
        self.assertEqual(len(service.list_tasks()), 0)

    # ========================================================================
    # Tests for create_task (Tasks T022-T024)
    # ========================================================================

    def test_create_task_success(self):
        """Test creating a task with valid description"""
        # Arrange
        description = "Buy groceries"

        # Act
        task = self.service.create_task(description)

        # Assert
        self.assertIsNotNone(task)
        self.assertEqual(task.id, 1001)  # First task should have ID 1001
        self.assertEqual(task.description, "Buy groceries")
        self.assertEqual(task.status, "pending")
        self.assertIsNotNone(task.created)
        self.assertIsNone(task.completed)
        self.assertIsInstance(task.created, datetime)

    def test_create_task_strips_whitespace(self):
        """Test that create_task strips leading/trailing whitespace"""
        # Arrange
        description = "  Buy groceries  "

        # Act
        task = self.service.create_task(description)

        # Assert
        self.assertEqual(task.description, "Buy groceries")

    def test_create_task_empty_description(self):
        """Test that creating task with empty description raises ValueError"""
        # Arrange
        description = ""

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.create_task(description)

        self.assertIn("cannot be empty", str(context.exception).lower())

    def test_create_task_whitespace_only_description(self):
        """Test that creating task with whitespace-only description raises ValueError"""
        # Arrange
        description = "   "

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.create_task(description)

        self.assertIn("cannot be empty", str(context.exception).lower())

    def test_create_task_too_long_description(self):
        """Test that creating task with description > 500 chars raises ValueError"""
        # Arrange
        description = "A" * 501  # 501 characters

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.create_task(description)

        self.assertIn("500", str(context.exception))

    def test_create_task_exactly_500_chars(self):
        """Test that creating task with exactly 500 chars succeeds"""
        # Arrange
        description = "A" * 500  # Exactly 500 characters

        # Act
        task = self.service.create_task(description)

        # Assert
        self.assertEqual(len(task.description), 500)

    def test_create_multiple_tasks_increments_id(self):
        """Test that creating multiple tasks increments IDs correctly"""
        # Arrange & Act
        task1 = self.service.create_task("Task 1")
        task2 = self.service.create_task("Task 2")
        task3 = self.service.create_task("Task 3")

        # Assert
        self.assertEqual(task1.id, 1001)
        self.assertEqual(task2.id, 1002)
        self.assertEqual(task3.id, 1003)

    # ========================================================================
    # Tests for list_tasks (Task T025)
    # ========================================================================

    def test_list_tasks_empty(self):
        """Test listing tasks when no tasks exist"""
        # Arrange
        # Empty service

        # Act
        tasks = self.service.list_tasks()

        # Assert
        self.assertEqual(len(tasks), 0)
        self.assertIsInstance(tasks, list)

    def test_list_tasks_with_tasks(self):
        """Test listing tasks when tasks exist"""
        # Arrange
        self.service.create_task("Task 1")
        self.service.create_task("Task 2")
        self.service.create_task("Task 3")

        # Act
        tasks = self.service.list_tasks()

        # Assert
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].description, "Task 1")
        self.assertEqual(tasks[1].description, "Task 2")
        self.assertEqual(tasks[2].description, "Task 3")

    def test_list_tasks_sorted_by_created(self):
        """Test that list_tasks returns tasks sorted by creation date (oldest first)"""
        # Arrange
        import time
        task1 = self.service.create_task("First task")
        time.sleep(0.001)  # Ensure different timestamps
        task2 = self.service.create_task("Second task")
        time.sleep(0.001)
        task3 = self.service.create_task("Third task")

        # Act
        tasks = self.service.list_tasks()

        # Assert
        self.assertEqual(len(tasks), 3)
        # Should be in creation order (oldest first)
        self.assertEqual(tasks[0].id, task1.id)
        self.assertEqual(tasks[1].id, task2.id)
        self.assertEqual(tasks[2].id, task3.id)
        # Timestamps should be in ascending order
        self.assertLessEqual(tasks[0].created, tasks[1].created)
        self.assertLessEqual(tasks[1].created, tasks[2].created)

    # ========================================================================
    # Tests for get_task (User Story 2 - T040)
    # ========================================================================

    def test_get_task_success(self):
        """Test getting an existing task by ID"""
        # Arrange
        created_task = self.service.create_task("Buy groceries")

        # Act
        retrieved_task = self.service.get_task(created_task.id)

        # Assert
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, created_task.id)
        self.assertEqual(retrieved_task.description, "Buy groceries")

    def test_get_task_not_found(self):
        """Test getting a non-existent task returns None"""
        # Arrange
        # No tasks created

        # Act
        task = self.service.get_task(9999)

        # Assert
        self.assertIsNone(task)

    # ========================================================================
    # Tests for mark_complete (User Story 2 - T041-T043)
    # ========================================================================

    def test_mark_complete_success(self):
        """Test marking a pending task as completed"""
        # Arrange
        task = self.service.create_task("Buy groceries")
        self.assertEqual(task.status, "pending")

        # Act
        completed_task = self.service.mark_complete(task.id)

        # Assert
        self.assertEqual(completed_task.status, "completed")
        self.assertIsNotNone(completed_task.completed)
        self.assertIsInstance(completed_task.completed, datetime)
        # Completed timestamp should be after or equal to created timestamp
        self.assertGreaterEqual(completed_task.completed, completed_task.created)

    def test_mark_complete_not_found(self):
        """Test marking a non-existent task raises ValueError"""
        # Arrange
        # No tasks created

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.mark_complete(9999)

        self.assertIn("not found", str(context.exception).lower())

    def test_mark_complete_already_completed(self):
        """Test marking an already completed task raises ValueError"""
        # Arrange
        task = self.service.create_task("Buy groceries")
        self.service.mark_complete(task.id)  # Mark it complete first

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.mark_complete(task.id)  # Try to complete again

        self.assertIn("already completed", str(context.exception).lower())

    # ========================================================================
    # Tests for update_task (User Story 3 - T054-T056)
    # ========================================================================

    def test_update_task_success(self):
        """Test updating a task's description"""
        # Arrange
        task = self.service.create_task("Buy groceries")
        original_created = task.created

        # Act
        updated_task = self.service.update_task(task.id, "Buy organic groceries")

        # Assert
        self.assertEqual(updated_task.id, task.id)
        self.assertEqual(updated_task.description, "Buy organic groceries")
        self.assertEqual(updated_task.status, "pending")
        self.assertEqual(updated_task.created, original_created)  # Should preserve timestamp

    def test_update_task_not_found(self):
        """Test updating a non-existent task raises ValueError"""
        # Arrange
        # No tasks created

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.update_task(9999, "New description")

        self.assertIn("not found", str(context.exception).lower())

    def test_update_task_empty_description(self):
        """Test updating with empty description raises ValueError"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.update_task(task.id, "")

        self.assertIn("cannot be empty", str(context.exception).lower())

    def test_update_task_too_long_description(self):
        """Test updating with description > 500 chars raises ValueError"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            self.service.update_task(task.id, "A" * 501)

        self.assertIn("500", str(context.exception))

    def test_update_task_preserves_completion_status(self):
        """Test that updating a completed task preserves its completion status"""
        # Arrange
        task = self.service.create_task("Buy groceries")
        completed_task = self.service.mark_complete(task.id)
        original_completed_time = completed_task.completed

        # Act
        updated_task = self.service.update_task(task.id, "Buy organic groceries")

        # Assert
        self.assertEqual(updated_task.status, "completed")
        self.assertEqual(updated_task.completed, original_completed_time)

    # ========================================================================
    # Tests for delete_task (User Story 4 - T063-T064)
    # ========================================================================

    def test_delete_task_success(self):
        """Test deleting an existing task"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act
        result = self.service.delete_task(task.id)

        # Assert
        self.assertTrue(result)
        # Task should no longer exist
        self.assertIsNone(self.service.get_task(task.id))
        self.assertEqual(len(self.service.list_tasks()), 0)

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task returns False"""
        # Arrange
        # No tasks created

        # Act
        result = self.service.delete_task(9999)

        # Assert
        self.assertFalse(result)

    def test_delete_task_multiple_tasks(self):
        """Test deleting one task doesn't affect others"""
        # Arrange
        task1 = self.service.create_task("Task 1")
        task2 = self.service.create_task("Task 2")
        task3 = self.service.create_task("Task 3")

        # Act
        result = self.service.delete_task(task2.id)

        # Assert
        self.assertTrue(result)
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].id, task1.id)
        self.assertEqual(tasks[1].id, task3.id)

    # ========================================================================
    # Integration tests
    # ========================================================================

    def test_full_task_lifecycle(self):
        """Test complete task lifecycle: create → update → complete → delete"""
        # Create
        task = self.service.create_task("Buy groceries")
        self.assertEqual(task.status, "pending")

        # Update
        updated = self.service.update_task(task.id, "Buy organic groceries")
        self.assertEqual(updated.description, "Buy organic groceries")
        self.assertEqual(updated.status, "pending")

        # Complete
        completed = self.service.mark_complete(task.id)
        self.assertEqual(completed.status, "completed")
        self.assertIsNotNone(completed.completed)

        # Delete
        deleted = self.service.delete_task(task.id)
        self.assertTrue(deleted)
        self.assertEqual(len(self.service.list_tasks()), 0)


if __name__ == "__main__":
    unittest.main()
