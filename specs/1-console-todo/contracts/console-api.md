# Console API Contract

**Feature**: 1-console-todo
**Date**: 2026-02-26

## Overview

This document defines the command-line interface contract for the Console Todo Application. It specifies the exact syntax, behavior, and output format for all user-facing commands.

---

## Interface Protocol

### Communication Channel
- **Input**: Standard input (stdin) via `input()` function
- **Output**: Standard output (stdout) via `print()` function
- **Format**: Line-oriented text protocol

### Prompt Format
```
>
```
Single greater-than sign followed by space, waiting for user input.

---

## Command Specification

### General Syntax

```
<command> [<argument1>] [<argument2>] [...]
```

**Rules**:
- Command names are case-sensitive (lowercase)
- Arguments with spaces must be quoted with double quotes
- Empty arguments are not permitted
- Extra whitespace is trimmed

---

## Command Definitions

### ADD

Create a new task.

**Syntax**:
```
add "title" ["description"]
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `title` | string | Yes | Task name (non-empty) |
| `description` | string | No | Optional additional details |

**Success Response**:
```
Task added successfully (ID: <id>)
```

**Error Responses**:
| Error | Condition | Message |
|-------|-----------|---------|
| Empty title | Title is empty or whitespace only | `Error: Title cannot be empty` |
| Missing title | No title argument provided | `Error: Title is required` |

**Examples**:
```text
> add "Buy groceries"
Task added successfully (ID: 1)

> add "Call mom" "Discuss weekend plans"
Task added successfully (ID: 2)

> add ""
Error: Title cannot be empty
```

---

### LIST

Display all tasks.

**Syntax**:
```
list
```

**Arguments**: None

**Success Response (with tasks)**:
```
ID: <id>
Title: <title>
Description: <description>  # Only if description exists
Status: <pending|completed>
Created: <timestamp>

<repeat for each task>
```

**Success Response (empty)**:
```
No tasks found. Add a task with the 'add' command.
```

**Field Formats**:
| Field | Format |
|-------|--------|
| ID | Integer |
| Title | As entered (trimmed) |
| Description | As entered (trimmed), omitted if None/empty |
| Status | `pending` or `completed` |
| Created | `YYYY-MM-DD HH:MM:SS` |

**Example**:
```text
> list

ID: 1
Title: Buy groceries
Status: pending
Created: 2026-02-26 14:30:00

ID: 2
Title: Call mom
Description: Discuss weekend plans
Status: completed
Created: 2026-02-26 14:31:00
```

---

### DELETE

Remove a task by ID.

**Syntax**:
```
delete <id>
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | integer | Yes | Task identifier |

**Success Response**:
```
Task deleted successfully
```

**Error Responses**:
| Error | Condition | Message |
|-------|-----------|---------|
| Not found | ID doesn't exist | `Error: Task with ID <id> not found` |
| Invalid format | ID is not an integer | `Error: Invalid ID format` |
| Missing ID | No ID provided | `Error: ID is required` |

**Examples**:
```text
> delete 1
Task deleted successfully

> delete 99
Error: Task with ID 99 not found

> delete abc
Error: Invalid ID format
```

---

### UPDATE

Modify a task's title and/or description.

**Syntax**:
```
update <id> "new-title" ["new-description"]
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | integer | Yes | Task identifier |
| `new-title` | string | Yes | New task title |
| `new-description` | string | No | New description (replaces existing) |

**Success Response**:
```
Task updated successfully
```

**Error Responses**:
| Error | Condition | Message |
|-------|-----------|---------|
| Not found | ID doesn't exist | `Error: Task with ID <id> not found` |
| Invalid ID | ID is not an integer | `Error: Invalid ID format` |
| Empty title | New title is empty | `Error: Title cannot be empty` |
| Missing arguments | Insufficient arguments | `Error: update requires ID and new title` |

**Examples**:
```text
> update 1 "Buy fruits"
Task updated successfully

> update 1 "Buy fruits" "Apples and bananas"
Task updated successfully

> update 99 "Anything"
Error: Task with ID 99 not found
```

---

### COMPLETE

Mark a task as completed.

**Syntax**:
```
complete <id>
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | integer | Yes | Task identifier |

**Success Response**:
```
Task marked as completed
```

**Error Responses**:
| Error | Condition | Message |
|-------|-----------|---------|
| Not found | ID doesn't exist | `Error: Task with ID <id> not found` |
| Invalid format | ID is not an integer | `Error: Invalid ID format` |
| Missing ID | No ID provided | `Error: ID is required` |

**Note**: If task is already completed, operation succeeds silently (idempotent).

**Example**:
```text
> complete 1
Task marked as completed
```

---

### UNCOMPLETE

Mark a task as pending (not completed).

**Syntax**:
```
uncomplete <id>
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | integer | Yes | Task identifier |

**Success Response**:
```
Task marked as pending
```

**Error Responses**: Same as COMPLETE command.

**Note**: If task is already pending, operation succeeds silently (idempotent).

**Example**:
```text
> uncomplete 1
Task marked as pending
```

---

### HELP

Display available commands.

**Syntax**:
```
help
```

**Arguments**: None

**Response**:
```
Available commands:
  add "title" ["description"]  - Create a new task
  list                         - Show all tasks
  delete <id>                  - Remove a task
  update <id> "title" ["desc"] - Edit a task
  complete <id>                - Mark as done
  uncomplete <id>              - Mark as not done
  help                         - Show this help
  exit                         - Quit the application
```

---

### EXIT

Terminate the application.

**Syntax**:
```
exit
```

**Arguments**: None

**Response**:
```
Goodbye!
```

**Behavior**: Application exits cleanly. Any unsaved data is lost (by design).

---

## Error Handling

### Unknown Command

When an unrecognized command is entered:

```
Error: Unknown command '<command>'. Type 'help' for available commands.
```

### Parsing Errors

When command parsing fails (e.g., unclosed quotes):

```
Error: Invalid command syntax
```

---

## Quoting Rules

1. **Use double quotes** for arguments with spaces:
   ```
   add "Buy groceries"
   ```

2. **Quotes are optional** for single words:
   ```
   complete 1
   ```

3. **Escape quotes** within text with backslash:
   ```
   add "Read \"The Art of War\""
   ```

4. **Empty quoted strings** are treated as empty (may trigger validation error):
   ```
   add ""
   → Error: Title cannot be empty
   ```

---

## ID Semantics

- **Format**: Positive integer (1, 2, 3, ...)
- **Assignment**: Auto-incrementing from 1
- **Gap handling**: IDs are never reused (gaps may exist after deletion)
- **Maximum**: No practical limit (Python int)

---

## Timestamp Format

All timestamps use ISO 8601-like format:

```
YYYY-MM-DD HH:MM:SS
```

Example: `2026-02-26 14:30:00`

Timezone is local to the system running the application.
