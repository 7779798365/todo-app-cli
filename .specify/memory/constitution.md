<!--
IMPACT REPORT
---
Version: 1.0.0 (New Constitution)
Date: 2026-01-01

Summary:
This is the initial ratification of the project constitution. It establishes the core principles, technical constraints, and operational workflows for the "Todo App (Phase 1)" hackathon project.

Added Sections:
- Mission & Vision
- Core Principles & Governance
- Technical Constraints (Phase 1)
- Operational Workflow
- Definition of Done
- Governance

Templates Requiring Updates:
- [x] .specify/templates/plan-template.md (Updated)
- [x] .specify/templates/spec-template.md (Updated)
- [x] .specify/templates/tasks-template.md (Updated)
-->
# Todo App (Phase 1) Constitution

## 1. Mission & Vision
The goal of this project is to build a high-quality, professional CLI Todo application for a hackathon submission. We prioritize a flawless "First Run Experience" (FRE), robust error handling, and absolute simplicity over feature bloat.

## 2. Core Principles
### I. Spec-Driven Development (SDD)
No code shall be written without an approved Task ID. The workflow must strictly follow: `Specify` → `Plan` → `Tasks` → `Implement`.

### II. Traceability
Every user prompt must result in a Prompt History Record (PHR) stored in the appropriate `history/prompts/` subdirectory.

### III. Judge-Centric Design
Every feature must be evaluated for its impact on the hackathon rubric and its visual presentation in the CLI.

## 3. Technical Constraints (Phase 1)
* **Language:** Python 3.12+ using the Standard Library primarily.
* **Storage:** Strictly **in-memory** data structures (lists/dictionaries) utilizing Python `dataclasses`. Persistent storage (SQLite/JSON files) is explicitly out of scope for Phase 1.
* **Interface:** Use `argparse` for a professional, searchable `--help` experience. Avoid heavy frameworks like Click or Typer unless specifically mandated.
* **Testing:** 100% logic coverage with `pytest`. Use the `capsys` fixture to verify CLI stdout/stderr output.

## 4. Operational Workflow
1.  **Orchestration:** All major decisions are gated by the `todo-spec-manager`.
2.  **Implementation:** The `python-cli-specialist` implements logic based on approved specs and references Task IDs in comments.
3.  **Validation:** The `todo-qa-tester` must verify every task with automated tests and manual CLI simulations.
4.  **Review:** The `hackathon-judge-reviewer` audits the final output for polish and README quality.

## 5. Definition of Done
* Implementation matches the `/sp.specify` requirements exactly.
* Code is clean, documented, and free of "vibe-coding" remnants or debug prints.
* All architectural decisions that are cross-cutting have been suggested as ADRs.
* The PHR for the task is correctly routed and contains the verbatim user prompt.

## Governance
Amendments require documentation, approval, and a migration plan. All reviews must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01