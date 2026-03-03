---
id: 2026-02-26-console-todo-plan-expanded
title: console-todo-plan-expanded
stage: plan
date: 2026-02-26
surface: cli
model: claude-opus-4-6
feature: 1-console-todo
branch: 1-console-todo
user: hackathon
command: /sp.plan
labels: [sdd, plan, full-featured, phases]
links:
  spec: specs/1-console-todo/spec.md
  plan: specs/1-console-todo/plan.md
  tasks: specs/1-console-todo/tasks.md
  ticket:
  adr:
  pr:
files:
  specs/1-console-todo/plan.md: updated (expanded to full Basic + Intermediate + Advanced)
  specs/1-console-todo/tasks.md: updated (expanded to 101 tasks)
tests:
---

## Prompt

```text
# sp.plan – Phase I: In-Memory Console Todo App (Full Basic + Intermediate + Advanced)

## 1. Project Context & Phase Goal
- Hackathon: Hackathon II – The Evolution of Todo
- This is Phase 1 (foundation phase)
- Goal: Build a single in-memory Python console Todo application that covers **Basic, Intermediate, and Advanced** levels from the beginning
- In-memory only (no database, no files, no external storage)
- All features accessible via console commands + natural language input
- Spec-Driven Development using Claude Code + Spec-Kit Plus
- Foundation for Phase II (web), Phase III (AI chatbot), etc.

[... full user input ...]
```

## Response snapshot

**Implementation Plan Updated**: Expanded from Basic-only to Full-Featured (Basic + Intermediate + Advanced)

**Phase 0: Research & Decisions**
- 9 Research Questions answered with documented decisions:
  - RQ-1: Natural Language Date Parsing → dateparser library
  - RQ-2: Command Parsing → shlex.split()
  - RQ-3: Task ID → Simple counter
  - RQ-4: Data Structure → List of dataclass Task objects
  - RQ-5: DateTime Format → ISO storage, human-readable display
  - RQ-6: Language Detection → Unicode range (Urdu U+0600-U+06FF)
  - RQ-7: Recurrence Storage → String pattern
  - RQ-8: Error Handling → Exceptions with friendly messages
  - RQ-9: Interface → Menu-driven (addresses user UX concern)

**Phase 1: Design Artifacts**
- Task Entity: 11 fields (id, title, description, priority, tags, due_date, recurrence, reminder_time, completed, created_at, parent_id)
- TodoManager: Extended with 17 methods for all feature tiers
- Messages class: Multi-language (English + Urdu)
- Console API Contract: 12 commands with menu options

**Implementation Milestones** (4):
- Milestone 1: Core Models & Logic (17 tasks)
- Milestone 2: Utilities (7 tasks)
- Milestone 3: Menu-Driven Console Interface (18 tasks)
- Milestone 4: Documentation & Structure (4 tasks)

**Constitution Re-Check**: PASS - All 8 principles satisfied

**Tasks Updated**: 101 total tasks (was 41)
- Setup + Foundational: 13 tasks
- Basic Features (US1): 18 tasks
- Intermediate Features (US2-US4 + Sort): 38 tasks
- Advanced Features (US5-US7): 26 tasks
- Polish: 10 tasks

## Outcome

- ✅ Impact: Comprehensive implementation plan covering all hackathon levels in Phase I
- 🧪 Tests: All constitution gates PASS
- 📁 Files: plan.md updated, tasks.md expanded to 101 tasks
- 🔁 Next prompts: Run `/sp.implement` to execute implementation
- 🧠 Reflection: Plan is complete, spec-driven, and ready for implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Constitution validation PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation with Milestone 1
