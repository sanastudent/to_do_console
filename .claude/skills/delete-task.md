---
description: Permanently delete one or more tasks with confirmation
handoffs:
  - label: List Tasks
    agent: list-tasks
    prompt: Show all tasks
  - label: Complete Task
    agent: complete-task
    prompt: Mark a task as complete instead of deleting
  - label: Add Task
    agent: add-task
    prompt: Add a new task
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

The text the user typed after `/delete-task` contains:
- Task ID(s): Single ID or comma-separated list
- Force deletion: `--force` to skip confirmation
- Delete completed: `--completed` to delete all completed tasks
- Delete by filter: `--priority <level>`, `--tag <name>`, `--older-than <days>`

**Steps:**

1. **Parse Arguments**
   - Extract task ID(s) from arguments
   - Parse deletion options (force, filters)
   - Validate input format
   - If empty: ERROR "No task ID or filter provided"

2. **Validate and Load Tasks**
   - Load tasks from storage
   - Verify each task ID exists
   - Apply filters if specified
   - Build list of tasks to delete

3. **Display Deletion Preview**
   - Show tasks that will be deleted
   - Display task details for confirmation
   - Calculate impact (count, priorities)
   - Warn if deleting high-priority tasks

4. **Confirm Deletion**
   - Unless `--force` flag is set, prompt for confirmation
   - For bulk operations, require explicit confirmation
   - Display "Type 'DELETE' to confirm" for safety
   - Abort if user cancels

5. **Create Backup**
   - Before deletion, create backup of tasks
   - Store in deletion history/archive
   - Ensure backup is successful before proceeding

6. **Delete Tasks**
   - Remove tasks from storage
   - Update task indices/counters
   - Save updated task list
   - Handle storage errors gracefully

7. **Display Results**
   - Confirm deletion with summary
   - Show backup location for recovery
   - Suggest next actions

## Examples

```bash
# Delete single task (with confirmation)
/delete-task 1001

# Delete multiple tasks
/delete-task 1001,1002,1003

# Force delete without confirmation
/delete-task 1001 --force

# Delete all completed tasks
/delete-task --completed

# Delete low-priority tasks
/delete-task --priority low

# Delete tasks older than 30 days
/delete-task --older-than 30

# Delete tasks with specific tag
/delete-task --tag archived
```

## Output Format

### Single Task Deletion

```
⚠ WARNING: You are about to PERMANENTLY delete this task

Task Details:
─────────────────────────────────────────────────────────────
ID:          1001
Title:       Implement user authentication
Priority:    high
Status:      pending
Created:     2025-12-20
Tags:        security, auth
─────────────────────────────────────────────────────────────

This action CANNOT be undone (backup will be created)

Type 'DELETE' to confirm: _
```

### After Deletion

```
✓ Task deleted successfully!

Deleted:     1001 - Implement user authentication
Backup:      .todo/backups/2025-12-26-143000.json
Remaining:   4 tasks (2 pending, 2 completed)

Recovery:
• To undo: /restore-task 1001
• Backup location: .todo/backups/

Next steps:
• View remaining: /list-tasks
• Add new task: /add-task <description>
```

### Bulk Deletion

```
⚠ WARNING: Bulk deletion of completed tasks

Tasks to be deleted: 12
─────────────────────────────────────────────────────────────
1001 | Write documentation           | completed
1002 | Fix login bug                 | completed
1003 | Review code                   | completed
... (9 more)
─────────────────────────────────────────────────────────────

This will permanently delete 12 completed tasks.
Backup will be created at: .todo/backups/2025-12-26-143000.json

Type 'DELETE' to confirm: _
```

## Error Handling

- **No task ID or filter**: Prompt user for required input
- **Invalid task ID**: Display error with valid task list
- **Task not found**: Suggest similar tasks or show all tasks
- **Storage errors**: Display error and abort deletion
- **Backup failure**: Abort deletion and warn user
- **Cancelled deletion**: Display cancellation message

## Safety Features

1. **Confirmation Required**
   - Default behavior requires explicit confirmation
   - Type 'DELETE' (case-sensitive) for safety
   - Multiple warnings for bulk operations

2. **Automatic Backup**
   - Create timestamped backup before deletion
   - Store in `.todo/backups/` directory
   - Keep backups for 30 days (configurable)

3. **Recovery Options**
   - Support restore from backup
   - Display backup location after deletion
   - Provide `/restore-task` command for recovery

4. **Audit Trail**
   - Log all deletions with timestamp
   - Record user who performed deletion
   - Maintain deletion history

## Implementation Notes

- Never delete without backup
- Support soft-delete (mark as deleted) vs hard-delete
- Implement deletion history/archive
- Consider retention policy for backups
- Validate permissions before deletion
- Support undo within session
- Warn about dependencies (if task has subtasks)
- Color-code warnings (red for permanent actions)
