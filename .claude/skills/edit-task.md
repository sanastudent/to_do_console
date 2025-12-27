---
description: Edit task properties including description, priority, due date, and tags
handoffs:
  - label: View Task
    agent: list-tasks
    prompt: Show task details
  - label: Complete Task
    agent: complete-task
    prompt: Mark task as complete
  - label: Delete Task
    agent: delete-task
    prompt: Delete this task
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

The text the user typed after `/edit-task` contains:
- Task ID: Required first argument
- Field updates: Optional flags for fields to modify
  - `--description "new description"`
  - `--priority <high|medium|low>`
  - `--due <date>` or `--due none` to clear
  - `--tags <tag1,tag2,...>` or `--tags none` to clear
  - `--add-tags <tag1,tag2>` to append tags
  - `--remove-tags <tag1,tag2>` to remove specific tags
- Interactive mode: `--interactive` to edit all fields

**Steps:**

1. **Parse Arguments**
   - Extract task ID from first argument
   - Parse field update flags
   - Determine edit mode (direct or interactive)
   - If no task ID: ERROR "No task ID provided"

2. **Load and Validate Task**
   - Load tasks from storage
   - Find task by ID
   - If not found: ERROR with suggestions
   - Display current task details

3. **Interactive Mode (if enabled)**
   - Display current values for each field
   - Prompt for new values (press Enter to keep current)
   - Validate each input
   - Build update object from responses

4. **Direct Edit Mode**
   - Parse update flags from arguments
   - Validate new values
   - Build update object
   - If no updates provided: switch to interactive mode

5. **Apply Updates**
   - Update specified fields
   - Preserve unchanged fields
   - Validate updated task
   - Add modification timestamp
   - Record edit history

6. **Save Changes**
   - Update task in storage
   - Handle storage errors gracefully
   - Create backup of previous state (optional)

7. **Display Results**
   - Show before/after comparison
   - Highlight changed fields
   - Display edit timestamp
   - Suggest next actions

## Examples

```bash
# Edit task description
/edit-task 1001 --description "Update user authentication system"

# Change priority
/edit-task 1001 --priority high

# Update due date
/edit-task 1001 --due 2025-12-31

# Clear due date
/edit-task 1001 --due none

# Replace all tags
/edit-task 1001 --tags security,urgent,backend

# Add tags without replacing existing
/edit-task 1001 --add-tags urgent,review

# Remove specific tags
/edit-task 1001 --remove-tags old-tag

# Edit multiple fields at once
/edit-task 1001 --description "New description" --priority high --due 2025-12-31

# Interactive mode
/edit-task 1001 --interactive
```

## Output Format

### Direct Edit Mode

```
✓ Task updated successfully!

Changes Applied:
─────────────────────────────────────────────────────────────
Field       | Before                    | After
─────────────────────────────────────────────────────────────
Description | Implement user auth       | Update user auth system
Priority    | medium                    | high
Due         | 2025-12-28               | 2025-12-31
Tags        | security                  | security, urgent, backend
─────────────────────────────────────────────────────────────

Updated:     2025-12-26 14:45:00
Task ID:     1001

Next steps:
• View task: /list-tasks
• Complete: /complete-task 1001
• Edit again: /edit-task 1001
```

### Interactive Mode

```
Editing Task: 1001 - Implement user authentication
─────────────────────────────────────────────────────────────

Current values shown in [brackets]. Press Enter to keep current value.

Description [Implement user authentication]: Update user authentication system
Priority [medium] (high/medium/low): high
Due date [2025-12-28] (YYYY-MM-DD or 'none'): 2025-12-31
Tags [security] (comma-separated or 'none'): security,urgent,backend

─────────────────────────────────────────────────────────────

Review Changes:
• Description: Implement user authentication → Update user authentication system
• Priority: medium → high
• Due date: 2025-12-28 → 2025-12-31
• Tags: security → security, urgent, backend

Save changes? (y/n): _
```

### After Interactive Save

```
✓ Task updated successfully!

Task ID:     1001
Modified:    4 fields
Updated:     2025-12-26 14:45:00

Next steps:
• View all tasks: /list-tasks
• Complete task: /complete-task 1001
```

## Error Handling

- **No task ID**: Prompt user to provide task ID
- **Invalid task ID**: Show valid task IDs
- **Task not found**: Suggest similar tasks
- **Invalid priority**: List valid options (high/medium/low)
- **Invalid date format**: Prompt for YYYY-MM-DD format
- **Storage errors**: Display error and suggest retry
- **No changes made**: Display message and exit
- **Validation errors**: Display specific field errors

## Validation Rules

1. **Description**
   - Cannot be empty
   - Max length: 500 characters
   - Strip leading/trailing whitespace

2. **Priority**
   - Must be one of: high, medium, low
   - Case-insensitive input accepted

3. **Due Date**
   - Format: YYYY-MM-DD
   - Must be present or future date
   - Special value: "none" to clear

4. **Tags**
   - Comma-separated list
   - Alphanumeric and hyphens only
   - Max 10 tags per task
   - Max 50 characters per tag
   - Special value: "none" to clear all

## Implementation Notes

- Maintain edit history for each task
- Support partial updates (only modified fields)
- Validate before saving
- Support bulk edit operations (future enhancement)
- Consider atomic updates (all or nothing)
- Add audit trail (who edited, when, what changed)
- Support undo within session
- Color-code changed fields in output
- Support editing by description pattern (fuzzy match)
- Consider field-specific validation plugins
