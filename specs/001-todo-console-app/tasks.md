# Tasks: Todo Console Application (Phase 1)

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (✅), spec.md (✅), research.md (✅), data-model.md (✅), contracts/ (✅)

**Tests**: Tests are included per Constitution Principle III (TDD workflow) - write tests FIRST, ensure they FAIL, then implement.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)
- All Python files in `src/todo_app.py` (single-file implementation for Phase 1)
- Tests split across `tests/test_task_model.py`, `tests/test_storage.py`, `tests/test_service.py`, `tests/test_cli.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure per plan.md

- [ ] T001 Create project directory structure (src/, tests/, specs/)
- [ ] T002 [P] Create requirements.txt (empty - standard library only per FR-013)
- [ ] T003 [P] Create .gitignore for Python artifacts (\_\_pycache\_\_, \*.pyc, .pytest_cache)
- [ ] T004 [P] Create README.md with project overview and Phase 1 scope
- [ ] T005 [P] Create src/\_\_init\_\_.py (empty package marker)
- [ ] T006 [P] Create tests/\_\_init\_\_.py (empty package marker)

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Task model that ALL user stories depend on - MUST complete before any user story work

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Tests for Task Model (TDD - Write First)

- [ ] T007 [P] Create tests/test_task_model.py with test class structure
- [ ] T008 [P] Write test\_task\_creation\_with\_valid\_data in tests/test_task_model.py (RED)
- [ ] T009 [P] Write test\_task\_description\_validation\_empty in tests/test_task_model.py (RED)
- [ ] T010 [P] Write test\_task\_description\_validation\_too\_long in tests/test_task_model.py (RED)
- [ ] T011 [P] Write test\_task\_status\_validation in tests/test_task_model.py (RED)
- [ ] T012 [P] Write test\_task\_completed\_timestamp\_consistency in tests/test_task_model.py (RED)

### Implementation for Task Model

- [ ] T013 Implement Task dataclass in src/todo_app.py with all fields (id, description, status, created, completed)
- [ ] T014 Add validation helper functions in src/todo_app.py (validate_description, validate_status)
- [ ] T015 Run test_task_model.py tests and verify all pass (GREEN)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks and see them in a list - foundational workflow for minimal viable product

**Independent Test**: Add a single task via console, view the task list, verify task appears with ID, description, and status

### Tests for User Story 1 (TDD - Write First)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [P] [US1] Create tests/test_storage.py with InMemoryTaskStorage test class
- [ ] T017 [P] [US1] Write test\_storage\_add\_task in tests/test_storage.py (RED)
- [ ] T018 [P] [US1] Write test\_storage\_get\_task in tests/test_storage.py (RED)
- [ ] T019 [P] [US1] Write test\_storage\_list\_all\_tasks in tests/test_storage.py (RED)
- [ ] T020 [P] [US1] Write test\_storage\_get\_next\_id in tests/test_storage.py (RED)
- [ ] T021 [P] [US1] Create tests/test_service.py with TaskService test class
- [ ] T022 [P] [US1] Write test\_service\_create\_task\_success in tests/test_service.py (RED)
- [ ] T023 [P] [US1] Write test\_service\_create\_task\_empty\_description in tests/test_service.py (RED)
- [ ] T024 [P] [US1] Write test\_service\_create\_task\_too\_long in tests/test_service.py (RED)
- [ ] T025 [P] [US1] Write test\_service\_list\_tasks in tests/test_service.py (RED)
- [ ] T026 [P] [US1] Create tests/test_cli.py with TodoCLI test class
- [ ] T027 [P] [US1] Write test\_cli\_handle\_add\_success in tests/test_cli.py (RED)
- [ ] T028 [P] [US1] Write test\_cli\_handle\_view\_with\_tasks in tests/test_cli.py (RED)
- [ ] T029 [P] [US1] Write test\_cli\_handle\_view\_empty in tests/test_cli.py (RED)

### Implementation for User Story 1

- [ ] T030 [US1] Implement InMemoryTaskStorage class in src/todo_app.py (add, get, list_all, get_next_id methods)
- [ ] T031 [US1] Implement TaskService class in src/todo_app.py (create_task, list_tasks methods)
- [ ] T032 [US1] Implement TodoCLI class skeleton in src/todo_app.py (\_\_init\_\_, run, display_menu methods)
- [ ] T033 [US1] Implement TodoCLI.handle_add method in src/todo_app.py
- [ ] T034 [US1] Implement TodoCLI.handle_view method in src/todo_app.py
- [ ] T035 [US1] Add menu loop logic to TodoCLI.run method in src/todo_app.py (dispatch to add/view/exit)
- [ ] T036 [US1] Add main entry point (if \_\_name\_\_ == "\_\_main\_\_") in src/todo_app.py
- [ ] T037 [US1] Run all User Story 1 tests and verify they pass (GREEN)
- [ ] T038 [US1] Manual integration test: Run app, add task, view task, verify output

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add and view tasks. This is the MVP!

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Users can mark tasks as completed to track progress

**Independent Test**: Add a task, mark it complete, view the list and verify status changed to "completed" with timestamp

### Tests for User Story 2 (TDD - Write First)

- [ ] T039 [P] [US2] Write test\_storage\_update\_task in tests/test_storage.py (RED)
- [ ] T040 [P] [US2] Write test\_service\_get\_task in tests/test_service.py (RED)
- [ ] T041 [P] [US2] Write test\_service\_mark\_complete\_success in tests/test_service.py (RED)
- [ ] T042 [P] [US2] Write test\_service\_mark\_complete\_not\_found in tests/test_service.py (RED)
- [ ] T043 [P] [US2] Write test\_service\_mark\_complete\_already\_completed in tests/test_service.py (RED)
- [ ] T044 [P] [US2] Write test\_cli\_handle\_complete\_success in tests/test_cli.py (RED)
- [ ] T045 [P] [US2] Write test\_cli\_handle\_complete\_not\_found in tests/test_cli.py (RED)
- [ ] T046 [P] [US2] Write test\_cli\_handle\_complete\_already\_completed in tests/test_cli.py (RED)

### Implementation for User Story 2

- [ ] T047 [US2] Implement TaskStorage.update method in src/todo_app.py
- [ ] T048 [US2] Implement TaskService.get_task method in src/todo_app.py
- [ ] T049 [US2] Implement TaskService.mark_complete method in src/todo_app.py with validation
- [ ] T050 [US2] Implement TodoCLI.handle_complete method in src/todo_app.py
- [ ] T051 [US2] Add "Mark complete" option to TodoCLI menu and dispatch logic in src/todo_app.py
- [ ] T052 [US2] Run all User Story 2 tests and verify they pass (GREEN)
- [ ] T053 [US2] Manual integration test: Add task, mark complete, view list, verify status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and complete tasks.

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Users can edit task descriptions to correct mistakes or refine details

**Independent Test**: Create a task, update its description, view the task and verify description changed

### Tests for User Story 3 (TDD - Write First)

- [ ] T054 [P] [US3] Write test\_service\_update\_task\_success in tests/test_service.py (RED)
- [ ] T055 [P] [US3] Write test\_service\_update\_task\_not\_found in tests/test_service.py (RED)
- [ ] T056 [P] [US3] Write test\_service\_update\_task\_empty\_description in tests/test_service.py (RED)
- [ ] T057 [P] [US3] Write test\_service\_update\_task\_too\_long in tests/test_service.py (RED)
- [ ] T058 [P] [US3] Write test\_cli\_handle\_update\_success in tests/test_cli.py (RED)
- [ ] T059 [P] [US3] Write test\_cli\_handle\_update\_not\_found in tests/test_cli.py (RED)
- [ ] T060 [P] [US3] Write test\_cli\_handle\_update\_empty\_description in tests/test_cli.py (RED)

### Implementation for User Story 3

- [ ] T061 [US3] Implement TaskService.update_task method in src/todo_app.py with validation
- [ ] T062 [US3] Implement TodoCLI.handle_update method in src/todo_app.py
- [ ] T063 [US3] Add "Update task" option to TodoCLI menu and dispatch logic in src/todo_app.py
- [ ] T064 [US3] Run all User Story 3 tests and verify they pass (GREEN)
- [ ] T065 [US3] Manual integration test: Add task, update description, view list, verify change

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, complete, and update tasks.

---

## Phase 6: User Story 4 - Delete Unwanted Tasks (Priority: P4)

**Goal**: Users can permanently remove tasks to keep list focused

**Independent Test**: Create a task, delete it, view the list and verify task is gone

### Tests for User Story 4 (TDD - Write First)

- [ ] T066 [P] [US4] Write test\_storage\_delete\_task in tests/test_storage.py (RED)
- [ ] T067 [P] [US4] Write test\_service\_delete\_task\_success in tests/test_service.py (RED)
- [ ] T068 [P] [US4] Write test\_service\_delete\_task\_not\_found in tests/test_service.py (RED)
- [ ] T069 [P] [US4] Write test\_cli\_handle\_delete\_success in tests/test_cli.py (RED)
- [ ] T070 [P] [US4] Write test\_cli\_handle\_delete\_not\_found in tests/test_cli.py (RED)

### Implementation for User Story 4

- [ ] T071 [US4] Implement TaskStorage.delete method in src/todo_app.py
- [ ] T072 [US4] Implement TaskService.delete_task method in src/todo_app.py
- [ ] T073 [US4] Implement TodoCLI.handle_delete method in src/todo_app.py
- [ ] T074 [US4] Add "Delete task" option to TodoCLI menu and dispatch logic in src/todo_app.py
- [ ] T075 [US4] Run all User Story 4 tests and verify they pass (GREEN)
- [ ] T076 [US4] Manual integration test: Add task, delete it, view list, verify gone

**Checkpoint**: All user stories (1-4) should now be independently functional. All CRUD operations complete!

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [ ] T077 [P] Add docstrings to all classes and methods in src/todo_app.py
- [ ] T078 [P] Add type hints to all function signatures in src/todo_app.py
- [ ] T079 Add exit warning message to TodoCLI (warn about data loss) in src/todo_app.py
- [ ] T080 [P] Validate FR-011 help message implementation in TodoCLI menu
- [ ] T081 [P] Validate FR-014 description length limit (500 chars) in TaskService
- [ ] T082 [P] Validate FR-015 confirmation messages for all operations
- [ ] T083 Run full test suite (all test files) and verify 100% pass
- [ ] T084 Manual end-to-end test: Complete workflow (add → view → complete → view → update → delete → view)
- [ ] T085 Test edge cases: empty descriptions, invalid IDs, already completed tasks, 100+ tasks
- [ ] T086 [P] Verify success criteria SC-001 through SC-010 from spec.md
- [ ] T087 Update README.md with usage instructions and limitations
- [ ] T088 Create/update user documentation based on quickstart.md

**Final Checkpoint**: All 5 basic operations work without errors, all tests pass, all success criteria met, documentation complete

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories CAN proceed in parallel if working on different parts of codebase
  - Or sequentially in priority order: US1 (P1) → US2 (P2) → US3 (P3) → US4 (P4)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1) - Add and View**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2) - Mark Complete**: Can start after Foundational (Phase 2) - Uses Task model but independent of US1 (can be implemented without add/view working)
- **User Story 3 (P3) - Update Task**: Can start after Foundational (Phase 2) - Uses Task model but independent of US1/US2
- **User Story 4 (P4) - Delete Task**: Can start after Foundational (Phase 2) - Uses Task model but independent of US1/US2/US3

**Note**: All user stories share the same file (src/todo_app.py), so true parallel implementation is limited. However, tests can be written in parallel across different test files.

### Within Each User Story

1. **Tests FIRST** (TDD - Red phase)
   - Write all tests for the user story
   - Run tests and verify they FAIL (RED)
2. **Implementation** (Green phase)
   - Storage layer methods (if needed)
   - Service layer methods (if needed)
   - CLI handler method
   - Menu integration
3. **Verification** (Green validation)
   - Run tests and verify they PASS (GREEN)
   - Manual integration test
4. **Refactor** (if needed)
   - Code cleanup, remove duplication
   - Tests still pass after refactor

### Parallel Opportunities

#### Phase 1 (Setup)
All setup tasks (T002-T006) marked [P] can run in parallel (different files)

#### Phase 2 (Foundational - Tests)
All Task model tests (T007-T012) marked [P] can run in parallel (different test methods in same file)

#### User Story Test Writing
Within each user story, all tests marked [P] can be written in parallel:
- **US1**: T016-T029 (14 tests across 3 test files)
- **US2**: T039-T046 (8 tests across 3 test files)
- **US3**: T054-T060 (7 tests across 2 test files)
- **US4**: T066-T070 (5 tests across 3 test files)

#### Polish Phase
Tasks T077-T078, T080-T082, T086-T088 marked [P] can run in parallel (different concerns)

---

## Parallel Example: User Story 1 (Add and View Tasks)

### Write All Tests in Parallel (RED phase)
```bash
# Launch all tests for User Story 1 together:
Task T016: "Create tests/test_storage.py with InMemoryTaskStorage test class"
Task T017: "Write test_storage_add_task in tests/test_storage.py"
Task T018: "Write test_storage_get_task in tests/test_storage.py"
Task T019: "Write test_storage_list_all_tasks in tests/test_storage.py"
Task T020: "Write test_storage_get_next_id in tests/test_storage.py"
Task T021: "Create tests/test_service.py with TaskService test class"
Task T022: "Write test_service_create_task_success in tests/test_service.py"
Task T023: "Write test_service_create_task_empty_description in tests/test_service.py"
Task T024: "Write test_service_create_task_too_long in tests/test_service.py"
Task T025: "Write test_service_list_tasks in tests/test_service.py"
Task T026: "Create tests/test_cli.py with TodoCLI test class"
Task T027: "Write test_cli_handle_add_success in tests/test_cli.py"
Task T028: "Write test_cli_handle_view_with_tasks in tests/test_cli.py"
Task T029: "Write test_cli_handle_view_empty in tests/test_cli.py"

# Result: 14 tests written, all FAIL (RED) - ready for implementation
```

### Implement Sequentially (GREEN phase)
```bash
# Implementation must be sequential (same file src/todo_app.py):
Task T030: InMemoryTaskStorage class
Task T031: TaskService class
Task T032: TodoCLI skeleton
Task T033: handle_add method
Task T034: handle_view method
Task T035: menu loop logic
Task T036: main entry point
Task T037: Run tests - verify GREEN
Task T038: Manual integration test
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

**Recommended for initial delivery**:

1. ✅ Complete Phase 1: Setup (T001-T006)
2. ✅ Complete Phase 2: Foundational (T007-T015) - BLOCKS all stories
3. ✅ Complete Phase 3: User Story 1 (T016-T038)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. **DEMO**: Show working todo app (add + view tasks)

**Result**: Minimal viable product - users can create and view tasks. This delivers immediate value.

### Incremental Delivery (Recommended)

**Build feature by feature**:

1. Foundation → Setup + Foundational (T001-T015)
2. **Deliver MVP** → Add US1 (T016-T038) → Test independently → Demo/Use
3. **Deliver v1.1** → Add US2 (T039-T053) → Test independently → Demo/Use (add/view/complete)
4. **Deliver v1.2** → Add US3 (T054-T065) → Test independently → Demo/Use (+ update)
5. **Deliver v1.3** → Add US4 (T066-T076) → Test independently → Demo/Use (+ delete)
6. **Deliver v1.4** → Polish (T077-T088) → Final validation → Production ready!

Each delivery is independently valuable and doesn't break previous functionality.

### Full Phase 1 Delivery

**Complete all user stories before release**:

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (BLOCKS all)
3. Complete Phase 3-6: All User Stories (in priority order or parallel)
4. Complete Phase 7: Polish
5. **VALIDATE**: Full test suite, all success criteria
6. **RELEASE**: Complete Phase 1 application

**Result**: All 5 basic operations (Add, View, Update, Delete, Mark Complete) working perfectly.

---

## TDD Workflow Summary

Each user story follows strict Test-Driven Development:

### RED Phase (Write Failing Tests)
1. Write all tests for the user story
2. Run tests → Verify they FAIL (no implementation yet)
3. Review failures to ensure tests are correct

### GREEN Phase (Make Tests Pass)
1. Implement minimal code to make tests pass
2. Run tests → Verify they PASS
3. No refactoring yet, just get to green

### REFACTOR Phase (Improve Code Quality)
1. Clean up code, remove duplication
2. Improve structure and readability
3. Run tests → Verify they STILL PASS
4. Commit when tests are green

### Validation
1. Run manual integration test for the user story
2. Verify acceptance scenarios from spec.md
3. Mark user story complete

---

## Task Count Summary

| Phase | Task Count | Test Tasks | Implementation Tasks |
|-------|------------|------------|---------------------|
| **Phase 1: Setup** | 6 | 0 | 6 |
| **Phase 2: Foundational** | 9 | 6 | 3 |
| **Phase 3: User Story 1** | 23 | 14 | 9 |
| **Phase 4: User Story 2** | 15 | 8 | 7 |
| **Phase 5: User Story 3** | 12 | 7 | 5 |
| **Phase 6: User Story 4** | 11 | 5 | 6 |
| **Phase 7: Polish** | 12 | 0 | 12 |
| **TOTAL** | **88 tasks** | **40 tests** | **48 implementation** |

### Breakdown by User Story

- **User Story 1 (P1)**: 23 tasks (14 tests + 9 implementation) - Add and View Tasks
- **User Story 2 (P2)**: 15 tasks (8 tests + 7 implementation) - Mark Complete
- **User Story 3 (P3)**: 12 tasks (7 tests + 5 implementation) - Update Task
- **User Story 4 (P4)**: 11 tasks (5 tests + 6 implementation) - Delete Task

### Parallel Opportunities Identified

- **Setup phase**: 5 tasks can run in parallel (T002-T006)
- **Foundational tests**: 6 tests can be written in parallel (T008-T012)
- **Per user story**: All tests marked [P] can be written in parallel
  - US1: 14 parallel test tasks
  - US2: 8 parallel test tasks
  - US3: 7 parallel test tasks
  - US4: 5 parallel test tasks
- **Polish phase**: 6 tasks can run in parallel (T077-T078, T080-T082, T086, T088)

**Total parallel opportunities**: ~47 tasks (53% of all tasks)

---

## Independent Test Criteria

Each user story can be validated independently:

### User Story 1 (Add and View)
✅ **Pass Criteria**: Can add a task, view task list, see task with ID/description/status

### User Story 2 (Mark Complete)
✅ **Pass Criteria**: Can add a task, mark it complete, view list and see "completed" status with timestamp

### User Story 3 (Update Task)
✅ **Pass Criteria**: Can add a task, update description, view list and see changed description

### User Story 4 (Delete Task)
✅ **Pass Criteria**: Can add a task, delete it, view list and confirm task is gone

---

## Suggested MVP Scope

**Minimum Viable Product = User Story 1 ONLY**

Deliver just Phase 1 + Phase 2 + Phase 3:
- Tasks: T001-T038 (38 tasks total)
- Features: Add tasks, View tasks
- Value: Users can start tracking work immediately
- Iteration time: Fastest path to working software

This follows Constitution Principle III (Iterative Refinement) - deliver working software quickly, then iterate.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- **TDD Required**: Write tests FIRST (RED), implement (GREEN), refactor
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- **Constitution compliance**: Zero manual coding - all code AI-generated via Claude Code
- **Phase 1 scope**: No priorities, dates, tags, or persistence (explicitly excluded)
