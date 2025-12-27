"""
Unit tests for InMemoryTaskStorage (storage layer)

Tests the storage layer implementation with focus on:
- add(task: Task) -> None
- get(task_id: int) -> Optional[Task]
- update(task: Task) -> None
- delete(task_id: int) -> bool
- list_all() -> List[Task]
- get_next_id() -> int

TDD Approach: RED phase - these tests will FAIL until InMemoryTaskStorage is implemented
"""

import unittest
from datetime import datetime
from src.todo_app import Task, InMemoryTaskStorage


class TestInMemoryTaskStorage(unittest.TestCase):
    """Test suite for InMemoryTaskStorage class"""

    def setUp(self):
        """Set up a fresh storage instance for each test"""
        self.storage = InMemoryTaskStorage()

    def test_storage_initialization(self):
        """Test that storage initializes with empty state"""
        # Arrange & Act
        storage = InMemoryTaskStorage()

        # Assert
        self.assertEqual(len(storage.list_all()), 0)
        self.assertEqual(storage.get_next_id(), 1001)

    def test_add_task_and_retrieve(self):
        """Test adding a task and retrieving it by ID"""
        # Arrange
        task = Task(
            id=1001,
            description="Buy groceries",
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Act
        self.storage.add(task)
        retrieved = self.storage.get(1001)

        # Assert
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.id, 1001)
        self.assertEqual(retrieved.description, "Buy groceries")
        self.assertEqual(retrieved.status, "pending")

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks and listing them"""
        # Arrange
        task1 = Task(
            id=1001,
            description="Task 1",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        task2 = Task(
            id=1002,
            description="Task 2",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        task3 = Task(
            id=1003,
            description="Task 3",
            status="completed",
            created=datetime.now(),
            completed=datetime.now()
        )

        # Act
        self.storage.add(task1)
        self.storage.add(task2)
        self.storage.add(task3)
        all_tasks = self.storage.list_all()

        # Assert
        self.assertEqual(len(all_tasks), 3)
        self.assertEqual(all_tasks[0].description, "Task 1")
        self.assertEqual(all_tasks[1].description, "Task 2")
        self.assertEqual(all_tasks[2].description, "Task 3")

    def test_get_nonexistent_task(self):
        """Test retrieving a task that doesn't exist"""
        # Arrange
        # Empty storage

        # Act
        retrieved = self.storage.get(9999)

        # Assert
        self.assertIsNone(retrieved)

    def test_update_task(self):
        """Test updating an existing task"""
        # Arrange
        original = Task(
            id=1001,
            description="Original description",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        self.storage.add(original)

        # Act
        updated = Task(
            id=1001,
            description="Updated description",
            status="completed",
            created=original.created,
            completed=datetime.now()
        )
        self.storage.update(updated)
        retrieved = self.storage.get(1001)

        # Assert
        self.assertEqual(retrieved.description, "Updated description")
        self.assertEqual(retrieved.status, "completed")
        self.assertIsNotNone(retrieved.completed)

    def test_update_nonexistent_task(self):
        """Test that updating a nonexistent task raises an error or fails gracefully"""
        # Arrange
        task = Task(
            id=9999,
            description="Nonexistent task",
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Act & Assert
        # The update should either raise KeyError or handle gracefully
        # Implementation will determine exact behavior
        with self.assertRaises(KeyError):
            self.storage.update(task)

    def test_delete_task(self):
        """Test deleting an existing task"""
        # Arrange
        task = Task(
            id=1001,
            description="To be deleted",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        self.storage.add(task)

        # Act
        result = self.storage.delete(1001)
        retrieved = self.storage.get(1001)

        # Assert
        self.assertTrue(result)
        self.assertIsNone(retrieved)
        self.assertEqual(len(self.storage.list_all()), 0)

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist"""
        # Arrange
        # Empty storage

        # Act
        result = self.storage.delete(9999)

        # Assert
        self.assertFalse(result)

    def test_list_all_empty(self):
        """Test listing tasks when storage is empty"""
        # Arrange
        # Empty storage

        # Act
        tasks = self.storage.list_all()

        # Assert
        self.assertEqual(len(tasks), 0)
        self.assertIsInstance(tasks, list)

    def test_list_all_returns_copy(self):
        """Test that list_all returns a copy, not internal reference"""
        # Arrange
        task = Task(
            id=1001,
            description="Test task",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        self.storage.add(task)

        # Act
        tasks1 = self.storage.list_all()
        tasks2 = self.storage.list_all()

        # Assert
        # Modifying returned list shouldn't affect storage
        tasks1.append(Task(
            id=9999,
            description="External task",
            status="pending",
            created=datetime.now(),
            completed=None
        ))
        self.assertEqual(len(tasks2), 1)
        self.assertEqual(len(self.storage.list_all()), 1)

    def test_get_next_id_initial(self):
        """Test that initial next_id is 1001"""
        # Arrange
        storage = InMemoryTaskStorage()

        # Act
        next_id = storage.get_next_id()

        # Assert
        self.assertEqual(next_id, 1001)

    def test_get_next_id_after_add(self):
        """Test that next_id increments after adding tasks"""
        # Arrange
        task1 = Task(
            id=1001,
            description="Task 1",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        task2 = Task(
            id=1002,
            description="Task 2",
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Act
        self.storage.add(task1)
        next_id_after_1 = self.storage.get_next_id()

        self.storage.add(task2)
        next_id_after_2 = self.storage.get_next_id()

        # Assert
        self.assertEqual(next_id_after_1, 1002)
        self.assertEqual(next_id_after_2, 1003)

    def test_get_next_id_after_delete(self):
        """Test that next_id doesn't decrement after deletion"""
        # Arrange
        task = Task(
            id=1001,
            description="Task to delete",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        self.storage.add(task)
        next_id_before = self.storage.get_next_id()

        # Act
        self.storage.delete(1001)
        next_id_after = self.storage.get_next_id()

        # Assert
        # ID counter should NOT go backwards
        self.assertEqual(next_id_before, 1002)
        self.assertEqual(next_id_after, 1002)

    def test_storage_isolation(self):
        """Test that multiple storage instances are isolated"""
        # Arrange
        storage1 = InMemoryTaskStorage()
        storage2 = InMemoryTaskStorage()

        task = Task(
            id=1001,
            description="Task in storage1",
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Act
        storage1.add(task)

        # Assert
        self.assertEqual(len(storage1.list_all()), 1)
        self.assertEqual(len(storage2.list_all()), 0)

    def test_add_task_with_duplicate_id(self):
        """Test that adding a task with duplicate ID overwrites or raises error"""
        # Arrange
        task1 = Task(
            id=1001,
            description="First task",
            status="pending",
            created=datetime.now(),
            completed=None
        )
        task2 = Task(
            id=1001,
            description="Duplicate ID task",
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Act
        self.storage.add(task1)
        self.storage.add(task2)
        retrieved = self.storage.get(1001)

        # Assert
        # Implementation will determine if it overwrites or raises
        # For now, test that it overwrites (simple dictionary behavior)
        self.assertEqual(retrieved.description, "Duplicate ID task")
        self.assertEqual(len(self.storage.list_all()), 1)


if __name__ == "__main__":
    unittest.main()
