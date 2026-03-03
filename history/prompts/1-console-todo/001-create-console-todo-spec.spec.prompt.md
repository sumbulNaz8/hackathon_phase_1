---
id: 001
title: create-console-todo-spec
stage: spec
date: 2026-02-26
surface: agent
model: claude-opus-4-6
feature: 1-console-todo
branch: 1-console-todo
user: AG Computer
command: /sp.specify
labels: ["spec","todo-app","console"]
links:
  spec: specs/1-console-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-console-todo/spec.md
  - specs/1-console-todo/checklists/requirements.md
  - history/prompts/1-console-todo/001-create-console-todo-spec.spec.prompt.md
tests:
  - N/A (spec creation)
---

## Prompt

# sp.specify – Phase I: In-Memory Console Todo App

## Goal
Build a simple, in-memory Python console Todo application using strict Spec-Driven Development.

## Features (must implement all)
- Add task (title required, description optional)
- List all tasks (show ID, title, description, status: pending/completed)
- Delete task by ID
- Update task (title or description by ID)
- Mark task as complete by ID
- Exit command

## Technical Rules
- In-memory storage: list of dicts or class instances
- Task structure: id (auto-increment), title (str), description (str|None), completed (bool), created_at (datetime)
- Console loop: while True, input("Command: "), parse and execute
- Commands: add "title" "desc?", list, delete 5, update 5 "new title", complete 5, exit
- Error handling: invalid ID, missing title, etc.
- No external libraries except from typing import List, from datetime import datetime

## Project Structure to Generate
- specs/constitution.md (already provided)
- specs/spec.md (this file)
- specs/plan.md
- specs/tasks.md
- src/main.py (main entry point)
- src/todo.py (Task class + manager functions)
- README.md (how to run)
- CLAUDE.md (instructions)
- requirements.txt (empty or just typing)
- .gitignore (standard Python)

## Implementation Order
1. Generate src/todo.py (Task class + functions)
2. Generate src/main.py (console loop + command parser)
3. Generate README.md
4. Generate CLAUDE.md
5. Generate specs/plan.md and specs/tasks.md

Start implementation now.
Begin with src/todo.py – generate full Python file.

## Response snapshot

Created feature specification for "In-Memory Console Todo App" on branch `1-console-todo`.

**Spec Location**: `specs/1-console-todo/spec.md`

**User Stories Defined** (6 total, prioritized):
1. **P1 - Add New Task**: Capture tasks with title and optional description
2. **P1 - List All Tasks**: View all tasks with full details
3. **P2 - Mark Task Complete**: Toggle completion status by ID
4. **P2 - Delete Task**: Remove tasks permanently by ID
5. **P3 - Update Task**: Modify title or description by ID
6. **P1 - Exit Application**: Clean termination

**Functional Requirements**: 12 requirements covering create, read, update, delete, complete operations plus validation and error handling.

**Key Entity**: Task with identifier, title, description, completion status, and creation timestamp.

**Success Criteria**: 5 measurable outcomes including time-based metrics (task creation <5s, list render <1s) and usability goals.

**Quality Checklist**: All items PASSED. Specification is technology-agnostic and focused on user value.

## Outcome

- ✅ Impact: Feature specification created for Phase I console todo app
- 🧪 Tests: N/A (specification document)
- 📁 Files: specs/1-console-todo/spec.md, specs/1-console-todo/checklists/requirements.md
- 🔁 Next prompts: /sp.plan to create implementation plan
- 🧠 Reflection: Successfully transformed technical requirements (Python, console, in-memory) into user-centric specification. User stories prioritized for incremental delivery—P1 stories (Add, List, Exit) form a minimal viable product.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Quality checklist PASSED all 17 items
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
