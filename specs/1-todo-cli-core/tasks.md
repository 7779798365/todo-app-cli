---

description: "Task list template for feature implementation"
---

# Tasks: Todo CLI Core

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)
**Purpose**: Create the basic directory and file structure for the project.

- [X] T001 Create project directory `src/todo/`.
- [X] T002 Create project directory `tests/`.
- [X] T003 [P] Create empty file `src/__init__.py`.
- [X] T004 [P] Create empty file `src/todo/__init__.py`.
- [X] T005 [P] Create empty file `tests/__init__.py`.

---
## Phase 2: Foundational (Models)
**Purpose**: Define the core data structures for the application.
**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T006 [US1, US2, US3] Implement the `Todo` dataclass in `src/todo/models.py` as defined in `data-model.md`.
- [X] T007 [US1, US2, US3] Initialize the in-memory list for todos and a counter for the next ID in `src/todo/core.py`.

---
## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP
**Goal**: Allow users to add a new task to the list.
**Independent Test**: Run `add "task"`, then `list`, and see the new task included in the output.

### Tests for User Story 1 ⚠️
- [X] T008 [US1] Write a `pytest` test case in `tests/test_core.py` to verify that the `add_task` function correctly appends a new `Todo` item to the list and returns it.

### Implementation for User Story 1
- [X] T009 [US1] Implement the `add_task(description: str) -> Todo` function in `src/todo/core.py`. It should handle ID auto-incrementing.

---
## Phase 4: User Story 2 - List Tasks (Priority: P2)
**Goal**: Allow users to see all their current tasks.
**Independent Test**: Run `add` multiple times, then `list`, and verify all tasks are displayed correctly.

### Tests for User Story 2 ⚠️
- [X] T010 [US2] Write a `pytest` test case in `tests/test_core.py` for the `list_tasks` function to ensure it returns the current list of all todos.

### Implementation for User Story 2
- [X] T011 [US2] Implement the `list_tasks() -> list[Todo]` function in `src/todo/core.py`.

---
## Phase 5: User Story 3 - Delete Task (Priority: P3)
**Goal**: Allow users to remove a task from the list by its ID.
**Independent Test**: Run `add`, `list`, `delete <id>`, then `list` again to confirm removal of the correct task.

### Tests for User Story 3 ⚠️
- [X] T012 [US3] Write a `pytest` test case in `tests/test_core.py` for the `delete_task` function. Test both deleting an existing task and attempting to delete a non-existent task.

### Implementation for User Story 3
- [X] T013 [US3] Implement the `delete_task(task_id: int) -> bool` function in `src/todo/core.py`. It should return `True` on success and `False` if the ID is not found.

---
## Phase 6: Polish & Cross-Cutting Concerns
**Purpose**: Integrate the core logic with the CLI and add user-facing polish.

- [X] T014 [P] [US1, US2, US3] Write integration tests in `tests/test_cli.py` using `pytest` and `capsys`. Test the full `add -> list -> delete -> list` cycle, including invalid inputs.
- [X] T015 [US1, US2, US3] Implement the `argparse` setup in `src/todo/main.py` with sub-commands for `add`, `list`, and `delete`.
- [X] T016 [US1, US2, US3] Connect the CLI commands in `src/todo/main.py` to the functions in `src/todo/core.py`.
- [X] T017 [US1, US2, US3] Implement user-facing output formatting (e.g., tables for `list`, confirmation messages for `add`/`delete`).
- [X] T018 Create a `README.md` file in the project root with instructions based on `specs/1-todo-cli-core/quickstart.md`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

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
Task: "Contract test for [endpoint] in tests/contract/test_[name].py"
Task: "Integration test for [user journey] in tests/integration/test_[name].py"

# Launch all models for User Story 1 together:
Task: "Create [Entity1] model in src/models/[entity1].py"
Task: "Create [Entity2] model in src/models/[entity2].py"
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
