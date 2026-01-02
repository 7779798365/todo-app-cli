---
Feature Branch: 1-todo-cli-core
Created: 2026-01-01
Status: Draft
Input: User description: "todo-cli-core"
---

# Specification: 001-todo-cli-core

## 1. Overview
Implementation of the core "Add, List, and Delete" loop for the Todo CLI. This feature provides the foundational user interface and in-memory data handling.

## 2. User Stories
- **Add:** As a user, I want to add a task description so I can track my work.
- **List:** As a user, I want to see all my tasks with their IDs so I can manage them.
- **Delete:** As a user, I want to remove a task by its ID when it is completed or no longer needed.

## 3. Functional Requirements
- `add <desc>`: Appends a new task. ID must be auto-incrementing.
- `list`: Displays all active tasks in a formatted table or list.
- `delete <id>`: Removes the task associated with the given integer ID.

## 4. Technical Constraints (Phase 1)
- **Storage:** Data must reside in a `List[Todo]` within the runtime. No persistence.
- **CLI:** Must use `argparse` sub-commands.
- **Validation:** IDs must be integers; descriptions must not be empty.

## 5. Acceptance Criteria
- [ ] Running `add` multiple times generates unique, sequential IDs.
- [ ] Running `list` shows all added items in the order they were created.
- [ ] Running `delete` removes the specific ID and leaves others untouched.
- [ ] Invalid IDs or empty descriptions trigger a non-zero exit code and a clear error message.
