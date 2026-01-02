# Implementation Plan: Core CLI (`add`, `list`, `delete`)

**Branch**: `1-todo-cli-core` | **Date**: 2026-01-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `specs/1-todo-cli-core/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of the core "Add, List, and Delete" functionality for the Todo CLI. It will establish the main application loop, argument parsing, and in-memory data management, based on the approved feature specification.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: `argparse` (from Python Standard Library)
**Storage**: In-memory `List[dataclasses.dataclass]`
**Testing**: `pytest` with `capsys` fixture (100% logic coverage goal)
**Target Platform**: Cross-platform CLI (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: N/A for Phase 1
**Constraints**: No external dependencies beyond Python Standard Library.
**Scale/Scope**: ~100 lines of code, single user, ephemeral data.

## Constitution Check

*GATE: Must pass before continuing. Re-check after design.*

- [ ] **Spec-Driven Development**: Does this plan originate from an approved `/sp.specify` artifact?
- [ ] **Traceability**: Is there a clear path to generating a PHR for every interaction in this plan?
- [ ] **Judge-Centric Design**: Does the proposed feature directly support the hackathon rubric and improve the CLI's presentation?
- [ ] **Technical Constraints**: Does the plan adhere to Python 3.12+, in-memory storage, and `argparse`?

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
# Main application
src/
├── todo/
│   ├── __init__.py
│   ├── main.py      # CLI entry point, argparse setup
│   ├── core.py      # Core logic (add, list, delete), in-memory list
│   └── models.py    # Todo dataclass
└── __init__.py

# Tests
tests/
├── __init__.py
├── test_core.py     # Unit tests for core logic
└── test_cli.py      # Integration tests for the CLI using capsys
```

**Structure Decision**: A simple single project structure is chosen. The core logic will be decoupled from the CLI entry point to facilitate unit testing. `models.py` will contain the `Todo` data structure.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
