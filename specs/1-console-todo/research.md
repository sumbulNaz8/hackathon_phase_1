# Research: In-Memory Console Todo App

**Feature**: 1-console-todo
**Date**: 2026-02-26

## Overview

This document consolidates research findings for technical decisions in the Console Todo Application. All research questions stem from the implementation plan (plan.md) and address unknowns marked as "NEEDS CLARIFICATION".

---

## RQ-1: Command Parsing Strategy

### Decision
Use `shlex.split()` from Python standard library

### Rationale
- Handles quoted strings correctly: `add "Buy groceries" "Milk and bread"` → `['add', 'Buy groceries', 'Milk and bread']`
- Built into standard library (no external dependency - Constitution VI compliant)
- Handles escaping and edge cases automatically (quotes within quotes, backslashes)
- Shell-like behavior is familiar to users

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Manual string splitting with regex | Full control | Error-prone, doesn't handle edge cases well | shlex is more robust |
| `argparse` module | Standard library, feature-rich | Overkill for simple syntax, adds complexity | Command syntax is too simple |

### Code Example
```python
import shlex

def parse_command(input_str: str) -> list[str]:
    """Parse command line into tokens, handling quoted strings."""
    try:
        return shlex.split(input_str)
    except ValueError as e:
        raise ValueError(f"Invalid command syntax: {e}")
```

---

## RQ-2: Task ID Generation

### Decision
Simple integer counter starting at 1

### Rationale
- User-friendly: small integers easy to type and remember
- Sequential IDs reflect task creation order naturally
- No external dependencies required (Constitution VI compliant)
- O(1) generation, no collision risk

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| UUID v4 | Guaranteed unique | Hard to remember, difficult to type in console | Poor UX for CLI |
| Timestamp-based | Sortable by creation time | Not guaranteed unique in rapid execution, harder to read | Collision risk, readability |

### Code Example
```python
class TodoManager:
    def __init__(self):
        self._next_id: int = 1

    def add(self, title: str, description: str | None = None) -> Task:
        task = Task(id=self._next_id, title=title, description=description)
        self._next_id += 1
        return task
```

---

## RQ-3: Task Data Structure

### Decision
List of `@dataclass` Task objects

### Rationale
- Type hints provide better code clarity and IDE support
- `@dataclass` reduces boilerplate (auto-generated `__init__`, `__repr__`, etc.)
- List preserves creation order (natural display order)
- Easy to iterate and display
- Zero external dependencies (Constitution VI compliant)

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| List of dicts | Simple, flexible | No type safety, no IDE autocomplete | Less maintainable |
| Dict mapping ID to Task | O(1) lookup by ID | Loses order, requires sorting for display | Order preservation important |

### Code Example
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    description: str | None = None
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

class TodoManager:
    def __init__(self):
        self._tasks: list[Task] = []
```

---

## RQ-4: DateTime Format

### Decision
ISO 8601 format for internal representation, human-readable for display

### Rationale
- ISO 8601 (`2026-02-26T14:30:00`) is standard, sortable, unambiguous
- Human-readable format (`Feb 26, 2026 2:30 PM`) improves UX
- No external date libraries needed (Constitution VI compliant)
- `datetime.strftime()` provides all necessary formatting

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| ISO only | Standard, sortable | Not user-friendly for display | Poor UX |
| Unix timestamp | Compact, numeric | Not human-readable | Poor UX |
| Relative time ("2 hours ago") | Very readable | Complex logic, external lib often needed | Unnecessary complexity |

### Code Example
```python
from datetime import datetime

def format_timestamp(dt: datetime) -> str:
    """Format datetime for user display."""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

# Usage:
# created: 2026-02-26 14:30:00
```

---

## RQ-5: Error Handling Strategy

### Decision
Exceptions for errors, caught in main loop and displayed as friendly messages

### Rationale
- Pythonic and idiomatic
- Clear separation: business logic raises exceptions, UI layer handles them
- Main loop can catch all exceptions uniformly
- Allows detailed error messages without cluttering business logic

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|-------------|------|------|------------------|
| Return None + error messages | Explicit | Requires checking return values everywhere | More boilerplate |
| Result type (Ok/Err) | Functional pattern | Not Pythonic, requires custom class | Unidiomatic |

### Code Example
```python
# Business logic
class TaskNotFoundError(Exception):
    pass

def get_by_id(self, task_id: int) -> Task:
    for task in self._tasks:
        if task.id == task_id:
            return task
    raise TaskNotFoundError(f"Task with ID {task_id} not found")

# UI layer
try:
    manager.delete(task_id)
    print("Task deleted successfully")
except TaskNotFoundError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

---

## Technology Stack Summary

| Component | Technology | Constitution Compliant |
|-----------|-----------|------------------------|
| Language | Python 3.11+ | ✓ (Principle VI) |
| Data structures | `list`, `dataclass` | ✓ (Principle VI - standard library) |
| Timestamps | `datetime.datetime` | ✓ (Principle VI - standard library) |
| Type hints | `typing` module | ✓ (Principle VI - standard library) |
| CLI parsing | `shlex.split()` | ✓ (Principle VI - standard library) |
| Storage | In-memory list | ✓ (Principle II) |
| Interface | stdin/stdout | ✓ (Principle III) |

**All decisions respect the constitution principles. No violations.**
