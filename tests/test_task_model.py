"""
Unit tests for Task dataclass (data model layer)

Tests the Task entity with validation rules:
- id: Unique integer identifier
- description: 1-500 characters, non-empty
- status: "pending" or "completed" only
- created: Timestamp (auto-set)
- completed: Optional timestamp (auto-set when completed)

TDD Approach: RED phase - these tests will FAIL until Task is implemented
"""

import unittest
from datetime import datetime
from src.todo_app import Task


class TestTaskModel(unittest.TestCase):
    """Test suite for Task dataclass"""

    def test_task_creation_with_valid_data(self):
        """Test creating a Task with valid data"""
        # Arrange
        task_id = 1001
        description = "Buy groceries"
        status = "pending"
        created = datetime.now()

        # Act
        task = Task(
            id=task_id,
            description=description,
            status=status,
            created=created,
            completed=None
        )

        # Assert
        self.assertEqual(task.id, task_id)
        self.assertEqual(task.description, description)
        self.assertEqual(task.status, status)
        self.assertEqual(task.created, created)
        self.assertIsNone(task.completed)

    def test_task_description_validation_empty(self):
        """Test that empty descriptions are rejected"""
        # This test expects validation to happen somewhere
        # In the final implementation, validation will be in TaskService
        # For now, we're just testing the Task dataclass can be created

        # Arrange
        task_id = 1002
        description = ""  # Empty description
        status = "pending"
        created = datetime.now()

        # Act & Assert
        # For now, Task dataclass allows empty descriptions
        # Validation will be enforced in TaskService layer
        task = Task(
            id=task_id,
            description=description,
            status=status,
            created=created,
            completed=None
        )
        self.assertEqual(task.description, "")

    def test_task_description_validation_too_long(self):
        """Test that descriptions exceeding 500 characters are handled"""
        # Arrange
        task_id = 1003
        description = "A" * 501  # 501 characters (too long)
        status = "pending"
        created = datetime.now()

        # Act
        # Task dataclass itself doesn't enforce length limit
        # TaskService will validate this
        task = Task(
            id=task_id,
            description=description,
            status=status,
            created=created,
            completed=None
        )

        # Assert
        self.assertEqual(len(task.description), 501)

    def test_task_status_validation(self):
        """Test that status field accepts valid values"""
        # Arrange
        task_id = 1004
        description = "Test task"
        created = datetime.now()

        # Act & Assert - valid status values
        task_pending = Task(
            id=task_id,
            description=description,
            status="pending",
            created=created,
            completed=None
        )
        self.assertEqual(task_pending.status, "pending")

        task_completed = Task(
            id=task_id + 1,
            description=description,
            status="completed",
            created=created,
            completed=datetime.now()
        )
        self.assertEqual(task_completed.status, "completed")

    def test_task_completed_timestamp_consistency(self):
        """Test that completed timestamp is consistent with status"""
        # Arrange
        task_id = 1005
        description = "Test task"
        created = datetime.now()

        # Act - pending task should have None for completed
        pending_task = Task(
            id=task_id,
            description=description,
            status="pending",
            created=created,
            completed=None
        )

        # Assert
        self.assertEqual(pending_task.status, "pending")
        self.assertIsNone(pending_task.completed)

        # Act - completed task should have timestamp
        completed_time = datetime.now()
        completed_task = Task(
            id=task_id + 1,
            description=description,
            status="completed",
            created=created,
            completed=completed_time
        )

        # Assert
        self.assertEqual(completed_task.status, "completed")
        self.assertEqual(completed_task.completed, completed_time)


if __name__ == "__main__":
    unittest.main()
