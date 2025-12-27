---
description: Display all tasks with filtering, sorting, and formatting options
handoffs:
  - label: Add New Task
    agent: add-task
    prompt: Add a new task
  - label: Complete Task
    agent: complete-task
    prompt: Mark a task as complete
  - label: Edit Task
    agent: edit-task
    prompt: Edit an existing task
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

The text the user typed after `/list-tasks` contains optional filters and display options:
- Filter by status: `--status <pending|completed|all>` (default: pending)
- Filter by priority: `--priority <high|medium|low>` (default: all)
- Filter by tag: `--tag <tagname>` (default: all)
- Sort by: `--sort <id|priority|due|created>` (default: created)
- Display format: `--format <table|json|simple>` (default: table)

**Steps:**

1. **Parse Arguments**
   - Extract filter options from arguments
   - Parse sort preferences
   - Parse display format
   - Set defaults for missing options

2. **Load Tasks**
   - Read tasks from storage (file/database)
   - Handle empty task list gracefully
   - Handle storage errors with meaningful messages

3. **Apply Filters**
   - Filter by status (pending/completed/all)
   - Filter by priority if specified
   - Filter by tags if specified
   - Filter by due date if specified

4. **Sort Tasks**
   - Sort by specified field (id, priority, due, created)
   - Apply secondary sort (e.g., by priority then due date)
   - Handle missing values in sort fields

5. **Format Output**
   - Apply selected format (table/json/simple)
   - Include relevant columns based on task data
   - Color-code priorities and statuses (if terminal supports)
   - Display task count and summary

6. **Display Results**
   - Show filtered and sorted tasks
   - Include summary statistics
   - Suggest relevant next actions

## Examples

```bash
# List all pending tasks (default)
/list-tasks

# List completed tasks
/list-tasks --status completed

# List high-priority tasks
/list-tasks --priority high

# List tasks sorted by due date
/list-tasks --sort due

# List tasks with specific tag
/list-tasks --tag backend

# List all tasks in JSON format
/list-tasks --status all --format json
```

## Output Format

### Table Format (Default)

```
TODO Tasks (5 pending, 2 completed)
─────────────────────────────────────────────────────────────────────
ID    | Priority | Due        | Status   | Tags          | Description
─────────────────────────────────────────────────────────────────────
1001  | HIGH     | 2025-12-30 | pending  | security,auth | Implement user auth
1002  | MEDIUM   | 2025-12-28 | pending  | docs          | Write documentation
1003  | LOW      | -          | pending  | -             | Refactor code
─────────────────────────────────────────────────────────────────────

Next steps:
• Add task: /add-task <description>
• Complete: /complete-task <id>
• Edit: /edit-task <id>
```

### Simple Format

```
1001 [HIGH] Implement user authentication (due: 2025-12-30) #security #auth
1002 [MEDIUM] Write documentation (due: 2025-12-28) #docs
1003 [LOW] Refactor code

3 tasks shown
```

### JSON Format

```json
{
  "tasks": [
    {
      "id": "1001",
      "description": "Implement user authentication",
      "priority": "high",
      "due": "2025-12-30",
      "status": "pending",
      "tags": ["security", "auth"],
      "created": "2025-12-26T10:30:00Z"
    }
  ],
  "summary": {
    "total": 5,
    "pending": 3,
    "completed": 2
  }
}
```

## Error Handling

- **No tasks found**: Display helpful message suggesting to add tasks
- **Storage errors**: Display error and suggest checking file permissions
- **Invalid filters**: Warn and use defaults
- **Invalid format**: Warn and use table format

## Implementation Notes

- Support color-coding in terminal (red=high, yellow=medium, green=low)
- Handle large task lists with pagination
- Cache task list for performance
- Support regex patterns in filtering
- Consider terminal width for table formatting
