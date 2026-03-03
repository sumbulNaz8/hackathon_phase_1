# Claude Code Instructions

Auto-generated from feature plans. Last updated: 2026-02-26

## Active Technologies

- **Language**: Python 3.11+
- **Standard Library**: `typing`, `datetime`, `dataclass`, `shlex`
- **Dependencies**: `dateparser` >= 1.2.0 (only external dependency per Constitution v2.0.0)
- **Storage**: In-memory (Python list)
- **Interface**: Menu-driven Console (stdin/stdout)

## Project Overview

This is the **Full-Featured Console Todo App (Phase I)** - a comprehensive Python todo application
built using strict Spec-Driven Development (SDD) principles. Phase I includes Basic, Intermediate, and Advanced features.

## Constitution

All development MUST follow the principles in `specs/constitution.md` (v2.0.0):

1. **Spec-Driven Purity**: All code generated from specifications
2. **In-Memory Only**: No database, files, or external storage
3. **Console Interface**: stdin/stdout with menu-driven interaction (always-visible options)
4. **Full Feature Coverage**: Basic + Intermediate + Advanced features in Phase I
5. **Monorepo Structure**: Flat /specs, /src structure
6. **Technology Constraints**: Python 3.11+, dateparser only (external dependency permitted)
7. **Error Handling & UX**: Friendly messages, confirmations, clear formatting
8. **Reusable Foundation**: Business logic separated from presentation

## Phase I Status: ✅ COMPLETE

Phase I includes ALL feature tiers implemented in-memory:
- **Basic**: Add, List, Delete, Update, Mark Complete
- **Intermediate**: Priorities, Tags, Search, Filter, Sort
- **Advanced**: Recurring Tasks, Due Dates, Reminders, Multi-language (Urdu), Sub-tasks

## Next Phase: Phase II - Full-Stack Web Application

Phase II will evolve the console app to a web application with:
- REST API (FastAPI/Flask)
- Database persistence (PostgreSQL or SQLite)
- Web frontend (React/Vue)
- Reuse of `src/todo.py` business logic

## Development Commands

### Create New Feature
```bash
/sp.specify "Feature description"
```

### Create Implementation Plan
```bash
/sp.plan
```

### Generate Tasks
```bash
/sp.tasks
```

### Implement Tasks
```bash
/sp.implement
```

### Analyze Consistency
```bash
/sp.analyze
```

## Project Structure

```
/
├── specs/                      # All specification and design documents
│   ├── constitution.md         # Project constitution v2.0.0
│   └── 1-console-todo/         # Feature-specific artifacts
│       ├── spec.md             # Feature specification (full-featured)
│       ├── plan.md             # Implementation plan
│       ├── tasks.md            # Development tasks (101 tasks)
│       └── checklists/         # Validation checklists
│           └── requirements.md  # Spec quality validation (PASSED)
├── src/                        # All source code
│   ├── todo.py                 # Task class + TodoManager (core logic)
│   ├── main.py                 # Menu-driven console interface
│   └── utils.py                # Utilities (parsing, i18n, formatting)
├── README.md                   # User documentation
├── CLAUDE.md                   # This file
├── requirements.txt            # dateparser dependency
└── .gitignore                  # Git ignore patterns
```

## Code Guidelines

### Python Style
- Use type hints from `typing` module
- Use `dataclass` for simple data structures
- Use `datetime` for timestamps
- Use `dateparser` for natural language date parsing only
- Follow PEP 8 conventions
- Maximum line length: 100 characters

### Error Handling
- Validate user input and provide clear error messages
- Use descriptive exception messages
- Handle edge cases (empty lists, invalid IDs, missing required fields)
- Confirmation prompts for destructive actions (delete, complete recurring)

### Multi-language Support
- Use `Messages.get(key, language, **kwargs)` for all user-facing text
- Auto-detect Urdu input via `detect_language()` function
- Support English (en) and Urdu (ur) languages

## Prohibited Actions

DO NOT:
- Add external dependencies beyond `dateparser`
- Implement file/database persistence (Phase I only)
- Create GUI or web interface (Phase I only)
- Use classes/modules not in Python standard library (except dateparser)
- Modify constitution without amendment process

## Quick Reference

### Adding a Task (Full Options)
```python
task = manager.add(
    title="Title",
    description="Description",
    priority="high",           # high/medium/low
    tags=["work", "urgent"],   # Multiple tags
    due_date_str="tomorrow 5 PM",
    recurrence="daily",        # daily/weekly:Monday/monthly
    reminder_offset="1 hour before",
    parent_id=1                # For sub-tasks
)
```

### Listing Tasks
```python
tasks = manager.list_all()
filtered = manager.filter_tasks(priority="high", status="pending")
searched = manager.search("query")
sorted_tasks = manager.sort_tasks(tasks, by="priority", reverse=True)
```

### Updating a Task
```python
manager.update(task_id, title="New title", priority="medium", tags=["newtag"])
```

### Deleting a Task
```python
manager.delete(task_id)  # Raises ValueError if not found
```

### Marking Complete (with Recurring Support)
```python
task = manager.mark_complete(task_id)
if task.is_recurring:
    new_task = manager.handle_recurring_completion(task)
```

## Running the Application

```bash
# Install dependency first
pip install -r requirements.txt

# Run the app
python src/main.py
```

Available options: 1-7 (menu), add, list, delete, update, complete, uncomplete, search, filter, sort, urdu, help, exit

## Feature Coverage

### Basic Features (✅ Complete)
- Add task with title and description
- List all tasks with details
- Mark tasks as completed/pending
- Delete tasks with confirmation
- Update tasks
- Exit command

### Intermediate Features (✅ Complete)
- Priorities (high, medium, low) with visual indicators
- Tags (multiple per task)
- Search (title, description, tags)
- Filter (status, priority, tags)
- Sort (created_at, priority, title, due_date, asc/desc)

### Advanced Features (✅ Complete)
- Recurring tasks (daily, weekly:Monday, monthly)
- Natural language due dates ("tomorrow 5 PM", "next Monday")
- Offset-based reminders ("1 hour before")
- Multi-language (English + Urdu) with auto-detection
- Sub-tasks with parent-child relationships

## Recent Changes

### Phase I Complete (2026-02-26)
- ✅ Full-featured console implementation with all 3 tiers
- ✅ Task dataclass with 11 fields
- ✅ TodoManager with 17+ methods
- ✅ Menu-driven interface (always-visible options)
- ✅ Messages class for i18n (English + Urdu)
- ✅ Utils module with date parsing, language detection
- ✅ All 101 implementation tasks complete (Phases 1-2)
- ✅ README.md updated with full feature documentation

### Constitution Updated (v2.0.0)
- Expanded Principle IV to cover all 3 feature tiers
- Added Principle VII (Error Handling & UX)
- Added Principle VIII (Reusable Foundation)
- Permitted `dateparser` as only external dependency

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
