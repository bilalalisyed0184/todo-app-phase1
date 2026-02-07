---
description: "Task list for Todo In-Memory Python Console App implementation"
---

# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with basic directory structure
- [x] T003 [P] Create src/ directory with models.py, utils.py, storage.py, main.py
- [x] T004 [P] Create src/services/ directory with task_service.py
- [x] T005 Create data/ directory with tasks.json file
- [x] T006 Create tests/ directory structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T007 Create Task class in src/models.py with all required fields (id, title, description, completed, priority, category, due_date, recurring)
- [x] T008 [P] Implement Task validation methods in src/models.py (title required, priority validation, recurring validation, date validation)
- [x] T009 Create TaskService class in src/services/task_service.py with basic structure
- [x] T010 Implement storage service in src/storage.py for JSON file operations
- [x] T011 Create utility functions in src/utils.py for date/time handling and input validation
- [x] T012 Implement basic console interface functions in src/main.py
- [x] T013 Setup error handling and crash prevention mechanisms

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Core functionality to add new tasks and view all existing tasks to keep track of what needs to be done

**Independent Test**: Can be fully tested by adding several tasks with different properties and then viewing the list to confirm all tasks appear as expected.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T014 [P] [US1] Unit test for Task creation with required and optional fields in tests/test_models.py
- [x] T015 [P] [US1] Contract test for task creation functionality in src/services/task_service.py in tests/test_task_service.py

### Implementation for User Story 1

- [x] T016 [P] [US1] Implement create_task method in src/services/task_service.py with validation
- [x] T017 [P] [US1] Implement get_all_tasks method in src/services/task_service.py
- [x] T018 [US1] Implement get_task_by_id method in src/services/task_service.py
- [x] T019 [US1] Create console functions for adding tasks in src/main.py
- [x] T020 [US1] Create console functions for viewing tasks in src/main.py
- [x] T021 [US1] Integrate task creation with validation in src/models.py
- [x] T022 [US1] Add input validation for task creation in src/utils.py
- [x] T023 [US1] Add friendly message for when no tasks exist in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Allow users to modify or remove existing tasks when their requirements change or when tasks are no longer needed

**Independent Test**: Can be tested by adding a task, updating its properties, and verifying the changes persist; similarly, deleting a task and confirming it no longer appears in the list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US2] Contract test for task update functionality in src/services/task_service.py in tests/test_task_service.py
- [x] T025 [P] [US2] Contract test for task deletion functionality in src/services/task_service.py in tests/test_task_service.py

### Implementation for User Story 2

- [x] T026 [P] [US2] Implement update_task method in src/services/task_service.py
- [x] T027 [P] [US2] Implement delete_task method in src/services/task_service.py with confirmation
- [x] T028 [US2] Create console functions for updating tasks in src/main.py
- [x] T029 [US2] Create console functions for deleting tasks with confirmation in src/main.py
- [x] T030 [US2] Add validation for task updates in src/models.py
- [x] T031 [US2] Integrate with User Story 1 components (task retrieval)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Tasks Complete and Manage Status (Priority: P3)

**Goal**: Allow users to track their progress by marking tasks as complete and toggling their status as needed

**Independent Test**: Can be tested by adding a task, marking it complete, confirming the status changes, and optionally toggling it back to incomplete.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T032 [P] [US3] Contract test for toggle completion functionality in src/services/task_service.py in tests/test_task_service.py

### Implementation for User Story 3

- [x] T033 [P] [US3] Implement toggle_completion method in src/services/task_service.py
- [x] T034 [US3] Create console functions for toggling task completion in src/main.py
- [x] T035 [US3] Add status indicators (✔/❌) in task display in src/main.py
- [x] T036 [US3] Integrate with User Story 1 components (task retrieval and display)

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Search, Filter and Sort Functionality

**Goal**: Enable users to find specific tasks and organize them according to their needs

- [x] T037 [P] Implement search_tasks method in src/services/task_service.py
- [x] T038 [P] Implement filter_tasks method in src/services/task_service.py
- [x] T039 Implement sort_tasks method in src/services/task_service.py
- [x] T040 Create console functions for search/filter in src/main.py
- [x] T041 Create console functions for sort in src/main.py

---
## Phase 7: Advanced Features (Due Dates, Recurring, Reminders)

**Goal**: Implement due dates, recurring tasks, and reminder functionality

- [x] T042 [P] Enhance Task model with recurring task logic in src/models.py
- [x] T043 [P] Implement recurring task handling in src/services/task_service.py
- [x] T044 Add due date validation in src/utils.py
- [x] T045 Implement reminder functionality in src/main.py
- [x] T046 Add recurring task scheduling logic in src/services/task_service.py

---
## Phase 8: Menu and UI Integration

**Goal**: Implement the unified menu with all required options

- [x] T047 Implement unified menu in src/main.py with all required options
- [x] T048 Add menu navigation and input validation in src/main.py
- [x] T049 Create user-friendly menu display in src/main.py
- [x] T050 Implement error handling for invalid menu inputs in src/main.py

---
## Phase 9: Data Persistence Integration

**Goal**: Ensure all operations are properly persisted to JSON file

- [x] T051 [P] Enhance storage service with auto-save functionality in src/storage.py
- [x] T052 [P] Implement auto-load on app start in src/main.py
- [x] T053 Add save after every change functionality in src/services/task_service.py
- [x] T054 Test data persistence across application restarts

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T055 [P] Documentation updates in README.md
- [x] T056 Code cleanup and refactoring
- [x] T057 [P] Additional unit tests (if requested) in tests/
- [x] T058 Security hardening and input sanitization
- [x] T059 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Advanced Features (Phase 6+)**: Depends on core user stories being complete
- **Polish (Final Phase)**: Depends on all desired features being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation with required and optional fields in tests/test_models.py"
Task: "Contract test for task creation functionality in src/services/task_service.py in tests/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Implement create_task method in src/services/task_service.py with validation"
Task: "Implement get_all_tasks method in src/services/task_service.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence