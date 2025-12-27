# API Contracts: Task Service Interfaces

**Date**: 2025-12-27
**Feature**: Todo Console Application
**Purpose**: Define internal interfaces for storage, service, and presentation layers

---

## Overview

This document defines the contracts (interfaces/signatures) for the three main components:
1. **TaskStorage**: Data access layer (in-memory for Phase 1)
2. **TaskService**: Business logic layer
3. **TodoCLI**: Presentation layer (console interface)

---

## Interface 1: TaskStorage

### Purpose
Abstract storage layer for Task entities. Enables swapping implementations (in-memory → file → database) without changing service/presentation layers.

### Methods

#### `add(task: Task) -> None`
Add a new task to storage.

**Parameters**:
- `task` (Task): The task to add (must have unique ID)

**Returns**: None

**Raises**:
- `ValueError`: If task.id already exists in storage

**Example**:
```python
task = Task(id=1001, description="Buy groceries", status="pending", created=datetime.now())
storage.add(task)
```

---

#### `get(task_id: int) -> Optional[Task]`
Retrieve a task by ID.

**Parameters**:
- `task_id` (int): The unique task identifier

**Returns**: Task object if found, None otherwise

**Raises**: None

**Example**:
```python
task = storage.get(1001)
if task:
    print(task.description)
else:
    print("Task not found")
```

---

#### `update(task: Task) -> None`
Update an existing task (replace with new version).

**Parameters**:
- `task` (Task): The updated task (must have existing ID)

**Returns**: None

**Raises**:
- `ValueError`: If task.id does not exist in storage

**Example**:
```python
task = storage.get(1001)
task.description = "Buy organic groceries"
storage.update(task)
```

---

#### `delete(task_id: int) -> bool`
Delete a task by ID.

**Parameters**:
- `task_id` (int): The unique task identifier

**Returns**: True if task was deleted, False if task not found

**Raises**: None

**Example**:
```python
deleted = storage.delete(1001)
if deleted:
    print("Task deleted successfully")
else:
    print("Task not found")
```

---

#### `list_all() -> List[Task]`
Retrieve all tasks in storage.

**Parameters**: None

**Returns**: List of all Task objects (empty list if no tasks)

**Raises**: None

**Example**:
```python
tasks = storage.list_all()
for task in tasks:
    print(f"{task.id}: {task.description}")
```

---

#### `get_next_id() -> int`
Get the next available task ID.

**Parameters**: None

**Returns**: Next unique task ID (starts at 1001, increments)

**Raises**: None

**Example**:
```python
next_id = storage.get_next_id()  # Returns 1001 if no tasks
task = Task(id=next_id, ...)
storage.add(task)
```

---

### Implementation Notes
- **Phase 1**: In-memory dictionary (`Dict[int, Task]`)
- **Phase 2**: File-based (JSON, pickle, CSV)
- **Phase 2**: Database (SQLite, PostgreSQL)
- **Phase 4**: Cloud storage (S3, Firebase)

---

## Interface 2: TaskService

### Purpose
Business logic layer. Validates inputs, enforces rules, coordinates storage operations. Reusable across CLI, API, GUI.

### Methods

#### `create_task(description: str) -> Task`
Create a new task with validated description.

**Parameters**:
- `description` (str): Task description (1-500 characters)

**Returns**: Newly created Task object

**Raises**:
- `ValueError`: If description is empty (after strip) or exceeds 500 characters

**Behavior**:
- Strips leading/trailing whitespace from description
- Generates unique ID via `storage.get_next_id()`
- Sets status to "pending"
- Sets created to current timestamp
- Sets completed to None
- Adds task to storage

**Example**:
```python
task = service.create_task("Buy groceries")
print(f"Created task {task.id}")
```

---

#### `get_task(task_id: int) -> Optional[Task]`
Retrieve a task by ID.

**Parameters**:
- `task_id` (int): The unique task identifier

**Returns**: Task object if found, None otherwise

**Raises**: None

**Example**:
```python
task = service.get_task(1001)
if task:
    print(task.description)
```

---

#### `update_task(task_id: int, description: str) -> Task`
Update a task's description.

**Parameters**:
- `task_id` (int): The unique task identifier
- `description` (str): New task description (1-500 characters)

**Returns**: Updated Task object

**Raises**:
- `ValueError`: If task not found
- `ValueError`: If description is empty (after strip) or exceeds 500 characters

**Behavior**:
- Validates description (same rules as create_task)
- Retrieves task from storage
- Updates description field
- Preserves all other fields (status, timestamps)
- Saves updated task to storage

**Example**:
```python
task = service.update_task(1001, "Buy organic groceries")
print(f"Updated: {task.description}")
```

---

#### `delete_task(task_id: int) -> bool`
Delete a task permanently.

**Parameters**:
- `task_id` (int): The unique task identifier

**Returns**: True if deleted, False if not found

**Raises**: None

**Example**:
```python
if service.delete_task(1001):
    print("Task deleted successfully")
else:
    print("Task not found")
```

---

#### `mark_complete(task_id: int) -> Task`
Mark a task as completed.

**Parameters**:
- `task_id` (int): The unique task identifier

**Returns**: Updated Task object

**Raises**:
- `ValueError`: If task not found
- `ValueError`: If task is already completed

**Behavior**:
- Retrieves task from storage
- Validates task exists
- Validates status is "pending" (cannot re-complete)
- Sets status to "completed"
- Sets completed to current timestamp
- Saves updated task to storage

**Example**:
```python
task = service.mark_complete(1001)
print(f"Completed at {task.completed}")
```

---

#### `list_tasks() -> List[Task]`
Retrieve all tasks, sorted by creation date (oldest first).

**Parameters**: None

**Returns**: List of all Task objects, sorted by created timestamp

**Raises**: None

**Example**:
```python
tasks = service.list_tasks()
for task in tasks:
    print(f"{task.id}: {task.description} [{task.status}]")
```

---

### Validation Rules
- **Description**: 1-500 characters after `strip()`, non-empty
- **Task Existence**: Must exist for update/delete/complete operations
- **Completion**: Can only complete "pending" tasks (no re-completion)

---

## Interface 3: TodoCLI

### Purpose
Console presentation layer. Displays menu, handles user input, calls TaskService methods, displays results.

### Methods

#### `run() -> None`
Main application loop.

**Parameters**: None

**Returns**: None

**Raises**: None

**Behavior**:
- Display welcome message
- Loop until user selects "Exit":
  - Display menu
  - Get user choice (1-6)
  - Dispatch to handler method
  - Display result or error
  - Pause for user to read output
- Display exit message

**Example**:
```python
cli = TodoCLI(service)
cli.run()  # Starts interactive session
```

---

#### `display_menu() -> None`
Display menu options to console.

**Parameters**: None

**Returns**: None

**Output**:
```
=== TODO Console App ===
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark task complete
6. Exit

Enter choice (1-6): _
```

---

#### `handle_add() -> None`
Handle "Add task" command.

**Parameters**: None

**Returns**: None

**Behavior**:
- Prompt user for task description
- Call `service.create_task(description)`
- Display success message with task ID
- Handle errors (display user-friendly error message)

**Example Output**:
```
Enter task description: Buy groceries

✓ Task created successfully!
ID: 1001
Description: Buy groceries
Status: pending
```

---

#### `handle_view() -> None`
Handle "View tasks" command.

**Parameters**: None

**Returns**: None

**Behavior**:
- Call `service.list_tasks()`
- If no tasks: display "No tasks found"
- If tasks exist: display formatted table

**Example Output**:
```
=== All Tasks ===
ID    | Description              | Status    | Created
------+-------------------------+-----------+---------------------
1001  | Buy groceries           | pending   | 2025-12-27 14:30:00
1002  | Write report            | completed | 2025-12-27 10:15:00
```

---

#### `handle_update() -> None`
Handle "Update task" command.

**Parameters**: None

**Returns**: None

**Behavior**:
- Prompt user for task ID
- Prompt user for new description
- Call `service.update_task(task_id, description)`
- Display success message
- Handle errors (task not found, invalid description)

**Example Output**:
```
Enter task ID to update: 1001
Enter new description: Buy organic groceries

✓ Task updated successfully!
ID: 1001
Description: Buy organic groceries
```

---

#### `handle_delete() -> None`
Handle "Delete task" command.

**Parameters**: None

**Returns**: None

**Behavior**:
- Prompt user for task ID
- Call `service.delete_task(task_id)`
- Display success or not found message

**Example Output**:
```
Enter task ID to delete: 1001

✓ Task deleted successfully!
ID: 1001
```

---

#### `handle_complete() -> None`
Handle "Mark task complete" command.

**Parameters**: None

**Returns**: None

**Behavior**:
- Prompt user for task ID
- Call `service.mark_complete(task_id)`
- Display success message with completion timestamp
- Handle errors (task not found, already completed)

**Example Output**:
```
Enter task ID to mark complete: 1001

✓ Task marked complete!
ID: 1001
Description: Buy groceries
Completed: 2025-12-27 16:45:30
```

---

## Error Handling

### Service Layer Errors
| Error | Condition | User Message |
|-------|-----------|--------------|
| `ValueError("Description cannot be empty")` | Empty description | "Error: Task description cannot be empty" |
| `ValueError("Description cannot exceed 500 characters")` | Too long | "Error: Task description is too long (max 500 characters)" |
| `ValueError("Task not found")` | Invalid task ID | "Error: Task with ID {id} not found" |
| `ValueError("Task is already completed")` | Re-completion | "Error: Task {id} is already completed" |

### Input Validation
| Input | Validation | Error Handling |
|-------|------------|----------------|
| Menu choice | Must be 1-6 | "Invalid choice. Please enter 1-6." |
| Task ID | Must be integer | "Invalid input. Please enter a valid task ID." |
| Description | Must be string | (Any string accepted, validated by service) |

---

## Data Flow Examples

### Example 1: Create Task Flow
```
User → CLI.handle_add()
       → service.create_task("Buy groceries")
         → storage.get_next_id() → 1001
         → Task(id=1001, description="Buy groceries", ...)
         → storage.add(task)
       → Display success message
```

### Example 2: Mark Complete Flow
```
User → CLI.handle_complete()
       → service.mark_complete(1001)
         → storage.get(1001) → Task(...)
         → Validate status == "pending" ✓
         → task.status = "completed"
         → task.completed = datetime.now()
         → storage.update(task)
       → Display success message
```

### Example 3: View Tasks Flow
```
User → CLI.handle_view()
       → service.list_tasks()
         → storage.list_all() → [Task(...), Task(...)]
         → Sort by created timestamp
       → Format as table
       → Display table
```

---

## Phase 2-5 Evolution

### New Service Methods (Phase 2)
```python
def filter_tasks(status: Optional[str] = None, priority: Optional[str] = None) -> List[Task]
def search_tasks(query: str) -> List[Task]
def get_tasks_by_due_date(start: datetime, end: datetime) -> List[Task]
```

### New CLI Handlers (Phase 3)
```python
def handle_search() -> None
def handle_filter() -> None
def handle_sort() -> None
```

### API Endpoints (Phase 5)
```python
# REST API reuses TaskService methods
POST   /api/tasks              → service.create_task()
GET    /api/tasks              → service.list_tasks()
GET    /api/tasks/{id}         → service.get_task(id)
PUT    /api/tasks/{id}         → service.update_task(id, ...)
DELETE /api/tasks/{id}         → service.delete_task(id)
POST   /api/tasks/{id}/complete → service.mark_complete(id)
```

---

## Summary

| Layer | Interface | Methods | Purpose |
|-------|-----------|---------|---------|
| **Storage** | TaskStorage | 6 methods | Data persistence (swappable) |
| **Service** | TaskService | 6 methods | Business logic (reusable) |
| **Presentation** | TodoCLI | 8 methods | Console interface (replaceable) |

**Total Interfaces**: 3
**Total Methods**: 20 (Phase 1) → 40+ (Phase 5)
**Extensibility**: All layers independently swappable
