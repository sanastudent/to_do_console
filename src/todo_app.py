"""
Todo Console Application - Phase 1

A minimal console-based todo application with 5 basic CRUD operations.
Built with AI-native development following Spec-Driven Development methodology.

Architecture:
    Model Layer: Task (data structure)
    Storage Layer: InMemoryTaskStorage (data access)
    Service Layer: TaskService (business logic)
    Presentation Layer: TodoCLI (console interface)

Usage:
    python src/todo_app.py

Author: Evolution of Todo Project
Version: Phase 1 (v1.0.0-dev)
License: MIT
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


# ============================================================================
# MODEL LAYER: Task Entity
# ============================================================================

@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (auto-generated, starts at 1001)
        description: Text description of the task (1-500 characters)
        status: Current state ("pending" or "completed")
        created: Timestamp when task was created
        completed: Timestamp when task was marked complete (None if pending)

    Example:
        >>> from datetime import datetime
        >>> task = Task(
        ...     id=1001,
        ...     description="Buy groceries",
        ...     status="pending",
        ...     created=datetime.now(),
        ...     completed=None
        ... )
        >>> task.id
        1001
        >>> task.status
        'pending'
    """

    id: int
    description: str
    status: str  # "pending" or "completed"
    created: datetime
    completed: Optional[datetime] = None


# ============================================================================
# VALIDATION HELPERS
# ============================================================================

def validate_description(description: str) -> tuple[bool, Optional[str]]:
    """
    Validates a task description according to business rules.

    Rules:
        - Cannot be empty after stripping whitespace
        - Must be between 1 and 500 characters (after stripping)

    Args:
        description: The description string to validate

    Returns:
        Tuple of (is_valid: bool, error_message: Optional[str])
        - (True, None) if valid
        - (False, error_message) if invalid

    Examples:
        >>> validate_description("Buy groceries")
        (True, None)
        >>> validate_description("")
        (False, 'Description cannot be empty')
        >>> validate_description("A" * 501)
        (False, 'Description must be between 1 and 500 characters')
    """
    if not isinstance(description, str):
        return False, "Description must be a string"

    stripped = description.strip()

    if not stripped:
        return False, "Description cannot be empty"

    if len(stripped) > 500:
        return False, "Description must be between 1 and 500 characters"

    return True, None


def validate_status(status: str) -> tuple[bool, Optional[str]]:
    """
    Validates a task status according to business rules.

    Rules:
        - Must be exactly "pending" or "completed" (case-sensitive)

    Args:
        status: The status string to validate

    Returns:
        Tuple of (is_valid: bool, error_message: Optional[str])
        - (True, None) if valid
        - (False, error_message) if invalid

    Examples:
        >>> validate_status("pending")
        (True, None)
        >>> validate_status("completed")
        (True, None)
        >>> validate_status("invalid")
        (False, 'Status must be either "pending" or "completed"')
        >>> validate_status("PENDING")
        (False, 'Status must be either "pending" or "completed"')
    """
    if not isinstance(status, str):
        return False, "Status must be a string"

    if status not in ("pending", "completed"):
        return False, 'Status must be either "pending" or "completed"'

    return True, None


# ============================================================================
# STORAGE LAYER: In-Memory Task Storage (Phase 1)
# ============================================================================

class InMemoryTaskStorage:
    """
    In-memory storage implementation for Task entities.

    Uses a dictionary to store tasks with O(1) lookup by ID.
    Designed to be easily swappable with file-based or database storage in Phase 2.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for generating unique task IDs (starts at 1001)

    Example:
        >>> storage = InMemoryTaskStorage()
        >>> task = Task(
        ...     id=storage.get_next_id(),
        ...     description="Buy groceries",
        ...     status="pending",
        ...     created=datetime.now()
        ... )
        >>> storage.add(task)
        >>> retrieved = storage.get(task.id)
        >>> retrieved.description
        'Buy groceries'
    """

    def __init__(self):
        """Initialize empty storage with ID counter starting at 1001"""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1001

    def add(self, task: Task) -> None:
        """
        Add a new task to storage.

        Args:
            task: The Task object to add

        Returns:
            None

        Note:
            If a task with the same ID already exists, it will be overwritten.
            This allows for simple dictionary-based storage behavior.
        """
        self._tasks[task.id] = task
        # Update next_id if this task's ID is >= current next_id
        if task.id >= self._next_id:
            self._next_id = task.id + 1

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update(self, task: Task) -> None:
        """
        Update an existing task.

        Args:
            task: The updated Task object (must have existing ID)

        Raises:
            KeyError: If task.id does not exist in storage
        """
        if task.id not in self._tasks:
            raise KeyError(f"Task with ID {task.id} not found")
        self._tasks[task.id] = task

    def delete(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task was deleted, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def list_all(self) -> list[Task]:
        """
        Retrieve all tasks in storage.

        Returns:
            List of all Task objects (copy, not reference to internal storage)
            Returns empty list if no tasks exist
        """
        return list(self._tasks.values())

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            Next unique task ID (starts at 1001, increments sequentially)

        Note:
            ID counter never decrements, even after deletions.
            This ensures IDs remain unique throughout the session.
        """
        return self._next_id


# ============================================================================
# SERVICE LAYER: Business Logic
# ============================================================================

class TaskService:
    """
    Business logic layer for task management.

    Handles validation, enforces business rules, and coordinates storage operations.
    This layer is reusable across CLI, API, and GUI interfaces.

    Attributes:
        storage: Storage implementation (InMemoryTaskStorage or future alternatives)

    Example:
        >>> storage = InMemoryTaskStorage()
        >>> service = TaskService(storage)
        >>> task = service.create_task("Buy groceries")
        >>> task.id
        1001
        >>> task.status
        'pending'
    """

    def __init__(self, storage: InMemoryTaskStorage):
        """
        Initialize service with storage implementation.

        Args:
            storage: Storage instance for persisting tasks
        """
        self.storage = storage

    def create_task(self, description: str) -> Task:
        """
        Create a new task with validated description.

        Args:
            description: Task description (will be stripped, must be 1-500 chars)

        Returns:
            Newly created Task object

        Raises:
            ValueError: If description is empty (after strip) or exceeds 500 characters

        Example:
            >>> task = service.create_task("Buy groceries")
            >>> task.description
            'Buy groceries'
            >>> task.status
            'pending'
        """
        # Validate description using validation helper
        is_valid, error_message = validate_description(description)
        if not is_valid:
            raise ValueError(error_message)

        # Strip whitespace from description
        description = description.strip()

        # Generate unique ID
        task_id = self.storage.get_next_id()

        # Create task with pending status
        task = Task(
            id=task_id,
            description=description,
            status="pending",
            created=datetime.now(),
            completed=None
        )

        # Add to storage
        self.storage.add(task)

        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: The unique task identifier

        Returns:
            Task object if found, None otherwise

        Example:
            >>> task = service.get_task(1001)
            >>> if task:
            ...     print(task.description)
        """
        return self.storage.get(task_id)

    def update_task(self, task_id: int, description: str) -> Task:
        """
        Update a task's description.

        Args:
            task_id: The unique task identifier
            description: New task description (will be stripped, must be 1-500 chars)

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found
            ValueError: If description is empty (after strip) or exceeds 500 characters

        Example:
            >>> task = service.update_task(1001, "Buy organic groceries")
            >>> task.description
            'Buy organic groceries'
        """
        # Validate description
        is_valid, error_message = validate_description(description)
        if not is_valid:
            raise ValueError(error_message)

        # Strip whitespace
        description = description.strip()

        # Retrieve existing task
        task = self.storage.get(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")

        # Update description (preserve other fields)
        updated_task = Task(
            id=task.id,
            description=description,
            status=task.status,
            created=task.created,
            completed=task.completed
        )

        # Save updated task
        self.storage.update(updated_task)

        return updated_task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task permanently.

        Args:
            task_id: The unique task identifier

        Returns:
            True if deleted, False if not found

        Example:
            >>> if service.delete_task(1001):
            ...     print("Task deleted successfully")
            ... else:
            ...     print("Task not found")
        """
        return self.storage.delete(task_id)

    def mark_complete(self, task_id: int) -> Task:
        """
        Mark a task as completed.

        Args:
            task_id: The unique task identifier

        Returns:
            Updated Task object with completed status

        Raises:
            ValueError: If task not found
            ValueError: If task is already completed

        Example:
            >>> task = service.mark_complete(1001)
            >>> task.status
            'completed'
            >>> task.completed
            datetime.datetime(2025, 12, 27, ...)
        """
        # Retrieve existing task
        task = self.storage.get(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")

        # Validate task is not already completed
        if task.status == "completed":
            raise ValueError(f"Task {task_id} is already completed")

        # Update task to completed status
        completed_task = Task(
            id=task.id,
            description=task.description,
            status="completed",
            created=task.created,
            completed=datetime.now()
        )

        # Save updated task
        self.storage.update(completed_task)

        return completed_task

    def list_tasks(self) -> list[Task]:
        """
        Retrieve all tasks, sorted by creation date (oldest first).

        Returns:
            List of all Task objects, sorted by created timestamp

        Example:
            >>> tasks = service.list_tasks()
            >>> for task in tasks:
            ...     print(f"{task.id}: {task.description} [{task.status}]")
        """
        tasks = self.storage.list_all()
        # Sort by created timestamp (oldest first)
        return sorted(tasks, key=lambda t: t.created)


# ============================================================================
# PRESENTATION LAYER: Console CLI
# ============================================================================

class TodoCLI:
    """
    Console-based user interface for the todo application.

    Provides an interactive menu-driven interface for managing tasks.
    Handles user input, displays output, and delegates to TaskService.

    Attributes:
        service: TaskService instance for business logic operations

    Example:
        >>> storage = InMemoryTaskStorage()
        >>> service = TaskService(storage)
        >>> cli = TodoCLI(service)
        >>> cli.run()  # Starts interactive session
    """

    def __init__(self, service: TaskService):
        """
        Initialize CLI with service dependency.

        Args:
            service: TaskService instance for task operations
        """
        self.service = service

    def display_menu(self) -> None:
        """
        Display the main menu options.

        Shows all available commands numbered 1-6.
        """
        print("\n" + "=" * 40)
        print("TODO Console App")
        print("=" * 40)
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task Complete")
        print("6. Exit")
        print("=" * 40)

    def handle_add(self) -> None:
        """
        Handle adding a new task.

        Prompts user for task description, creates task via service,
        and displays success message or error.
        """
        try:
            description = input("\nEnter task description: ")
            task = self.service.create_task(description)

            print(f"\n✓ Task created successfully!")
            print(f"ID: {task.id}")
            print(f"Description: {task.description}")
            print(f"Status: {task.status}")
        except ValueError as e:
            print(f"\nError: {e}")

    def handle_view(self) -> None:
        """
        Handle viewing all tasks.

        Retrieves all tasks from service and displays them in a formatted table.
        Shows "No tasks found" if list is empty.
        """
        tasks = self.service.list_tasks()

        if not tasks:
            print("\nNo tasks found.")
            return

        print("\n" + "=" * 80)
        print("All Tasks")
        print("=" * 80)
        print(f"{'ID':<6} | {'Description':<40} | {'Status':<10} | {'Created'}")
        print("-" * 80)

        for task in tasks:
            created_str = task.created.strftime("%Y-%m-%d %H:%M:%S")
            print(f"{task.id:<6} | {task.description[:40]:<40} | {task.status:<10} | {created_str}")

        print("=" * 80)

    def handle_update(self) -> None:
        """
        Handle updating a task's description.

        Prompts user for task ID and new description, updates via service,
        and displays success message or error.
        """
        try:
            # Get and validate task ID input
            task_id_str = input("\nEnter task ID to update: ").strip()

            # Validate input is a valid integer
            try:
                task_id = int(task_id_str)
            except ValueError:
                print(f"\nError: Please enter a valid number")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
                return

            # Get new description
            new_description = input("Enter new description: ")

            # Update task
            updated_task = self.service.update_task(task_id, new_description)

            print(f"\n✓ Task updated successfully!")
            print(f"ID: {updated_task.id}")
            print(f"Description: {updated_task.description}")
        except ValueError as e:
            # Better error message for task not found
            error_msg = str(e)
            if "not found" in error_msg.lower():
                print(f"\nError: Task with ID {task_id} not found")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
            else:
                print(f"\nError: {e}")
        except Exception as e:
            print(f"\nError: {e}")

    def handle_delete(self) -> None:
        """
        Handle deleting a task.

        Prompts user for task ID, deletes via service,
        and displays success or not found message.
        """
        try:
            # Get and validate task ID input
            task_id_str = input("\nEnter task ID to delete: ").strip()

            # Validate input is a valid integer
            try:
                task_id = int(task_id_str)
            except ValueError:
                print(f"\nError: Please enter a valid number")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
                return

            # Attempt to delete task
            deleted = self.service.delete_task(task_id)

            if deleted:
                print(f"\n✓ Task {task_id} deleted successfully!")
            else:
                print(f"\nTask with ID {task_id} not found")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
        except Exception as e:
            print(f"\nError: {e}")

    def handle_complete(self) -> None:
        """
        Handle marking a task as complete.

        Prompts user for task ID, marks complete via service,
        and displays success message with completion timestamp or error.
        """
        try:
            # Get and validate task ID input
            task_id_str = input("\nEnter task ID to mark complete: ").strip()

            # Validate input is a valid integer
            try:
                task_id = int(task_id_str)
            except ValueError:
                print(f"\nError: Please enter a valid number")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
                return

            # Mark task as complete
            completed_task = self.service.mark_complete(task_id)

            print(f"\n✓ Task {task_id} marked as completed!")
            print(f"Description: {completed_task.description}")
            if completed_task.completed:
                completed_str = completed_task.completed.strftime("%Y-%m-%d %H:%M:%S")
                print(f"Completed: {completed_str}")
        except ValueError as e:
            # Better error message for task not found or already completed
            error_msg = str(e)
            if "not found" in error_msg.lower():
                print(f"\nError: Task with ID {task_id} not found")
                # Show available task IDs
                tasks = self.service.list_tasks()
                if tasks:
                    task_ids = ", ".join(str(task.id) for task in tasks)
                    print(f"Available IDs: {task_ids}")
            else:
                print(f"\nError: {e}")
        except Exception as e:
            print(f"\nError: {e}")

    def run(self) -> None:
        """
        Main application loop.

        Displays welcome message, shows menu, processes user input,
        and dispatches to appropriate handler methods.
        Continues until user selects Exit option.
        """
        print("\nWelcome to Todo Console App!")

        while True:
            self.display_menu()

            try:
                choice = input("\nEnter choice (1-6): ").strip()

                if choice == "1":
                    self.handle_add()
                elif choice == "2":
                    self.handle_view()
                elif choice == "3":
                    self.handle_update()
                elif choice == "4":
                    self.handle_delete()
                elif choice == "5":
                    self.handle_complete()
                elif choice == "6":
                    print("\nGoodbye!")
                    break
                else:
                    print("\nInvalid choice. Please enter a number between 1 and 6.")
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nUnexpected error: {e}")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    """
    Main entry point for the todo console application.

    Initializes storage, service, and CLI layers, then starts the interactive session.
    """
    # Initialize layers
    storage = InMemoryTaskStorage()
    service = TaskService(storage)
    cli = TodoCLI(service)

    # Start interactive CLI
    cli.run()


if __name__ == "__main__":
    main()
