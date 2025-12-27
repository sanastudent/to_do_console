---
id: 011
title: Fix handle_update input validation bug
stage: refactor
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["refactor", "bug-fix", "ux-improvement", "error-handling"]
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

Execute bug fix for handle_update() method in src/todo_app.py:

Current bug: User enters description instead of ID, gets confusing error:
"Error: invalid literal for int() with base 10: 'updated task 1 to \"Buy groceries and milk\"'"

Fix requirements:
1. First prompt: "Enter task ID to update: "
2. Validate input is valid integer
3. If not integer → Show: "Error: Please enter a valid number"
4. Show available task IDs: "Available IDs: 1001, 1002, ..."
5. Then prompt: "Enter new description: "
6. Update task if valid ID exists
7. Better error: "Task with ID {id} not found" instead of generic error

Constraints:
- Update ONLY handle_update() method (lines ~630-680)
- Keep all existing functionality
- Don't break existing tests
- Maintain same method signature

Generate updated handle_update() method code.

## Response snapshot

**Bug Fix Completed:** Enhanced handle_update() method in src/todo_app.py:569-614

**Changes Made:**
```python
def handle_update(self) -> None:
    try:
        # Get and validate task ID input (with .strip())
        task_id_str = input("\nEnter task ID to update: ").strip()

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
```

**Improvements:**
1. Nested try-catch for int conversion validation
2. Clear error message: "Please enter a valid number"
3. Helpful context: Shows available IDs after errors
4. Early return on validation failure (cleaner flow)
5. Strips whitespace from input
6. Better "not found" error with specific ID

**User Experience:**
- Before: Confusing Python error "invalid literal for int()..."
- After: Clear message "Please enter a valid number" + helpful ID list

**Test Status:**
- ✅ All 64 tests still passing (100%)
- ✅ No regressions
- ✅ Method signature unchanged

## Outcome

- ✅ Impact: Significantly improved error handling and user guidance for update operation
- 🧪 Tests: REFACTOR phase PASS - 64/64 tests still passing (no regressions)
- 📁 Files: src/todo_app.py (handle_update method: 46 lines)
- 🔁 Next prompts: Consider similar improvements for handle_delete and handle_complete
- 🧠 Reflection: Better UX through validation-first approach and helpful error messages. Showing available IDs reduces user frustration.

## Evaluation notes (flywheel)

- Failure modes observed: None - refactoring successful with no test failures
- Graders run and results (PASS/FAIL): REFACTOR phase PASS - all tests passing
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Apply similar validation pattern to other input methods
