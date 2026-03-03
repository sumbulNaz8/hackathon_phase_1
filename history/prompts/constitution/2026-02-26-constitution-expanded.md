---
id: 2026-02-26-constitution-expanded
title: constitution-expanded
stage: constitution
date: 2026-02-26
surface: cli
model: claude-opus-4-6
feature: evolution-of-todo
branch: 1-console-todo
user: hackathon
command: /sp.constitution
labels: [sdd, constitution, phase-i]
links:
  spec: specs/constitution.md
  plan:
  ticket:
  adr:
  pr:
files:
  .specify/memory/constitution.md: updated (1.0.0 → 2.0.0)
  specs/constitution.md: updated (sync)
tests:
---

## Prompt

```text
# Constitution for Phase I: In-Memory Console Todo App (with Intermediate & Advanced Features)

## Preamble
We the architects of the Evolution of Todo project, in order to create a strong foundation for the entire 5-phase hackathon, establish this Constitution for Phase I. This Constitution covers Basic, Intermediate, and Advanced Todo features within the Phase I in-memory console app to accelerate progress and demonstrate early mastery of spec-driven development.

## Core Principles
1. **Spec-Driven Purity**: No manual code writing. All code must be generated exclusively by Claude Code based on this Constitution and related Specs.
2. **In-Memory Only**: No database, files, or external storage. All tasks stored in Python lists/dicts or class instances.
3. **Console Interface**: Simple input loop for all commands (basic + intermediate + advanced).
4. **Full Feature Coverage in Phase I**:
   - Basic: Add, List/View, Delete, Update, Mark Complete
   - Intermediate: Priorities (high/medium/low), Tags (multiple), Search (title/desc/tags), Filter (status/priority/tags), Sort (created_at/due_date/priority/title)
   - Advanced: Recurring Tasks (daily/weekly/monthly), Due Dates (natural language), Reminders (offset parsing), Smart Confirmation for destructive actions, Multi-language detection (English + Urdu)
5. **Technology Fidelity**: Python 3.11+, only standard libraries + typing, datetime, dateparser (for natural date parsing)
6. **Monorepo Structure**: /specs (constitution.md, spec.md, plan.md, tasks.md), /src (main.py, todo.py), README.md, CLAUDE.md
7. **Error Handling & UX**: Friendly messages, confirmations (e.g., "Are you sure to delete?"), clear formatting
8. **Reusable Foundation**: Code structured for easy evolution to Phase II (web) and Phase III (AI chatbot)
[... full constitution ...]
```

## Response snapshot

**Constitution Updated**: Version 1.0.0 → 2.0.0 (MAJOR bump)

**Changes Made**:
1. Principle IV expanded from "Basic Todo Features Only" → "Full Feature Coverage"
   - Now includes Basic + Intermediate + Advanced features
   - Added: Priorities, Tags, Search, Filter, Sort
   - Added: Recurring Tasks, Due Dates, Reminders, Smart Confirmation, Multi-language

2. Principle VI expanded to allow `dateparser` library for natural language date parsing

3. New Principle VII: Error Handling & UX
   - Clear error messages with actionable guidance
   - Confirmation prompts for destructive actions
   - Always-visible menu options

4. New Principle VIII: Reusable Foundation
   - Business logic separated from presentation
   - Extensible data model for future phases

5. New Phase I Success Criteria section defining 6 completion requirements

**Files Updated**:
- `.specify/memory/constitution.md` (with sync impact report)
- `specs/constitution.md` (main copy)

## Outcome

- ✅ Impact: Constitution now supports full-featured Phase I implementation
- 🧪 Tests: N/A (constitution update)
- 📁 Files: 2 files updated
- 🔁 Next prompts: Run `/sp.specify` to create updated spec, `/sp.plan` for new implementation plan
- 🧠 Reflection: MAJOR version bump reflects significant scope expansion

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Constitution validation PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement intermediate features (priority, tags, search)
