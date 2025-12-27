---
id: 007
title: Create TodoCLI tests
stage: red
date: 2025-12-27
surface: agent
model: claude-sonnet-4-5
feature: 001-todo-console-app
branch: master
user: User
command: /sp.tasks
labels: ["tdd", "cli", "presentation", "tests", "red-phase"]
links:
  spec: specs/001-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - tests/test_cli.py
tests:
  - tests/test_cli.py (25 test cases - RED phase)
---

## Prompt

Continue executing tasks from tasks.md - Create CLI tests (T026-T029)

Requirements:
- Create tests/test_cli.py with TodoCLI test class
- Test handle_add, handle_view methods
- Test both success and error scenarios
- Use mocking for input/output
- Follow TDD RED phase

## Response snapshot

**Tasks T026-T029 Completed:** Created comprehensive test_cli.py with 25 test cases covering all TodoCLI methods

**Test Coverage:**
- CLI initialization
- handle_add (T027): Success, empty description, too long description
- handle_view (T028-T029): With tasks, empty list, shows completion status
- handle_update (T057-T059 - US3): Success, not found, empty description
- handle_delete (T065-T066 - US4): Success, not found
- handle_complete (T044-T046 - US2): Success, not found, already completed
- display_menu: All menu options displayed with numbers
- run (main loop): Exit immediately, add task then exit, invalid choice handling

**Test Organization:**
Tests cover all User Stories (US1-US4) at the CLI layer with proper mocking using unittest.mock for input/output isolation.

**Test Status:** RED phase ✓ (ImportError - TodoCLI, TaskService, InMemoryTaskStorage not implemented)

## Outcome

- ✅ Impact: Created comprehensive CLI test suite (25 test cases) covering all CLI methods and user interactions
- 🧪 Tests: RED phase achieved - ImportError confirms all tests ready for GREEN phase
- 📁 Files: tests/test_cli.py (370 lines)
- 🔁 Next prompts: All RED phase tests complete (T016-T029). Begin GREEN phase implementation (T030+)
- 🧠 Reflection: Used unittest.mock for proper I/O isolation. Tests cover success paths, error handling, and edge cases for all CLI interactions

## Evaluation notes (flywheel)

- Failure modes observed: None - expected ImportError confirms RED phase
- Graders run and results (PASS/FAIL): RED phase complete across all 3 test files (storage, service, CLI)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Implement InMemoryTaskStorage (T030) to begin GREEN phase
