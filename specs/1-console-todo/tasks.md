# Tasks: Full-Featured Console Todo App

**Input**: Design documents from `/specs/1-console-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/console-api.md

**Tests**: No automated tests in Phase I - manual testing via console only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

**Feature Tiers**: Basic + Intermediate + Advanced (full Phase I scope)

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- Paths assume flat monorepo structure per constitution

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory at repository root
- [X] T002 Create requirements.txt with `dateparser` dependency in repository root
- [X] T003 Create .gitignore with Python patterns in repository root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task dataclass with all 11 fields (id, title, description, priority, tags, due_date, recurrence, reminder_time, completed, created_at, parent_id) in src/todo.py
- [X] T005 Implement __post_init__ method to auto-set created_at timestamp in src/todo.py
- [X] T006 Add is_overdue, is_recurring, has_reminder properties to Task class in src/todo.py
- [X] T007 Create TodoManager class with _tasks list and _next_id counter in src/todo.py
- [X] T008 Implement get_by_id(task_id: int) -> Task | None helper method in src/todo.py
- [X] T009 Create Messages class with ENGLISH and URDU dictionaries in src/utils.py
- [X] T010 Create detect_language(text: str) -> str function returning "en" or "ur" in src/utils.py
- [X] T011 Create parse_natural_date(text: str) -> datetime | None function using dateparser in src/utils.py
- [X] T012 Create confirm_action(prompt: str) -> bool function for user confirmations in src/utils.py
- [X] T013 Create format_datetime(dt: datetime) -> str function for human-readable display in src/utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Task Management (Priority: P1) 🎯 MVP

**Goal**: Users can create, view, modify, and complete basic tasks through simple console commands.

**Independent Test**: Create tasks, list them, mark complete, update, and delete - all core CRUD operations work.

### Implementation for User Story 1

- [ ] T014 [US1] Implement add() method with title validation in src/todo.py (must strip and check non-empty)
- [ ] T015 [US1] Implement list_all() method returning copy of tasks list in src/todo.py
- [ ] T016 [US1] Implement update(task_id, **kwargs) method in src/todo.py with ValueError for not found
- [ ] T017 [US1] Implement delete(task_id) method in src/todo.py with ValueError for not found
- [ ] T018 [US1] Implement mark_complete(task_id, completed=True) method in src/todo.py with ValueError for not found
- [ ] T019 [US1] Create main entry point with TodoManager instance in src/main.py
- [ ] T020 [US1] Implement show_menu() function displaying numbered options with task counts in src/main.py
- [ ] T021 [US1] Implement command loop with while True and input() in src/main.py
- [ ] T022 [US1] Implement command parser supporting numbers (1-7) and command names in src/main.py
- [ ] T023 [US1] Implement add command handler with interactive prompts in src/main.py
- [ ] T024 [US1] Implement list command handler with formatted output showing ID, title, status, created_at in src/main.py
- [ ] T025 [US1] Implement delete command handler with confirmation prompt in src/main.py
- [ ] T026 [US1] Implement update command handler with interactive prompts in src/main.py
- [ ] T027 [US1] Implement complete/uncomplete command handlers in src/main.py
- [ ] T028 [US1] Implement help command showing all available commands in src/main.py
- [ ] T029 [US1] Implement exit command with "Goodbye!" message in src/main.py
- [ ] T030 [US1] Add error handling for unknown commands, invalid IDs, empty title in src/main.py
- [ ] T031 [US1] Add success messages for all operations using Messages.get() in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can manage basic tasks

---

## Phase 4: User Story 2 - Enhanced Task Organization (Priority: P2)

**Goal**: Users can organize tasks by priority level and category tags for better management.

**Independent Test**: Create tasks with different priorities and tags, then filter by priority or tags to see relevant tasks.

### Implementation for User Story 2

- [ ] T032 [US2] Add priority parameter to add() method signature in src/todo.py
- [ ] T033 [US2] Add tags parameter to add() method signature in src/todo.py
- [ ] T034 [US2] Implement filter_by_priority(priority: str) -> list[Task] method in src/todo.py
- [ ] T035 [US2] Implement filter_by_tag(tag: str) -> list[Task] method in src/todo.py
- [ ] T036 [US2] Implement filter_by_status(completed: bool) -> list[Task] method in src/todo.py
- [ ] T037 [US2] Add priority validation ("high", "medium", "low") in add() method in src/todo.py
- [ ] T038 [US2] Add tag validation (no empty strings) in add() method in src/todo.py
- [ ] T039 [US2] Update add command handler to prompt for priority in src/main.py
- [ ] T040 [US2] Update add command handler to prompt for tags (comma-separated) in src/main.py
- [ ] T041 [US2] Update list display to show priority and tags in src/main.py
- [ ] T042 [US2] Implement filter command handler with priority/tag/status options in src/main.py
- [ ] T043 [US2] Add filter usage help text in src/main.py

**Checkpoint**: User Stories 1-2 should now work - full task management with organization

---

## Phase 5: User Story 3 - Task Discovery (Priority: P2)

**Goal**: Users can find specific tasks by searching across titles, descriptions, and tags.

**Independent Test**: Create multiple tasks, then search for a keyword and verify matching tasks appear.

### Implementation for User Story 3

- [ ] T044 [US3] Implement search(query: str) -> list[Task] method in src/todo.py
- [ ] T045 [US3] Add case-insensitive partial matching for search in src/todo.py
- [ ] T046 [US3] Search across title, description, and tags fields in src/todo.py
- [ ] T047 [US3] Implement search command handler in src/main.py
- [ ] T048 [US3] Display search results with "Found N tasks" message in src/main.py
- [ ] T049 [US3] Handle empty search results with "No tasks found" message in src/main.py

**Checkpoint**: User Stories 1-3 should now be independently functional

---

## Phase 6: User Story 4 - Time-Based Task Management (Priority: P2)

**Goal**: Users can set due dates using natural language and receive reminders before tasks are due.

**Independent Test**: Create a task with a due date like "tomorrow at 3 PM" and verify the due time is parsed correctly.

### Implementation for User Story 4

- [ ] T050 [US4] Add due_date parameter to add() method signature in src/todo.py
- [ ] T051 [US4] Implement get_due_soon(hours: int = 24) -> list[Task] method in src/todo.py
- [ ] T052 [US4] Implement get_overdue() -> list[Task] method in src/todo.py
- [ ] T053 [US4] Add reminder_time parameter to add() method in src/todo.py
- [ ] T054 [US4] Implement get_reminders() -> list[Task] method in src/todo.py
- [ ] T055 [US4] Update add command handler to prompt for due date with natural language in src/main.py
- [ ] T056 [US4] Update add command handler to prompt for reminder offset (e.g., "1 hour before") in src/main.py
- [ ] T057 [US4] Implement parse_reminder_offset(offset_text: str, due_date: datetime) -> datetime in src/utils.py
- [ ] T058 [US4] Update list display to show due_date in human-readable format in src/main.py
- [ ] T059 [US4] Display reminders on each menu refresh in src/main.py
- [ ] T060 [US4] Handle dateparser parse errors with friendly message in src/main.py

**Checkpoint**: User Stories 1-4 should now be independently functional

---

## Phase 7: User Story 5 - Recurring Task Management (Priority: P3)

**Goal**: Users can create tasks that repeat on a schedule (daily, weekly, monthly) for recurring activities.

**Independent Test**: Create a recurring task with "daily" pattern and verify it behaves as expected.

### Implementation for User Story 5

- [ ] T061 [US5] Add recurrence parameter to add() method signature in src/todo.py
- [ ] T062 [US5] Implement parse_recurrence_pattern(pattern: str) -> dict in src/utils.py
- [ ] T063 [US5] Implement calculate_next_occurrence(due_date: datetime, pattern: str) -> datetime in src/utils.py
- [ ] T064 [US5] Implement handle_recurring_completion(task: Task) -> Task | None method in src/todo.py
- [ ] T065 [US5] Update mark_complete() to call handle_recurring_completion() in src/todo.py
- [ ] T066 [US5] Update add command handler to prompt for recurrence pattern in src/main.py
- [ ] T067 [US5] Add confirmation prompt for completing recurring tasks in src/main.py
- [ ] T068 [US5] Display "New instance created for [date]" message after recurring completion in src/main.py
- [ ] T069 [US5] Update list display to show recurrence pattern in src/main.py
- [ ] T070 [US5] Handle invalid recurrence patterns with error message in src/main.py

**Checkpoint**: User Stories 1-5 should now be independently functional

---

## Phase 8: User Story 6 - Multi-Language Support (Priority: P3)

**Goal**: Users can interact with the application in their preferred language (English or Urdu).

**Independent Test**: Enter commands in Urdu and verify responses are in Urdu.

### Implementation for User Story 6

- [ ] T071 [US6] Complete Messages.URDU dictionary with all message keys in src/utils.py
- [ ] T072 [US6] Update Messages.get() to support language parameter in src/utils.py
- [ ] T073 [US6] Implement Urdu command detection in command parser in src/main.py
- [ ] T074 [US6] Create basic Urdu command parser (add, list, delete) in src/main.py
- [ ] T075 [US6] Update all success/error messages to use Messages.get() with detected language in src/main.py
- [ ] T076 [US6] Implement urdu command wrapper for Urdu input in src/main.py
- [ ] T077 [US6] Auto-detect Urdu input and respond in Urdu in src/main.py
- [ ] T078 [US6] Update help command to show Urdu translations when in Urdu mode in src/main.py

**Checkpoint**: User Stories 1-6 should now be independently functional

---

## Phase 9: User Story 7 - Sub-Task Dependencies (Priority: P3)

**Goal**: Users can create parent-child relationships between tasks where a sub-task cannot be completed until its parent is done.

**Independent Test**: Create a parent task, create a sub-task linked to it, and verify the dependency is tracked.

### Implementation for User Story 7

- [ ] T079 [US7] Add parent_id parameter to add() method signature in src/todo.py
- [ ] T080 [US7] Implement get_subtasks(parent_id: int) -> list[Task] method in src/todo.py
- [ ] T081 [US7] Implement get_parent_chain(task_id: int) -> list[Task] method in src/todo.py
- [ ] T082 [US7] Add parent validation in add() method (parent must exist) in src/todo.py
- [ ] T083 [US7] Add warning in mark_complete() if parent is incomplete for sub-task in src/todo.py
- [ ] T084 [US7] Update add command handler to prompt for parent ID in src/main.py
- [ ] T085 [US7] Update list display to show parent/child relationships with indentation in src/main.py
- [ ] T086 [US7] Display warning when attempting to complete sub-task before parent in src/main.py

**Checkpoint**: All user stories 1-7 should now be independently functional

---

## Phase 10: Additional Intermediate Features

**Purpose**: Sort functionality (required for Intermediate tier)

- [ ] T087 Implement sort_tasks(tasks: list[Task], by: str, reverse: bool = False) -> list[Task] in src/todo.py
- [ ] T088 Implement sorting by created_at, priority, title, due_date fields in src/todo.py
- [ ] T089 Add priority ordering helper (high > medium > low) in src/todo.py
- [ ] T090 Implement sort command handler in src/main.py
- [ ] T091 Add sort direction option (asc/desc) in sort command in src/main.py

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T092 [P] Create README.md with installation and usage instructions at repository root
- [ ] T093 [P] Update CLAUDE.md with full Phase I project instructions at repository root
- [ ] T094 Add welcome message "Todo Console App v1.0" on application start in src/main.py
- [ ] T095 Add "Other: update, uncomplete, urdu, help" option to menu display in src/main.py
- [ ] T096 Add option 0 for exit in menu display in src/main.py
- [ ] T097 Add color/bold formatting for priority display in src/main.py (optional UX improvement)
- [ ] T098 Add task summary footer (total/pending/completed counts) after list display in src/main.py
- [ ] T099 Validate recurrence pattern format on entry in src/main.py
- [ ] T100 Validate priority values on entry in src/main.py
- [ ] T101 Handle circular dependency detection in parent_id validation in src/todo.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-9)**: All depend on Foundational phase completion
  - User stories should proceed sequentially due to shared files
  - US1 (Basic CRUD) is the foundation for all other stories
  - US2-US7 add features incrementally
- **Intermediate Features (Phase 10)**: Depends on US1-US4 completion
- **Polish (Phase 11)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - Core CRUD functionality
- **User Story 2 (P2)**: Depends on US1 - Adds priority/tags to existing tasks
- **User Story 3 (P2)**: Depends on US1 - Search works on existing tasks
- **User Story 4 (P2)**: Depends on US1 - Adds due dates to existing tasks
- **User Story 5 (P3)**: Depends on US4 - Recurrence requires due dates
- **User Story 6 (P3)**: Can run in parallel with US2-US5 - Translates existing UI
- **User Story 7 (P3)**: Depends on US1 - Adds parent relationships

### Within Each User Story

- TodoManager methods before command handlers
- Core implementation before error handling
- Success messages before error messages
- English language before Urdu translation

### Parallel Opportunities

- T032-T033 (same file, different params) can be done together
- T092-T093 (different files) can be done in parallel
- Documentation tasks can be done alongside implementation

---

## Parallel Example: Documentation & Polish

```bash
# Launch documentation together with implementation:
Task: "Create README.md with installation and usage instructions"
Task: "Update CLAUDE.md with full Phase I project instructions"
Task: "Add welcome message and menu options"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only - Basic Level)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T013)
3. Complete Phase 3: User Story 1 - Basic CRUD (T014-T031)
4. **STOP and VALIDATE**: Test add/list/update/delete/complete independently
5. Deploy/demo if ready

### Basic + Intermediate (P1 + P2 Stories)

1. Complete MVP (User Story 1)
2. Complete Phase 4: US2 - Organization (T032-T043)
3. Complete Phase 5: US3 - Discovery (T044-T049)
4. Complete Phase 6: US4 - Time Management (T050-T060)
5. Complete Phase 10: Sort features (T087-T091)
6. **STOP and VALIDATE**: Test all Intermediate features
7. Deploy/demo if ready

### Full Featured (All User Stories - Basic + Intermediate + Advanced)

1. Complete Basic + Intermediate (Stories 1-4 + Sort)
2. Complete Phase 7: US5 - Recurring Tasks (T061-T070)
3. Complete Phase 8: US6 - Multi-language (T071-T078)
4. Complete Phase 9: US7 - Sub-tasks (T079-T086)
5. Complete Phase 11: Polish (T092-T101)
6. **VALIDATE**: All features from spec.md working
7. Final deployment/demo

### Sequential Single-Developer Strategy

1. Complete T001-T013: Setup + Foundational
2. Complete T014-T031: US1 (Basic CRUD) → MVP done!
3. Complete T032-T043: US2 (Priorities, Tags, Filter)
4. Complete T044-T049: US3 (Search)
5. Complete T050-T060: US4 (Due Dates, Reminders)
6. Complete T087-T091: Sort functionality
7. Complete T061-T070: US5 (Recurring Tasks)
8. Complete T071-T078: US6 (Multi-language)
9. Complete T079-T086: US7 (Sub-tasks)
10. Complete T092-T101: Polish

---

## Feature Coverage Summary

| Tier | User Stories | Task Range | Features |
|------|--------------|------------|----------|
| **Basic** | US1 | T014-T031 | Add, List, Update, Delete, Complete, Help, Exit |
| **Intermediate** | US2, US3, US4, Sort | T032-T091 | Priorities, Tags, Filter, Search, Due Dates, Sort |
| **Advanced** | US5, US6, US7 | T061-T086 | Recurrence, Multi-language (Urdu), Sub-tasks |

**Total Tasks**: 101
**Setup + Foundational**: 13 tasks
**Basic Features**: 18 tasks
**Intermediate Features**: 38 tasks
**Advanced Features**: 26 tasks
**Polish**: 10 tasks

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- US1 is the foundation - complete first before other stories
- No automated tests in Phase I - manual console testing only
- All code follows constitution v2.0.0: Python 3.11+, dateparser only, in-memory only
- Menu-driven interface per Principle VII (always-visible options)
- Multi-language support (English + Urdu) per Principle IV
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
