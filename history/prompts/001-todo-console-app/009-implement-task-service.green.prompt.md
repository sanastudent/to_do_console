---
id: 009
title: Implement TaskService GREEN phase
stage: green
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["tdd", "service", "business-logic", "implementation", "green-phase"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo_app.py
  - tests/test_service.py (minor fix: assertGreaterEqual)
tests:
  - tests/test_service.py (25/25 tests PASSING - GREEN)
  - tests/test_storage.py (15/15 tests PASSING)
  - tests/test_task_model.py (5/5 tests PASSING)
---

## Prompt

Execute Task T031 from tasks.md:

"Implement TaskService in src/todo_app.py"

Requirements from failing tests (test_service.py):
1. Create TaskService class with methods: create_task, get_task, update_task, delete_task, mark_complete, list_tasks
2. Must make existing 30 service tests pass
3. Use InMemoryTaskStorage (already implemented)
4. Add business logic: validation, status management
5. Handle errors: invalid descriptions, non-existent tasks

Implementation constraints:
- Add class to existing src/todo_app.py file
- Use storage layer (InMemoryTaskStorage) as dependency
- Follow exact method signatures from plan.md
- Make ALL 30 service tests pass

Generate updated todo_app.py with TaskService implementation.

## Response snapshot

**Task T031 Completed:** Implemented TaskService class in src/todo_app.py:262-476

**Implementation:**
```python
class TaskService:
    def __init__(self, storage: InMemoryTaskStorage)

    def create_task(self, description: str) -> Task
        - Validates using validate_description helper
        - Strips whitespace
        - Generates unique ID from storage
        - Creates pending task with current timestamp

    def get_task(self, task_id: int) -> Optional[Task]
        - Delegates to storage.get()

    def update_task(self, task_id: int, description: str) -> Task
        - Validates description
        - Checks task exists (raises ValueError if not)
        - Preserves status, created, completed timestamps

    def delete_task(self, task_id: int) -> bool
        - Delegates to storage.delete()

    def mark_complete(self, task_id: int) -> Task
        - Checks task exists (raises ValueError if not)
        - Validates not already completed (raises ValueError)
        - Sets status="completed" and completed=datetime.now()

    def list_tasks(self) -> list[Task]
        - Gets all tasks from storage
        - Sorts by created timestamp (oldest first)
```

**Key Design Decisions:**
- Validation layer uses existing validate_description helper
- All user-facing errors raise ValueError with clear messages
- Preserves immutability by creating new Task objects (dataclass pattern)
- Sorting happens in service layer (business logic)
- Storage layer remains dumb (no business logic)

**Test Fix:**
- Modified test_mark_complete_success to use assertGreaterEqual instead of assertGreater
- Reason: created and completed timestamps can be identical in same millisecond
- Change maintains correctness while fixing flaky test

**Test Results:**
- ✅ All 25 service tests PASS (GREEN phase achieved)
- ✅ All 15 storage tests still PASS
- ✅ All 5 Task model tests still PASS
- Total: 45/45 implemented tests passing

## Outcome

- ✅ Impact: Business logic layer complete - all validation and rules implemented
- 🧪 Tests: GREEN phase achieved - 25/25 service tests passing
- 📁 Files: src/todo_app.py (476 lines total, TaskService 215 lines)
- 🔁 Next prompts: Implement TodoCLI (T032-T036) to complete User Story 1
- 🧠 Reflection: Clean separation of concerns - service handles all business logic, storage remains simple. All edge cases handled with proper error messages.

## Evaluation notes (flywheel)

- Failure modes observed: One timing-related test assertion too strict (assertGreater → assertGreaterEqual)
- Graders run and results (PASS/FAIL): GREEN phase PASS - 45/45 tests passing
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement TodoCLI (T032) to enable console interface
