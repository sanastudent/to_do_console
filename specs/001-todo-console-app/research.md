# Research & Technical Decisions: Todo Console App (Phase 1)

**Date**: 2025-12-27
**Feature**: Todo Console Application
**Purpose**: Document research findings and technical decisions for Phase 1 implementation

---

## Research Questions

1. Python 3.13 Best Practices - What features should we leverage?
2. Console UI Patterns - What's the best approach for menu-driven interfaces?
3. In-Memory Storage Design - Optimal data structures?
4. Testing Strategy - How to test CLI applications?
5. Future-Ready Architecture - How to design for Phases 2-5?

---

## Decision 1: Python 3.13 Features

### Decision
Use Python 3.13 with `dataclasses`, type hints, and pattern matching

### Rationale
- **dataclasses**: Automatic `__init__`, `__repr__`, `__eq__` generation reduces boilerplate
- **Type hints**: Improve code clarity, enable static analysis, document intent
- **Pattern matching** (match/case): Simplifies command routing in CLI
- **Standard library only**: No external dependencies (meets FR-013)

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Named tuples | Immutable, simple | Rigid, hard to extend | Can't add fields in Phase 2 |
| Plain dictionaries | Flexible | No type safety, error-prone | Lacks structure and validation |
| Manual classes | Full control | More boilerplate | Dataclasses provide same functionality with less code |

### Implementation Impact
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    description: str
    status: str
    created: datetime
    completed: Optional[datetime] = None
```

### Phase 2-5 Migration
- Can add fields (`priority`, `due_date`, `tags`, `user_id`) without breaking changes
- Type hints support static analysis as codebase grows
- Pattern matching can handle complex routing in Phase 5 API

---

## Decision 2: Console UI Pattern

### Decision
Menu-driven interface with numbered commands

### Rationale
- **User-friendly**: Clear, numbered options reduce confusion
- **Testable**: Command parsing is straightforward to mock
- **Scalable**: Easy to add commands in future phases
- **Standard pattern**: Matches existing skills' approach

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| CLI arguments (todo.py add "task") | Scriptable, fast | Less interactive, complex arg parsing | Phase 1 prioritizes usability over automation |
| REPL-style shell | Powerful, extensible | Complex implementation | Overkill for 5 commands |
| Mixed (menu + args) | Flexible | Confusing UX, complex code | Too much complexity for Phase 1 |

### Implementation Impact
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

### User Flow
1. Display menu
2. Get user choice (1-6)
3. Dispatch to handler based on choice
4. Execute operation
5. Display result/error
6. Return to menu (unless exit)

### Phase 2-5 Migration
- Menu can grow to 10-15 options (priorities, search, filters)
- Can add sub-menus for complex features
- Can layer CLI args on top without changing menu

---

## Decision 3: In-Memory Storage Structure

### Decision
Dictionary with integer keys (task IDs), values are Task objects

### Rationale
- **O(1) lookup**: Fast access by ID for complete/update/delete
- **User-friendly IDs**: Integers are simple, predictable
- **Serializable**: Easily converted to JSON/pickle for Phase 2
- **Efficient**: Handles 100 tasks with minimal overhead

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| List | Simple, ordered | O(n) lookup by ID | Need fast ID-based access |
| UUID keys | Globally unique, collision-resistant | Hard to type, not user-friendly | Overkill for single-user Phase 1 |
| SQLite database | Persistent, queryable | External dependency, out of scope | Phase 1 explicitly excludes persistence |

### Implementation Impact
```python
class InMemoryTaskStorage:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1001  # Start at 1001 for clarity

    def add(self, task: Task) -> None:
        self.tasks[task.id] = task

    def get(self, task_id: int) -> Optional[Task]:
        return self.tasks.get(task_id)
```

### ID Strategy
- Start at **1001** (clear distinction from list indices)
- Increment sequentially
- Can migrate to UUIDs or composite keys (user_id + task_id) in Phase 4

### Phase 2 Migration Path
```python
# Phase 1: In-memory
storage = InMemoryTaskStorage()

# Phase 2: File persistence (drop-in replacement)
storage = FileTaskStorage("tasks.json")

# Phase 2: Database (drop-in replacement)
storage = DatabaseTaskStorage(db_connection)
```

---

## Decision 4: Testing Strategy

### Decision
Unit tests for models/storage/service, integration tests for CLI workflows

### Rationale
- **unittest**: Standard library (no pytest needed), meets FR-013
- **Clear separation**: Unit tests isolate components, integration tests validate workflows
- **Matches spec**: Acceptance scenarios map directly to integration tests
- **TDD-ready**: Constitution Principle III requires test-first workflow

### Test Structure
```
tests/
├── test_task_model.py   # Task creation, validation, state transitions
├── test_storage.py      # CRUD operations on TaskStorage
├── test_service.py      # Business logic, validation in TaskService
├── test_cli.py          # Full user workflows (integration tests)
└── __init__.py
```

### Test Coverage Goals
| Layer | Test Type | Coverage | Example |
|-------|-----------|----------|---------|
| Task model | Unit | 100% | Validate description length limits |
| TaskStorage | Unit | 100% | Test add/get/update/delete/list |
| TaskService | Unit | 100% | Test validation, mark_complete logic |
| TodoCLI | Integration | User stories | Test full add→view→complete workflow |

### Mocking Strategy
- **CLI tests**: Mock `input()` to simulate user input, capture `print()` output
- **Service tests**: No mocking (pure functions, only depends on storage)
- **Storage tests**: No mocking (in-memory, no external dependencies)

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| pytest | Better features, fixtures | External dependency | Violates FR-013 (standard library only) |
| Manual testing only | Fast for Phase 1 | No regression protection | Doesn't create reusable intelligence |
| Integration tests only | Validates real workflows | Hard to isolate failures | Need unit tests for debugging |

### Phase 2-5 Impact
- Same test structure applies (add storage integration tests)
- Can add performance tests (Phase 3 search benchmarks)
- Can add API tests (Phase 5 REST endpoint validation)

---

## Decision 5: Future-Ready Architecture Pattern

### Decision
Layered architecture with dependency inversion

### Architecture Layers
```
┌─────────────────────────┐
│   Presentation Layer    │  TodoCLI (console interface)
└───────────┬─────────────┘
            │ uses
┌───────────▼─────────────┐
│     Service Layer       │  TaskService (business logic)
└───────────┬─────────────┘
            │ uses
┌───────────▼─────────────┐
│    Storage Layer        │  TaskStorage (data access)
└───────────┬─────────────┘
            │ stores
┌───────────▼─────────────┐
│     Model Layer         │  Task (data structure)
└─────────────────────────┘
```

### Rationale
- **Single Responsibility**: Each layer has one job
- **Dependency Inversion**: Storage is interface-like, swappable
- **Reusability**: Service layer can be reused by API (Phase 5)
- **Testability**: Each layer independently testable
- **Extensibility**: Add layers without changing existing code

### Layer Responsibilities

| Layer | Responsibility | Phase 1 Implementation | Phase 2-5 Evolution |
|-------|----------------|------------------------|---------------------|
| **Model** | Data structure | `Task` dataclass | Add fields (priority, due_date, tags, user_id) |
| **Storage** | Data persistence | In-memory dictionary | File, database, cloud storage |
| **Service** | Business logic | Validation, CRUD operations | Search, filters, permissions, sync |
| **Presentation** | User interface | Console CLI | API endpoints, web UI, mobile app |

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Single-file monolith | Simpler for Phase 1 | Blocks Phase 2-5 evolution | Constitution Principle IV requires future-ready design |
| Over-engineered (Repository, Factory, DI) | Enterprise patterns | Unnecessary complexity | YAGNI - overkill for Phase 1 |
| No abstraction | Fastest to implement | Requires major refactoring for Phase 2 | Technical debt undermines future phases |

### Phase 2 Migration Example

**Adding File Persistence** (no changes to Service or Presentation):
```python
# Phase 1: TaskStorage interface
class TaskStorage:
    def add(self, task: Task) -> None: ...
    def get(self, task_id: int) -> Optional[Task]: ...

# Phase 1: In-memory implementation
class InMemoryTaskStorage(TaskStorage):
    def __init__(self):
        self.tasks = {}

# Phase 2: File implementation (drop-in replacement)
class FileTaskStorage(TaskStorage):
    def __init__(self, filename: str):
        self.filename = filename
        self.tasks = self._load()

    def add(self, task: Task) -> None:
        self.tasks[task.id] = task
        self._save()

# Usage (only one line changes)
# storage = InMemoryTaskStorage()  # Phase 1
storage = FileTaskStorage("tasks.json")  # Phase 2
service = TaskService(storage)  # Same!
cli = TodoCLI(service)  # Same!
```

### Phase 5 API Migration Example

**Adding REST API** (reuses Service layer):
```python
# Phase 5: Service layer is reused
service = TaskService(storage)

# Flask API (new presentation layer)
@app.post("/api/tasks")
def create_task():
    data = request.json
    task = service.create_task(data["description"])
    return jsonify(task)

# CLI (existing presentation layer)
cli = TodoCLI(service)  # Still works!
```

### Complexity Justification
- **4 classes**: Minimal overhead for Phase 1 (~300 lines total)
- **Clear boundaries**: Each class ~75 lines, easy to understand
- **Constitution mandates**: Principle IV requires future-ready architecture
- **ROI**: Slight Phase 1 overhead pays off massively in Phases 2-5

---

## Summary

| Decision | Choice | Key Benefit | Phase 2-5 Impact |
|----------|--------|-------------|------------------|
| **Language Features** | Dataclasses, type hints, pattern matching | Clean code, type safety | Easy to add fields and complexity |
| **UI Pattern** | Menu-driven interface | User-friendly, testable | Scalable to 15+ commands |
| **Storage Structure** | Dictionary (int keys, Task values) | O(1) lookup, serializable | Swappable for file/DB |
| **Testing Strategy** | unittest unit + integration tests | Standard library, TDD-ready | Scales to performance/API tests |
| **Architecture** | Layered (Model-Storage-Service-Presentation) | Future-ready, testable | Enables persistence, API, multi-platform |

---

## Open Questions

**None** - All research questions resolved with clear decisions documented.

---

## References

- Python 3.13 Documentation: https://docs.python.org/3.13/
- Dataclasses Guide: https://docs.python.org/3.13/library/dataclasses.html
- unittest Framework: https://docs.python.org/3.13/library/unittest.html
- Existing Skills: `.claude/skills/` (patterns for validation, UI, error handling)
- Constitution: `.specify/memory/constitution.md` (Principle IV: Future-Ready Architecture)
