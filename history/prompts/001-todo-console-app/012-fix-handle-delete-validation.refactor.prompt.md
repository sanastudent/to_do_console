---
id: 012
title: Fix handle_delete input validation
stage: refactor
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["refactor", "ux-improvement", "error-handling", "consistency"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/todo_app.py
tests:
  - All 64 tests still passing (no regressions)
---

## Prompt

Fix handle_delete() method in src/todo_app.py:

Current behavior shows: "Task not found: ID 2" when user enters "2" but task ID is "1002"

Fix requirements:
1. First prompt: "Enter task ID to delete: "
2. Validate it's a valid integer
3. If not integer → Show: "Error: Please enter a valid number"
4. Show available task IDs: "Available IDs: 1001, 1002, ..."
5. If valid number but task not found → "Task with ID {id} not found. Available IDs: ..."
6. Success message: "✓ Task {id} deleted successfully!"

Update ONLY handle_delete() method (lines ~680-730).
Maintain all existing functionality.
Don't break existing tests.

## Response snapshot

**Bug Fix Completed:** Enhanced handle_delete() method in src/todo_app.py:616-652

**Changes Made:**
```python
def handle_delete(self) -> None:
    try:
        # Get and validate task ID input (with .strip())
        task_id_str = input("\nEnter task ID to delete: ").strip()

        # Validate input is a valid integer (nested try-catch)
        try:
            task_id = int(task_id_str)
        except ValueError:
            print(f"\nError: Please enter a valid number")
            # Show available task IDs
            tasks = self.service.list_tasks()
            if tasks:
                task_ids = ", ".join(str(task.id) for task in tasks)
                print(f"Available IDs: {task_ids}")
            return  # Early return on invalid input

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
```

**Improvements:**
1. Nested try-catch for int conversion validation (same pattern as handle_update)
2. Clear error message: "Please enter a valid number"
3. Helpful context: Shows available IDs after both types of errors
4. Early return on validation failure (cleaner flow)
5. Strips whitespace from input
6. Better success message includes ID: "Task {id} deleted successfully!"
7. Consistent error handling pattern across CLI methods

**User Experience:**
- Before: User enters "2" (wrong ID) → "Task not found: ID 2" (unclear what's wrong)
- After: User enters "2" → "Task with ID 2 not found" + "Available IDs: 1001, 1002, 1003" (helpful guidance)

**Consistency:**
- Now matches the improved pattern from handle_update()
- Consistent error messaging across all CLI input methods

**Test Status:**
- ✅ All 64 tests still passing (100%)
- ✅ No regressions
- ✅ Method signature unchanged

## Outcome

- ✅ Impact: Improved UX consistency across CLI - all ID input methods now have same validation pattern
- 🧪 Tests: REFACTOR phase PASS - 64/64 tests still passing (no regressions)
- 📁 Files: src/todo_app.py (handle_delete method: 37 lines)
- 🔁 Next prompts: Consider applying same pattern to handle_complete for consistency
- 🧠 Reflection: Establishing consistent UX patterns across similar operations improves user experience and reduces confusion.

## Evaluation notes (flywheel)

- Failure modes observed: None - refactoring successful with no test failures
- Graders run and results (PASS/FAIL): REFACTOR phase PASS - all tests passing
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Apply to handle_complete for complete consistency
