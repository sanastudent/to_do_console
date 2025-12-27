---
id: 013
title: Fix handle_complete input validation consistency
stage: refactor
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["refactor", "ux-improvement", "error-handling", "consistency", "complete"]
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

Fix handle_complete() method in src/todo_app.py:

Apply same improvements as handle_update() and handle_delete():

Current issues:
1. Shows "Error: Task with ID 1 not found" (confusing - IDs start at 1001)
2. No validation for non-integer input

Fix requirements:
1. Prompt: "Enter task ID to mark complete: "
2. Validate integer input first
3. If not integer → Show: "Error: Please enter a valid number"
4. Show available task IDs: "Available IDs: 1001, 1002, ..."
5. If valid number but task not found → "Task with ID {id} not found. Available IDs: ..."
6. Success message: "✓ Task {id} marked as completed!"
7. Maintain all existing functionality
8. Don't break existing tests

Update ONLY handle_complete() method (lines ~560-610).

## Response snapshot

**Bug Fix Completed:** Enhanced handle_complete() method in src/todo_app.py:654-698

**Changes Made:**
```python
def handle_complete(self) -> None:
    try:
        # Get and validate task ID input (with .strip())
        task_id_str = input("\nEnter task ID to mark complete: ").strip()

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
```

**Improvements:**
1. Nested try-catch for int conversion validation (consistent pattern)
2. Clear error message: "Please enter a valid number"
3. Helpful context: Shows available IDs after errors
4. Early return on validation failure (cleaner flow)
5. Strips whitespace from input
6. Better success message includes ID: "Task {id} marked as completed!"
7. **Complete consistency** across all three ID input methods (update, delete, complete)

**User Experience:**
- Before: User enters "1" (wrong ID) → "Error: Task with ID 1 not found" (no context)
- After: User enters "1" → "Error: Task with ID 1 not found" + "Available IDs: 1001, 1002, 1003" (helpful guidance)

**Consistency Achieved:**
- **All three ID-based operations now use identical validation pattern:**
  - handle_update(): ✅ Consistent validation
  - handle_delete(): ✅ Consistent validation
  - handle_complete(): ✅ Consistent validation
- **Unified UX across entire CLI application**

**Test Status:**
- ✅ All 64 tests still passing (100%)
- ✅ No regressions
- ✅ Method signature unchanged

## Outcome

- ✅ Impact: **Complete UX consistency** achieved across all CLI operations - users now get the same helpful error messages everywhere
- 🧪 Tests: REFACTOR phase COMPLETE - 64/64 tests passing (100%)
- 📁 Files: src/todo_app.py (handle_complete method: 45 lines)
- 🔁 Next prompts: User Story 1 complete and polished - ready for manual testing or User Story 2
- 🧠 Reflection: Systematic application of consistent patterns across similar methods improves overall UX and reduces user confusion significantly. All ID-based operations now provide clear guidance when errors occur.

## Evaluation notes (flywheel)

- Failure modes observed: None - refactoring successful with no test failures
- Graders run and results (PASS/FAIL): REFACTOR phase COMPLETE - all tests passing
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Manual integration testing or begin User Story 2 implementation
