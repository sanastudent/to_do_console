---
description: Add a new task to the TODO list with priority, due date, and tags
handoffs:
  - label: List All Tasks
    agent: list-tasks
    prompt: Show me all tasks
  - label: Complete Task
    agent: complete-task
    prompt: Mark a task as complete
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

The text the user typed after `/add-task` in the triggering message is the task description. Parse optional flags for:
- Priority: `--priority <high|medium|low>` (default: medium)
- Due date: `--due <date>` (default: none)
- Tags: `--tags <tag1,tag2,...>` (default: none)

**Steps:**

1. **Parse Task Input**
   - Extract task description from arguments
   - Parse optional flags (priority, due date, tags)
   - Validate input format
   - If empty description: ERROR "No task description provided"

2. **Validate Task Data**
   - Ensure task description is not empty
   - Validate priority level (if provided)
   - Validate due date format (if provided)
   - Sanitize tags (if provided)

3. **Create Task Object**
   - Generate unique task ID (timestamp-based or incremental)
   - Set task status to "pending"
   - Set creation timestamp
   - Apply default values for missing fields

4. **Store Task**
   - Load existing tasks from storage (file/database)
   - Add new task to collection
   - Save updated task list
   - Handle storage errors gracefully

5. **Confirm Creation**
   - Display task ID and summary
   - Show task details (priority, due date, tags)
   - Suggest next actions (list tasks, complete task)

## Examples

```bash
# Simple task
/add-task Write project documentation

# Task with priority
/add-task Fix login bug --priority high

# Task with due date
/add-task Review pull request --due 2025-12-31

# Full featured task
/add-task Implement user authentication --priority high --due 2025-12-30 --tags security,backend
```

## Output Format

After creating the task, display:

```
✓ Task created successfully!

ID:       [TASK_ID]
Title:    [TASK_DESCRIPTION]
Priority: [PRIORITY]
Due:      [DUE_DATE or "Not set"]
Tags:     [TAGS or "None"]
Status:   pending
Created:  [TIMESTAMP]

Next steps:
• View all tasks: /list-tasks
• Mark complete: /complete-task [TASK_ID]
```

## Error Handling

- **Empty description**: Prompt user to provide task description
- **Invalid priority**: Default to "medium" with warning
- **Invalid date format**: Prompt user for correct format (YYYY-MM-DD)
- **Storage errors**: Display error and suggest retry

## Implementation Notes

- Task IDs should be unique and sortable
- Support both command-line flags and interactive prompts
- Persist tasks to storage immediately
- Consider concurrent access (locking if needed)
- Validate all user input before storage
