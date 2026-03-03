# Quickstart Guide: In-Memory Console Todo App

**Feature**: 1-console-todo
**Date**: 2026-02-26

## Overview

The Console Todo App is a simple command-line application for managing tasks. All data is stored in memory and lost when you exit the application.

---

## Installation

No installation required. Ensure you have Python 3.11 or later installed.

```bash
python --version  # Should be 3.11+
```

---

## Running the Application

```bash
python src/main.py
```

You'll see the welcome prompt:

```
Todo Console App v1.0
Type 'help' for available commands

>
```

---

## Quick Tutorial

### 1. Add Your First Task

```
> add "Buy groceries"
Task added successfully (ID: 1)
```

### 2. Add a Task with Description

```
> add "Call mom" "Discuss weekend plans"
Task added successfully (ID: 2)
```

### 3. List All Tasks

```
> list

ID: 1
Title: Buy groceries
Status: pending
Created: 2026-02-26 14:30:00

ID: 2
Title: Call mom
Description: Discuss weekend plans
Status: pending
Created: 2026-02-26 14:31:00
```

### 4. Mark a Task Complete

```
> complete 1
Task marked as completed
```

### 5. Update a Task

```
> update 2 "Call mom tonight"
Task updated successfully
```

### 6. Delete a Task

```
> delete 2
Task deleted successfully
```

### 7. Exit the Application

```
> exit
Goodbye!
```

---

## Command Reference

| Command | Syntax | Description |
|---------|--------|-------------|
| `add` | `add "title" ["description"]` | Create a new task |
| `list` | `list` | Display all tasks |
| `delete` | `delete <id>` | Remove a task |
| `update` | `update <id> "new-title" ["new-desc"]` | Edit task details |
| `complete` | `complete <id>` | Mark as done |
| `uncomplete` | `uncomplete <id>` | Mark as not done |
| `help` | `help` | Show available commands |
| `exit` | `exit` | Quit the application |

---

## Tips

- **Use quotes** for titles and descriptions with spaces: `add "Buy milk"`
- **Titles are required** - don't forget them!
- **Descriptions are optional** - you can skip them
- **Use task IDs** for delete, update, and complete commands
- **Type `list`** anytime to see your task IDs
- **Data is lost** when you exit - this is intentional for Phase I

---

## Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `Title cannot be empty` | You forgot the title | Use: `add "My task"` |
| `Invalid ID format` | ID is not a number | Use: `delete 3` (not `delete three`) |
| `Task with ID X not found` | ID doesn't exist | Use `list` to see valid IDs |
| `Unknown command` | Typo in command name | Check spelling or type `help` |

---

## Example Session

```text
$ python src/main.py
Todo Console App v1.0
Type 'help' for available commands

> add "Write Python code"
Task added successfully (ID: 1)

> add "Test the app" "Make sure all commands work"
Task added successfully (ID: 2)

> list

ID: 1
Title: Write Python code
Status: pending
Created: 2026-02-26 10:00:00

ID: 2
Title: Test the app
Description: Make sure all commands work
Status: pending
Created: 2026-02-26 10:01:00

> complete 1
Task marked as completed

> list

ID: 1
Title: Write Python code
Status: completed
Created: 2026-02-26 10:00:00

ID: 2
Title: Test the app
Description: Make sure all commands work
Status: pending
Created: 2026-02-26 10:01:00

> exit
Goodbye!
```
