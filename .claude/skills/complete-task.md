---
description: Mark one or more tasks as completed with optional completion notes
handoffs:
  - label: List Tasks
    agent: list-tasks
    prompt: Show all tasks
  - label: Add Task
    agent: add-task
    prompt: Add a new task
  - label: Delete Task
    agent: delete-task
    prompt: Delete a task permanently
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

The text the user typed after `/complete-task` contains:
- Task ID(s): Single ID or comma-separated list
- Optional completion note: `--note "completion details"`
- Bulk operation: `--all` to complete all pending tasks (requires confirmation)

**Steps:**

1. **Parse Arguments**
   - Extract task ID(s) from arguments
   - Parse optional completion note
   - Handle bulk completion flag
   - If empty: ERROR "No task ID provided"

2. **Validate Task IDs**
   - Load tasks from storage
   - Verify each task ID exists
   - Check if tasks are already completed
   - Warn about invalid or already-completed tasks

3. **Confirm Bulk Operations**
   - If `--all` flag: prompt for confirmation
   - Display count of tasks to be completed
   - Wait for user confirmation (y/n)
   - Abort if user declines

4. **Update Task Status**
   - Set task status to "completed"
   - Record completion timestamp
   - Add completion note if provided
   - Update task in storage

5. **Save Changes**
   - Write updated tasks to storage
   - Handle storage errors gracefully
   - Create backup before modification (optional)

6. **Display Results**
   - Show completed task details
   - Display summary of changes
   - Suggest next actions

## Examples

```bash
# Complete single task
/complete-task 1001

# Complete multiple tasks
/complete-task 1001,1002,1003

# Complete task with note
/complete-task 1001 --note "Fixed the authentication bug"

# Complete all pending tasks (with confirmation)
/complete-task --all
```

## Output Format

### Single Task

```
✓ Task completed successfully!

ID:          1001
Title:       Implement user authentication
Priority:    high
Completed:   2025-12-26 14:30:00
Duration:    2 days
Note:        Fixed the authentication bug

Next steps:
• View all tasks: /list-tasks
• View completed: /list-tasks --status completed
• Add new task: /add-task <description>
```

### Multiple Tasks

```
✓ Completed 3 tasks successfully!

Completed Tasks:
─────────────────────────────────────────────────────────────
1001 | Implement user authentication
1002 | Write documentation
1003 | Refactor code
─────────────────────────────────────────────────────────────

Summary:
• Total completed: 3
• Pending remaining: 2
• Completion time: 2025-12-26 14:30:00

Next steps:
• View remaining: /list-tasks
• Add new task: /add-task <description>
```

### Bulk Completion (with confirmation)

```
⚠ Warning: You are about to complete ALL pending tasks

Tasks to be completed: 5
────────────────────────────────────────────────────────────
1001 | [HIGH] Implement user authentication
1002 | [MEDIUM] Write documentation
1003 | [LOW] Refactor code
1004 | [MEDIUM] Review pull request
1005 | [HIGH] Fix critical bug
────────────────────────────────────────────────────────────

Confirm completion? (y/n): _
```

## Error Handling

- **No task ID**: Prompt user to provide task ID
- **Invalid task ID**: List valid task IDs
- **Task already completed**: Display warning and skip
- **Task not found**: Display error with similar task suggestions
- **Storage errors**: Display error and suggest retry
- **Bulk operation cancelled**: Display cancellation message

## Implementation Notes

- Support undo functionality (store previous state)
- Calculate task duration (created to completed time)
- Archive completed tasks after certain period
- Support completing tasks by description pattern (fuzzy match)
- Maintain completion history for analytics
- Consider adding celebration message for milestones
