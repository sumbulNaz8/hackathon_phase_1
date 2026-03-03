---
id: 2026-02-26-console-todo-plan
title: console-todo-plan
stage: plan
date: 2026-02-26
surface: cli
model: claude-opus-4-6
feature: 1-console-todo
branch: 1-console-todo
user: hackathon
command: /sp.plan
labels: [sdd, planning, python, console]
links:
  spec: specs/1-console-todo/spec.md
  ticket:
  adr:
  pr:
files:
  specs/1-console-todo/plan.md: created
  specs/1-console-todo/research.md: created
  specs/1-console-todo/data-model.md: created
  specs/1-console-todo/quickstart.md: created
  specs/1-console-todo/contracts/console-api.md: created
  CLAUDE.md: updated
tests:
---

## Prompt

```text
# sp.plan – Phase I: In-Memory Console Todo Application

## 1. Project Context & Goal
- Hackathon: Hackathon II – The Evolution of Todo
- This is Phase 1 (starting point)
- Objective: Build a simple, in-memory Python console Todo app using strict Spec-Driven Development
- No database, no external files — pure in-memory storage
- Foundation for all future phases (Phase II full-stack, Phase III AI chatbot, etc.)

## 2. Must-Have Features (Basic Level Todo)
1. Add task (title required, description optional)
2. List / View all tasks (show ID, title, description, status: pending/completed)
3. Delete task by ID
4. Update task title or description by ID
5. Mark task as complete by ID
6. Exit command

## 3. Technical Constraints
- In-memory only: use list of dicts or custom Task class
- Task structure: id (int auto-increment), title (str), description (str|None), completed (bool), created_at (datetime)
- Console loop: while True → input("Command: ") → parse → execute
- Commands examples:
  - add "Buy groceries" "Milk and bread"
  - list
  - delete 3
  - update 5 "Buy fruits"
  - complete 2
  - exit
- Error handling: invalid ID, missing title, wrong command
- No external libraries except typing and datetime

## 4. Project Structure to Create
- specs/constitution.md
- specs/spec.md
- specs/plan.md (this file)
- specs/tasks.md
- src/main.py (console loop + parser)
- src/todo.py (Task class + manager functions)
- README.md (how to run)
- CLAUDE.md (instructions for future phases)
- requirements.txt (empty or minimal)
- .gitignore (standard Python ignore)

## 5. Implementation Order / Milestones
Milestone 1 – Core Models & Logic (Day 1)
- Task class + in-memory manager functions

Milestone 2 – Console Interface & Commands (Day 1–2)
- Main loop, command parser, all CRUD operations

Milestone 3 – Documentation & Structure (Day 2)
- README, CLAUDE.md, specs files

## 6. Non-Negotiables
- 100% spec-driven — Claude Code generates every file
- No pip install except typing and datetime
- Clean, readable code with comments
- Friendly user messages (e.g. "Task added successfully!")

## 7. Next Immediate Action for Claude Code
Read this sp.plan carefully.

Start with Milestone 1:
- Generate src/todo.py (Task class + in-memory functions: add, list, delete, update, complete)

Then ask: "Implement Milestone 1 according to sp.plan"
```

## Response snapshot

Successfully executed Phase 0 (Research) and Phase 1 (Design & Contracts) of the implementation planning workflow:

**Phase 0 - Research** (research.md):
- RQ-1: Command parsing using `shlex.split()` for quoted string handling
- RQ-2: Simple counter starting at 1 for task ID generation
- RQ-3: List of `@dataclass` Task objects for storage
- RQ-4: ISO 8601 format for internal, human-readable for display
- RQ-5: Exception-based error handling with friendly messages

**Phase 1 - Design Artifacts**:
- data-model.md: Task entity definition, TodoManager class, state transitions
- contracts/console-api.md: Complete CLI specification for all 8 commands
- quickstart.md: User guide with examples and command reference
- plan.md: Full implementation plan with 3 milestones

**Constitution Check**: All 6 principles satisfied - no violations.

## Outcome

- ✅ Impact: Generated complete plan artifacts for Phase I console todo app
- 🧪 Tests: N/A (planning phase only)
- 📁 Files: Created 5 design documents, updated CLAUDE.md
- 🔁 Next prompts: Run `/sp.tasks` to generate implementation tasks
- 🧠 Reflection: Plan successfully bridges user requirements to actionable implementation steps

## Evaluation notes (flywheel)

- Failure modes observed: PowerShell scripts not available in WSL environment - manually executed workflow
- Graders run and results (PASS/FAIL): Constitution check PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): None - planning phase complete
