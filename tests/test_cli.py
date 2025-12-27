"""
Unit tests for TodoCLI (presentation/console layer)

Tests the CLI layer implementation with focus on:
- handle_add() -> None
- handle_view() -> None
- handle_update() -> None
- handle_delete() -> None
- handle_complete() -> None
- display_menu() -> None
- run() -> None

TDD Approach: RED phase - these tests will FAIL until TodoCLI is implemented
"""

import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.todo_app import Task, InMemoryTaskStorage, TaskService, TodoCLI


class TestTodoCLI(unittest.TestCase):
    """Test suite for TodoCLI class"""

    def setUp(self):
        """Set up fresh storage, service, and CLI for each test"""
        self.storage = InMemoryTaskStorage()
        self.service = TaskService(self.storage)
        self.cli = TodoCLI(self.service)

    def test_cli_initialization(self):
        """Test that CLI initializes with service"""
        # Arrange & Act
        cli = TodoCLI(self.service)

        # Assert
        self.assertIsNotNone(cli)

    # ========================================================================
    # Tests for handle_add (Task T027)
    # ========================================================================

    @patch('builtins.input', return_value='Buy groceries')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_add_success(self, mock_stdout, mock_input):
        """Test adding a task successfully via CLI"""
        # Arrange
        # Mock input is already set up

        # Act
        self.cli.handle_add()

        # Assert
        # Verify task was created
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].description, "Buy groceries")

        # Verify success message was displayed
        output = mock_stdout.getvalue()
        self.assertIn("created", output.lower())
        self.assertIn("1001", output)  # Should show task ID

    @patch('builtins.input', return_value='')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_add_empty_description(self, mock_stdout, mock_input):
        """Test that adding task with empty description shows error"""
        # Arrange
        # Mock input is already set up

        # Act
        self.cli.handle_add()

        # Assert
        # No task should be created
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 0)

        # Verify error message was displayed
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())

    @patch('builtins.input', return_value='A' * 501)
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_add_too_long_description(self, mock_stdout, mock_input):
        """Test that adding task with too long description shows error"""
        # Arrange
        # Mock input is already set up (501 characters)

        # Act
        self.cli.handle_add()

        # Assert
        # No task should be created
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 0)

        # Verify error message was displayed
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())
        self.assertIn("500", output)

    # ========================================================================
    # Tests for handle_view (Tasks T028-T029)
    # ========================================================================

    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_view_with_tasks(self, mock_stdout):
        """Test viewing tasks when tasks exist"""
        # Arrange
        task1 = self.service.create_task("Buy groceries")
        task2 = self.service.create_task("Write report")

        # Act
        self.cli.handle_view()

        # Assert
        output = mock_stdout.getvalue()
        # Should display both tasks
        self.assertIn("Buy groceries", output)
        self.assertIn("Write report", output)
        # Should display task IDs
        self.assertIn("1001", output)
        self.assertIn("1002", output)
        # Should display status
        self.assertIn("pending", output.lower())

    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_view_empty(self, mock_stdout):
        """Test viewing tasks when no tasks exist"""
        # Arrange
        # No tasks created

        # Act
        self.cli.handle_view()

        # Assert
        output = mock_stdout.getvalue()
        # Should display "no tasks" message
        self.assertIn("no task", output.lower())

    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_view_shows_completion_status(self, mock_stdout):
        """Test that view shows completion status correctly"""
        # Arrange
        task1 = self.service.create_task("Pending task")
        task2 = self.service.create_task("Task to complete")
        self.service.mark_complete(task2.id)

        # Act
        self.cli.handle_view()

        # Assert
        output = mock_stdout.getvalue()
        self.assertIn("pending", output.lower())
        self.assertIn("completed", output.lower())

    # ========================================================================
    # Tests for handle_update (User Story 3 - T057-T059)
    # ========================================================================

    @patch('builtins.input', side_effect=['1001', 'Buy organic groceries'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_update_success(self, mock_stdout, mock_input):
        """Test updating a task successfully via CLI"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act
        self.cli.handle_update()

        # Assert
        # Verify task was updated
        updated = self.service.get_task(1001)
        self.assertEqual(updated.description, "Buy organic groceries")

        # Verify success message
        output = mock_stdout.getvalue()
        self.assertIn("updated", output.lower())

    @patch('builtins.input', side_effect=['9999', 'New description'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_update_not_found(self, mock_stdout, mock_input):
        """Test updating non-existent task shows error"""
        # Arrange
        # No tasks created

        # Act
        self.cli.handle_update()

        # Assert
        # Verify error message
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())
        self.assertIn("not found", output.lower())

    @patch('builtins.input', side_effect=['1001', ''])
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_update_empty_description(self, mock_stdout, mock_input):
        """Test updating with empty description shows error"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act
        self.cli.handle_update()

        # Assert
        # Task should not be updated
        unchanged = self.service.get_task(1001)
        self.assertEqual(unchanged.description, "Buy groceries")

        # Verify error message
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())

    # ========================================================================
    # Tests for handle_delete (User Story 4 - T065-T066)
    # ========================================================================

    @patch('builtins.input', return_value='1001')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_delete_success(self, mock_stdout, mock_input):
        """Test deleting a task successfully via CLI"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act
        self.cli.handle_delete()

        # Assert
        # Verify task was deleted
        self.assertIsNone(self.service.get_task(1001))
        self.assertEqual(len(self.service.list_tasks()), 0)

        # Verify success message
        output = mock_stdout.getvalue()
        self.assertIn("deleted", output.lower())

    @patch('builtins.input', return_value='9999')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_delete_not_found(self, mock_stdout, mock_input):
        """Test deleting non-existent task shows error"""
        # Arrange
        # No tasks created

        # Act
        self.cli.handle_delete()

        # Assert
        # Verify error or not found message
        output = mock_stdout.getvalue()
        self.assertIn("not found", output.lower())

    # ========================================================================
    # Tests for handle_complete (User Story 2 - T044-T046)
    # ========================================================================

    @patch('builtins.input', return_value='1001')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_complete_success(self, mock_stdout, mock_input):
        """Test marking a task complete successfully via CLI"""
        # Arrange
        task = self.service.create_task("Buy groceries")

        # Act
        self.cli.handle_complete()

        # Assert
        # Verify task was marked complete
        completed = self.service.get_task(1001)
        self.assertEqual(completed.status, "completed")
        self.assertIsNotNone(completed.completed)

        # Verify success message
        output = mock_stdout.getvalue()
        self.assertIn("complete", output.lower())

    @patch('builtins.input', return_value='9999')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_complete_not_found(self, mock_stdout, mock_input):
        """Test completing non-existent task shows error"""
        # Arrange
        # No tasks created

        # Act
        self.cli.handle_complete()

        # Assert
        # Verify error message
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())
        self.assertIn("not found", output.lower())

    @patch('builtins.input', return_value='1001')
    @patch('sys.stdout', new_callable=StringIO)
    def test_handle_complete_already_completed(self, mock_stdout, mock_input):
        """Test completing already completed task shows error"""
        # Arrange
        task = self.service.create_task("Buy groceries")
        self.service.mark_complete(task.id)

        # Act
        self.cli.handle_complete()

        # Assert
        # Verify error message
        output = mock_stdout.getvalue()
        self.assertIn("error", output.lower())
        self.assertIn("already", output.lower())

    # ========================================================================
    # Tests for display_menu
    # ========================================================================

    @patch('sys.stdout', new_callable=StringIO)
    def test_display_menu(self, mock_stdout):
        """Test that menu displays all options"""
        # Act
        self.cli.display_menu()

        # Assert
        output = mock_stdout.getvalue()
        # Should display all menu options
        self.assertIn("Add", output)
        self.assertIn("View", output)
        self.assertIn("Update", output)
        self.assertIn("Delete", output)
        self.assertIn("Complete", output)
        self.assertIn("Exit", output)
        # Should display option numbers
        self.assertIn("1", output)
        self.assertIn("2", output)
        self.assertIn("3", output)
        self.assertIn("4", output)
        self.assertIn("5", output)
        self.assertIn("6", output)

    # ========================================================================
    # Tests for run (main loop)
    # ========================================================================

    @patch('builtins.input', side_effect=['6'])  # Choose exit immediately
    @patch('sys.stdout', new_callable=StringIO)
    def test_run_exit_immediately(self, mock_stdout, mock_input):
        """Test that run exits when user chooses exit"""
        # Act
        self.cli.run()

        # Assert
        output = mock_stdout.getvalue()
        # Should display welcome or exit message
        self.assertTrue(len(output) > 0)

    @patch('builtins.input', side_effect=['1', 'Test task', '6'])  # Add task, then exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_run_add_task_then_exit(self, mock_stdout, mock_input):
        """Test run loop: add a task then exit"""
        # Act
        self.cli.run()

        # Assert
        # Task should be created
        tasks = self.service.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].description, "Test task")

    @patch('builtins.input', side_effect=['invalid', '6'])  # Invalid choice, then exit
    @patch('sys.stdout', new_callable=StringIO)
    def test_run_invalid_choice(self, mock_stdout, mock_input):
        """Test run handles invalid menu choice"""
        # Act
        self.cli.run()

        # Assert
        output = mock_stdout.getvalue()
        # Should display invalid choice message
        self.assertIn("invalid", output.lower())


if __name__ == "__main__":
    unittest.main()
