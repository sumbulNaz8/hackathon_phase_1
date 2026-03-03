# Data Model: In-Memory Console Todo App

**Feature**: 1-console-todo
**Date**: 2026-02-26

## Overview

This document defines the data entities for the Console Todo Application. The application uses a simple in-memory data model with a single primary entity (Task) stored in a Python list.

---

## Task Entity

### Definition

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
```

### Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `int` | Yes | (auto) | Unique identifier, auto-incrementing from 1 |
| `title` | `str` | Yes | - | Task name/title, must be non-empty |
| `description` | `str \| None` | No | `None` | Optional additional details |
| `completed` | `bool` | No | `False` | Completion status |
| `created_at` | `datetime` | No | (auto) | Creation timestamp, auto-set on creation |

### Validation Rules

1. **ID Validation**
   - Must be a positive integer (> 0)
   - Must be unique across all tasks
   - Assigned automatically by TodoManager

2. **Title Validation**
   - Must be non-empty after stripping whitespace
   - Maximum length: 200 characters (reasonable for console display)
   - May contain any printable characters

3. **Description Validation**
   - May be `None` or empty string
   - If provided, maximum length: 500 characters
   - May contain any printable characters

4. **Timestamp Validation**
   - Automatically set to current time on creation
   - Immutable after creation
   - Uses local timezone

### State Transitions

```
┌─────────────┐  mark_complete(True)   ┌─────────────┐
│  PENDING    │ ──────────────────────> │  COMPLETED  │
│ (completed  │ <────────────────────── │ (completed  │
│   = False)  │     mark_complete(False)│   = True)   │
└─────────────┘                         └─────────────┘
```

- The `mark_complete(True)` operation sets `completed = True`
- The `mark_complete(False)` operation sets `completed = False` (idempotent)
- Both directions are allowed (user can "uncomplete" a task)

---

## Storage Model

### TodoManager

The `TodoManager` class manages the in-memory task collection.

```python
class TodoManager:
    """Manages in-memory task storage and operations."""

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1
```

### Storage Structure

- **Type**: `list[Task]`
- **Ordering**: Insertion order (newest tasks at end)
- **Access**: Sequential search for ID lookup (O(n))
- **Scope**: In-memory only, lost on application exit

### Storage Operations

| Operation | Method | Time Complexity | Description |
|-----------|--------|-----------------|-------------|
| Add task | `add(title, description)` | O(1) | Append to list, increment counter |
| List all | `list_all()` | O(n) | Return copy of task list |
| Get by ID | `get_by_id(id)` | O(n) | Linear search for matching ID |
| Update | `update(id, title, description)` | O(n) | Find and modify task |
| Delete | `delete(id)` | O(n) | Find and remove from list |
| Mark status | `mark_complete(id, completed)` | O(n) | Find and update boolean |

---

## Entity Relationships

```
┌─────────────┐
│ TodoManager │
│             │
│ _tasks: []  │───┬───> Task (id=1, title="Buy groceries")
│ _next_id: 1 │   │
└─────────────┘   ├───> Task (id=2, title="Call mom")
                  │
                  ├───> Task (id=3, title="Write code")
                  │
                  └───> ...
```

- **Relationship**: One-to-many (TodoManager has many Tasks)
- **Lifecycle**: Tasks created and owned by TodoManager
- **Ownership**: TodoManager is sole owner of task objects

---

## Data Flow

### Create Task Flow

```
User input → Parser → TodoManager.add() → Task object → Append to list
                                                        ↓
                                                  Return Task with new ID
```

### List Tasks Flow

```
User input → Parser → TodoManager.list_all() → Copy of list → Format output
                                                                 ↓
                                                            Display to user
```

### Update/Delete Flow

```
User input → Parser → Validate ID → TodoManager.get_by_id() → Task found?
                                                           ↓
                                                Yes → Update/Delete → Success
                                                No  → Raise Error → Error message
```

---

## In-Memory Constraints

1. **Capacity**: Limited by available RAM (practically unlimited for typical use)
2. **Persistence**: None - all data lost on application exit (by design for Phase I)
3. **Concurrency**: Not supported - single-threaded, single-user application
4. **Transactions**: None - operations are immediate and not reversible

---

## Future Evolution Notes

For future phases, this data model can be extended with:

- **Persistence**: Add `save()`/`load()` methods using JSON or SQLite
- **Filtering**: Add methods like `filter_by_status()`, `search_by_title()`
- **Sorting**: Add `sort_by_date()`, `sort_by_title()` methods
- **Relationships**: Add tags, due dates, or user associations
- **Validation**: Add more sophisticated rules (e.g., due date must be future)
