---
id: 008
title: Implement InMemoryTaskStorage GREEN phase
stage: green
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["tdd", "storage", "implementation", "green-phase"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo_app.py
tests:
  - tests/test_storage.py (15/15 tests PASSING - GREEN)
  - tests/test_task_model.py (5/5 tests PASSING)
---

## Prompt

Execute Task T030 from tasks.md:

"Implement InMemoryTaskStorage in src/todo_app.py"

Requirements from failing tests (test_storage.py):
1. Create InMemoryTaskStorage class with methods: add, get, update, delete, list_all, get_next_id
2. Must make existing 16 storage tests pass
3. Store tasks in dictionary: {id: Task}
4. Generate unique sequential IDs starting from 1001
5. Handle edge cases: duplicate IDs, non-existent tasks
6. Return appropriate values (None for not found, bool for delete success)

Implementation constraints:
- Add class to existing src/todo_app.py file
- Import Task dataclass from same file
- Follow exact method signatures from plan.md
- Make ALL 16 storage tests pass

Generate updated todo_app.py with InMemoryTaskStorage implementation.

## Response snapshot

**Task T030 Completed:** Implemented InMemoryTaskStorage class in src/todo_app.py:144-255

**Implementation:**
```python
class InMemoryTaskStorage:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1001

    def add(self, task: Task) -> None
    def get(self, task_id: int) -> Optional[Task]
    def update(self, task: Task) -> None  # Raises KeyError if not found
    def delete(self, task_id: int) -> bool
    def list_all(self) -> list[Task]  # Returns copy, not reference
    def get_next_id(self) -> int
```

**Key Design Decisions:**
- Dictionary storage for O(1) lookup performance
- ID counter increments automatically when adding tasks
- ID never decrements (even after deletion) to ensure uniqueness
- `update()` raises KeyError for non-existent tasks (explicit error handling)
- `list_all()` returns list copy to prevent external modification
- Duplicate IDs overwrite (simple dictionary behavior)

**Test Results:**
- ✅ All 15 storage tests PASS (GREEN phase achieved)
- ✅ All 5 Task model tests still PASS
- Total: 20/20 tests passing

## Outcome

- ✅ Impact: Storage layer complete and fully tested - foundation for service layer
- 🧪 Tests: GREEN phase achieved - 15/15 storage tests passing
- 📁 Files: src/todo_app.py (255 lines total, InMemoryTaskStorage 112 lines)
- 🔁 Next prompts: Implement TaskService (T031) to enable business logic layer
- 🧠 Reflection: Clean implementation following contracts from plan.md, all edge cases handled correctly

## Evaluation notes (flywheel)

- Failure modes observed: None - all tests pass on first implementation
- Graders run and results (PASS/FAIL): GREEN phase PASS - 15/15 storage tests passing
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement TaskService (T031) to continue GREEN phase
