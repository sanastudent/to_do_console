# Data Model: Todo Console App (Phase 1)

**Date**: 2025-12-27
**Feature**: Todo Console Application
**Purpose**: Define the Task entity and its validation rules

---

## Entity: Task

### Description
Represents a single todo item in the system. Each task has a unique identifier, description, status, creation timestamp, and optional completion timestamp.

### Python Definition

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier (auto-generated, starting at 1001)
        description: Text description of the task (1-500 characters)
        status: Current state ("pending" or "completed")
        created: Timestamp when task was created (auto-set)
        completed: Timestamp when task was marked complete (None if pending)
    """
    id: int
    description: str
    status: str
    created: datetime
    completed: Optional[datetime] = None
```

---

## Attributes

### id: int
- **Type**: Integer
- **Required**: Yes (auto-generated)
- **Uniqueness**: Must be unique across all tasks
- **Range**: Starts at 1001, increments sequentially
- **Validation**: Must be positive integer
- **Phase 2+ Evolution**: Can become composite key (user_id + task_id) or UUID

### description: str
- **Type**: String
- **Required**: Yes
- **Length**: 1-500 characters (after stripping whitespace)
- **Validation**:
  - Must not be empty after `strip()`
  - Must not exceed 500 characters
  - Whitespace-only strings rejected
- **Special Characters**: Allowed (quotes, newlines, unicode)
- **Phase 2+ Evolution**: Can add rich text formatting, markdown support

### status: str
- **Type**: String (enum-like)
- **Required**: Yes
- **Allowed Values**: `"pending"` or `"completed"`
- **Default**: `"pending"` (for new tasks)
- **Validation**: Must be exactly "pending" or "completed" (case-sensitive)
- **Phase 2+ Evolution**: Can become Enum, add states ("in_progress", "blocked", "archived")

### created: datetime
- **Type**: datetime
- **Required**: Yes (auto-set)
- **Format**: ISO 8601 (2025-12-27T14:30:00)
- **Timezone**: System local time (no timezone for Phase 1)
- **Validation**: Must be valid datetime, auto-set on task creation
- **Immutable**: Never changes after creation
- **Phase 2+ Evolution**: Add timezone support (UTC storage)

### completed: Optional[datetime]
- **Type**: datetime or None
- **Required**: No
- **Default**: `None` (for pending tasks)
- **Behavior**:
  - `None` when `status == "pending"`
  - Set to current timestamp when `status == "completed"`
- **Validation**: Must be None or valid datetime
- **Phase 2+ Evolution**: Track status change history (array of timestamps)

---

## Validation Rules

### Rule 1: Description Length
```python
def validate_description(description: str) -> None:
    stripped = description.strip()
    if not stripped:
        raise ValueError("Description cannot be empty")
    if len(stripped) > 500:
        raise ValueError("Description cannot exceed 500 characters")
```

**Enforcement**: On task creation and update

### Rule 2: Status Values
```python
def validate_status(status: str) -> None:
    if status not in ("pending", "completed"):
        raise ValueError("Status must be 'pending' or 'completed'")
```

**Enforcement**: On task creation and status change

### Rule 3: ID Uniqueness
```python
def validate_id_unique(task_id: int, existing_ids: Set[int]) -> None:
    if task_id in existing_ids:
        raise ValueError(f"Task ID {task_id} already exists")
```

**Enforcement**: On task creation (handled by storage layer)

### Rule 4: Completed Timestamp Consistency
```python
def validate_completed_consistency(status: str, completed: Optional[datetime]) -> None:
    if status == "pending" and completed is not None:
        raise ValueError("Pending tasks cannot have completion timestamp")
    if status == "completed" and completed is None:
        raise ValueError("Completed tasks must have completion timestamp")
```

**Enforcement**: On status change

---

## State Transitions

### New Task Creation
```
State: (none) → pending
Actions:
  - Generate unique ID (next_id++)
  - Set description (validated)
  - Set status = "pending"
  - Set created = current_timestamp
  - Set completed = None
```

### Mark Task Complete
```
State: pending → completed
Actions:
  - Validate task exists
  - Validate status == "pending" (cannot re-complete)
  - Set status = "completed"
  - Set completed = current_timestamp
```

### Update Task Description
```
State: pending → pending (or completed → completed)
Actions:
  - Validate new description (length, non-empty)
  - Update description field
  - Status, timestamps unchanged
```

### Delete Task
```
State: (any) → (removed)
Actions:
  - Validate task exists
  - Remove from storage
  - No state change (task no longer exists)
```

---

## State Diagram

```
┌─────────────┐
│   (Create)  │
└──────┬──────┘
       │
       ▼
┌─────────────────────────┐
│      PENDING            │
│  status: "pending"      │◄───────────┐
│  completed: None        │            │
└────┬────────────────┬───┘            │
     │                │                │
     │ mark_complete  │ update         │
     │                │ description    │
     ▼                │                │
┌─────────────────────┴────┐           │
│      COMPLETED           ├───────────┘
│  status: "completed"     │   update
│  completed: <timestamp>  │   description
└──────────────────────────┘
```

**Note**: Phase 1 does not support un-completing tasks (completed → pending).

---

## Example Instances

### Example 1: New Pending Task
```python
Task(
    id=1001,
    description="Buy groceries",
    status="pending",
    created=datetime(2025, 12, 27, 14, 30, 0),
    completed=None
)
```

### Example 2: Completed Task
```python
Task(
    id=1001,
    description="Buy groceries",
    status="completed",
    created=datetime(2025, 12, 27, 14, 30, 0),
    completed=datetime(2025, 12, 27, 16, 45, 30)
)
```

### Example 3: Updated Task (Still Pending)
```python
Task(
    id=1001,
    description="Buy groceries and cook dinner",  # Updated
    status="pending",
    created=datetime(2025, 12, 27, 14, 30, 0),
    completed=None
)
```

---

## Edge Cases

### Empty or Whitespace Descriptions
```python
# Invalid - empty string
Task(id=1001, description="", ...)  # Raises ValueError

# Invalid - whitespace only
Task(id=1001, description="   ", ...)  # Raises ValueError after strip()

# Valid - contains actual text
Task(id=1001, description="  Task  ", ...)  # Stripped to "Task"
```

### Long Descriptions
```python
# Invalid - exceeds 500 characters
description = "A" * 501
Task(id=1001, description=description, ...)  # Raises ValueError

# Valid - exactly 500 characters
description = "A" * 500
Task(id=1001, description=description, ...)  # OK
```

### Special Characters
```python
# Valid - quotes, newlines, unicode all allowed
Task(
    id=1001,
    description='Buy "organic" groceries\nInclude: 🥕🥦🍎',
    status="pending",
    created=datetime.now(),
    completed=None
)
```

### Invalid Status Values
```python
# Invalid - wrong status
Task(id=1001, description="Task", status="in_progress", ...)  # Raises ValueError
Task(id=1001, description="Task", status="PENDING", ...)  # Raises ValueError (case-sensitive)

# Valid
Task(id=1001, description="Task", status="pending", ...)  # OK
```

---

## Phase 2+ Evolution

### New Fields (Backward Compatible)
```python
@dataclass
class Task:
    # Phase 1 fields (unchanged)
    id: int
    description: str
    status: str
    created: datetime
    completed: Optional[datetime] = None

    # Phase 2 additions (all optional with defaults)
    priority: str = "medium"  # "high", "medium", "low"
    due_date: Optional[datetime] = None
    tags: List[str] = field(default_factory=list)

    # Phase 4 additions
    user_id: Optional[int] = None
    shared_with: List[int] = field(default_factory=list)
```

### Status Enum (Breaking Change - Requires Migration)
```python
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"  # New
    COMPLETED = "completed"
    BLOCKED = "blocked"  # New
    ARCHIVED = "archived"  # New

@dataclass
class Task:
    status: TaskStatus  # Was: str
```

---

## Summary

| Attribute | Type | Required | Validation | Extensible |
|-----------|------|----------|------------|------------|
| **id** | int | Yes (auto) | Unique, positive | ✅ Composite key/UUID |
| **description** | str | Yes | 1-500 chars, non-empty | ✅ Rich text/markdown |
| **status** | str | Yes | "pending" or "completed" | ✅ Enum with more states |
| **created** | datetime | Yes (auto) | Valid timestamp | ✅ Timezone support |
| **completed** | Optional[datetime] | No | Consistent with status | ✅ Change history |

**Total Fields**: 5 (Phase 1) → 10+ (Phase 5)
**Validation Rules**: 4 (Phase 1) → 10+ (Phase 5)
**State Transitions**: 3 (Phase 1) → 8+ (Phase 5)
