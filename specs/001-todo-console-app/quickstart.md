# Quickstart Guide: Todo Console App (Phase 1)

**Date**: 2025-12-27
**Feature**: Todo Console Application
**Purpose**: User guide for running and using the application

---

## Prerequisites

- **Python 3.13+** installed on your system
- **No external dependencies** required (standard library only)
- **Terminal/Console** access (Windows, macOS, or Linux)

### Check Python Version
```bash
python --version
# Should output: Python 3.13.x or higher
```

---

## Installation

**No installation needed!** The application uses only Python standard library modules.

---

## Running the Application

### Step 1: Navigate to Project Directory
```bash
cd /path/to/todo_console
```

### Step 2: Run the Application
```bash
python src/todo_app.py
```

### Step 3: You'll See the Main Menu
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

## Usage Guide

### Command 1: Add Task

**Purpose**: Create a new todo item

**Steps**:
1. Select `1` from main menu
2. Enter task description when prompted
3. Task is created with unique ID

**Example**:
```
Enter choice (1-6): 1

Enter task description: Buy groceries

✓ Task created successfully!
ID: 1001
Description: Buy groceries
Status: pending
Created: 2025-12-27 14:30:00

Press Enter to continue...
```

**Validation**:
- Description cannot be empty
- Description cannot exceed 500 characters
- Whitespace-only descriptions rejected

---

### Command 2: View Tasks

**Purpose**: Display all tasks in your list

**Steps**:
1. Select `2` from main menu
2. All tasks displayed in table format

**Example (with tasks)**:
```
Enter choice (1-6): 2

=== All Tasks ===
ID    | Description              | Status    | Created
------+-------------------------+-----------+---------------------
1001  | Buy groceries           | pending   | 2025-12-27 14:30:00
1002  | Write report            | completed | 2025-12-27 10:15:00
1003  | Call dentist            | pending   | 2025-12-27 15:00:00

Total tasks: 3 (2 pending, 1 completed)

Press Enter to continue...
```

**Example (no tasks)**:
```
Enter choice (1-6): 2

No tasks found.

Press Enter to continue...
```

---

### Command 3: Update Task

**Purpose**: Modify an existing task's description

**Steps**:
1. Select `3` from main menu
2. Enter task ID to update
3. Enter new description

**Example**:
```
Enter choice (1-6): 3

Enter task ID to update: 1001
Enter new description: Buy organic groceries

✓ Task updated successfully!
ID: 1001
Description: Buy organic groceries
Status: pending

Press Enter to continue...
```

**Error Handling**:
```
Enter task ID to update: 9999
Error: Task with ID 9999 not found

Press Enter to continue...
```

---

### Command 4: Delete Task

**Purpose**: Permanently remove a task from your list

**Steps**:
1. Select `4` from main menu
2. Enter task ID to delete
3. Task is removed (no confirmation prompt in Phase 1)

**Example**:
```
Enter choice (1-6): 4

Enter task ID to delete: 1001

✓ Task deleted successfully!
ID: 1001

Press Enter to continue...
```

**Error Handling**:
```
Enter task ID to delete: 9999
Task not found

Press Enter to continue...
```

---

### Command 5: Mark Task Complete

**Purpose**: Mark a pending task as completed

**Steps**:
1. Select `5` from main menu
2. Enter task ID to mark complete
3. Task status updated to "completed"

**Example**:
```
Enter choice (1-6): 5

Enter task ID to mark complete: 1001

✓ Task marked complete!
ID: 1001
Description: Buy groceries
Status: completed
Completed: 2025-12-27 16:45:30

Press Enter to continue...
```

**Error Handling**:
```
# Task not found
Enter task ID to mark complete: 9999
Error: Task with ID 9999 not found

# Already completed
Enter task ID to mark complete: 1001
Error: Task 1001 is already completed

Press Enter to continue...
```

---

### Command 6: Exit

**Purpose**: Close the application

**Steps**:
1. Select `6` from main menu
2. Application exits

**Example**:
```
Enter choice (1-6): 6

⚠ Warning: All tasks will be lost upon exit (in-memory storage only).

Thank you for using TODO Console App!
Goodbye!
```

**Important**: All tasks are stored in-memory only. When you exit, all data is lost.

---

## Example Workflow

### Complete Task Lifecycle
```
# 1. Start application
python src/todo_app.py

# 2. Add a task
Choose: 1
Enter: "Buy groceries"
Result: Task 1001 created

# 3. View tasks
Choose: 2
Result: Shows task 1001 (pending)

# 4. Update task
Choose: 3
Enter ID: 1001
Enter: "Buy organic groceries and cook dinner"
Result: Task 1001 updated

# 5. View tasks (verify update)
Choose: 2
Result: Shows updated task 1001

# 6. Mark complete
Choose: 5
Enter ID: 1001
Result: Task 1001 completed

# 7. View tasks (verify completion)
Choose: 2
Result: Shows task 1001 (completed)

# 8. Delete task
Choose: 4
Enter ID: 1001
Result: Task 1001 deleted

# 9. View tasks (verify deletion)
Choose: 2
Result: No tasks found

# 10. Exit
Choose: 6
```

---

## Limitations (Phase 1)

### In-Memory Storage Only
- **All tasks lost on exit** - no file or database persistence
- **Single session** - cannot resume tasks from previous session
- **No crash recovery** - power loss or crash loses all data

### No Advanced Features
- **No priorities** - cannot mark tasks as high/medium/low priority
- **No due dates** - cannot set deadlines or reminders
- **No tags/categories** - cannot organize tasks into groups
- **No search** - must scroll through entire list
- **No filtering** - cannot filter by status or other criteria
- **No sorting** - tasks always in creation order
- **No undo** - deleted tasks cannot be recovered

### Single User
- **No user accounts** - one task list per application instance
- **No sharing** - cannot share tasks with others
- **No synchronization** - cannot sync across devices

---

## Tips & Best Practices

### Writing Good Task Descriptions
✅ **Good**:
- "Buy groceries: milk, bread, eggs"
- "Call dentist to schedule checkup"
- "Write project report for Q4"

❌ **Avoid**:
- "" (empty)
- "   " (whitespace only)
- Very long descriptions (>500 chars)

### Managing Your Task List
1. **Add tasks as they come to mind** - don't wait
2. **View tasks regularly** - stay aware of pending work
3. **Mark complete promptly** - track progress accurately
4. **Delete obsolete tasks** - keep list focused
5. **Update descriptions for clarity** - refine as you learn more

### Working Around Limitations
- **Session length**: Complete your workflow in one session
- **No persistence**: Take screenshots or copy-paste tasks to save externally
- **No priorities**: Add [HIGH] prefix to descriptions manually
- **No due dates**: Add dates to descriptions manually (e.g., "Pay bills (due 12/31)")

---

## Troubleshooting

### Application Won't Start
```
Problem: "python: command not found"
Solution: Install Python 3.13+ or use 'python3' instead of 'python'

Problem: "ImportError: No module named ..."
Solution: Ensure Python 3.13+ (standard library modules should exist)
```

### Invalid Input Errors
```
Problem: "Invalid choice. Please enter 1-6."
Solution: Enter only numbers 1 through 6

Problem: "Invalid input. Please enter a valid task ID."
Solution: Enter numeric task ID (e.g., 1001, not "task 1001")
```

### Task Not Found
```
Problem: "Error: Task with ID 1001 not found"
Solutions:
  - Use Command 2 (View tasks) to see all task IDs
  - Verify you're using correct ID number
  - Check if task was already deleted
```

### Cannot Complete Task
```
Problem: "Error: Task 1001 is already completed"
Solution: Task is already in completed state (Phase 1 does not support un-completing)
```

---

## Future Phases

### Phase 2 (Coming Soon)
- ✨ **File persistence** - tasks saved to disk
- ✨ **Task priorities** - high/medium/low levels
- ✨ **Due dates** - schedule and track deadlines
- ✨ **Tags/categories** - organize tasks into groups

### Phase 3 (Planned)
- 🔍 **Search functionality** - find tasks by keyword
- 📊 **Filtering** - filter by status, priority, tags
- 📈 **Sorting** - sort by date, priority, status

### Phase 4 (Planned)
- 👥 **Multi-user support** - user accounts and authentication
- 🔄 **Synchronization** - sync across devices

### Phase 5 (Planned)
- 🌐 **Web interface** - browser-based access
- 📱 **Mobile app** - iOS and Android
- 🔌 **API** - integrate with other tools

---

## Support

For issues, questions, or feedback:
- **Documentation**: See `README.md` in project root
- **Specifications**: See `specs/001-todo-console-app/spec.md`
- **Architecture**: See `specs/001-todo-console-app/plan.md`

---

## License

[Insert license information here]

---

**Enjoy using TODO Console App!** 🎉
