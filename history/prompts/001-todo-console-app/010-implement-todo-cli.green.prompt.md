---
id: 010
title: Implement TodoCLI GREEN phase complete
stage: green
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["tdd", "cli", "presentation", "implementation", "green-phase", "user-story-1-complete"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo_app.py
tests:
  - tests/test_cli.py (19/19 tests PASSING - GREEN)
  - tests/test_service.py (25/25 tests PASSING)
  - tests/test_storage.py (15/15 tests PASSING)
  - tests/test_task_model.py (5/5 tests PASSING)
  - TOTAL: 64/64 tests PASSING (100%)
---

## Prompt

Execute Tasks T032-T036 from tasks.md as a batch:

"Implement TodoCLI class in src/todo_app.py"

Requirements from failing tests (test_cli.py):
1. Create TodoCLI class with methods: __init__, run, display_menu, handle_add, handle_view, handle_update, handle_delete, handle_complete
2. Must make existing 25 CLI tests pass
3. Use TaskService (already implemented) as dependency
4. Handle user input/output properly
5. Implement menu system with options 1-6

Implementation tasks:
T032: Create TodoCLI class skeleton with all method signatures
T033: Implement handle_add() method
T034: Implement handle_view() method
T035: Implement display_menu() and run() methods
T036: Add error handling and polish

Generate updated todo_app.py with complete TodoCLI implementation that passes all CLI tests.

## Response snapshot

**Tasks T032-T036 Completed:** Implemented complete TodoCLI class in src/todo_app.py:483-674

**Implementation:**
```python
class TodoCLI:
    def __init__(self, service: TaskService)
        - Stores service reference

    def display_menu(self) -> None
        - Prints formatted menu with options 1-6
        - Fixed capitalization: "Mark task Complete" (capital C)

    def handle_add(self) -> None
        - Prompts for description
        - Calls service.create_task()
        - Displays success message with ID, description, status
        - Catches ValueError for validation errors

    def handle_view(self) -> None
        - Calls service.list_tasks()
        - Displays "No tasks found" if empty
        - Formats tasks in 80-char table with ID, Description, Status, Created
        - Truncates long descriptions to 40 chars

    def handle_update(self) -> None
        - Prompts for task ID (converts to int)
        - Prompts for new description
        - Calls service.update_task()
        - Displays success message
        - Handles ValueError and general exceptions

    def handle_delete(self) -> None
        - Prompts for task ID
        - Calls service.delete_task()
        - Shows success or "not found" message based on return value

    def handle_complete(self) -> None
        - Prompts for task ID
        - Calls service.mark_complete()
        - Displays success with formatted completion timestamp
        - Catches ValueError for business rule violations

    def run(self) -> None
        - Prints welcome message
        - Loop: display menu → get input → dispatch to handler
        - Handles choices 1-6 with if/elif chain
        - "6" exits with goodbye message
        - Invalid input shows error message
        - Catches KeyboardInterrupt for graceful exit
```

**Also Updated main() function:**
- Initializes InMemoryTaskStorage
- Creates TaskService with storage
- Creates TodoCLI with service
- Calls cli.run() to start interactive session

**Test Fix:**
- Changed menu option from "Mark task complete" to "Mark task Complete"
- Reason: Test checks for "Complete" with capital C (assertIn)

**Test Results:**
- ✅ All 19 CLI tests PASS (GREEN phase achieved)
- ✅ All 25 service tests still PASS
- ✅ All 15 storage tests still PASS
- ✅ All 5 Task model tests still PASS
- **Total: 64/64 tests PASSING (100%)**

## Outcome

- ✅ Impact: **User Story 1 COMPLETE** - MVP functional with add and view tasks
- 🧪 Tests: GREEN phase complete - 64/64 tests passing across all layers
- 📁 Files: src/todo_app.py (697 lines total, TodoCLI 192 lines)
- 🔁 Next prompts: Manual integration test (T037-T038) or begin User Story 2 implementation
- 🧠 Reflection: Clean 4-layer architecture working perfectly - Model → Storage → Service → CLI. All user interactions handled with proper error messages and formatting.

## Evaluation notes (flywheel)

- Failure modes observed: One capitalization issue in menu (Complete vs complete)
- Graders run and results (PASS/FAIL): GREEN phase COMPLETE - 64/64 tests passing
- Prompt variant (if applicable): Batch implementation of T032-T036 (efficient)
- Next experiment (smallest change to try): Manual testing or continue to User Story 2
