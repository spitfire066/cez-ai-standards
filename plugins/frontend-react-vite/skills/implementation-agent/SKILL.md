---
name: implementation-agent
description: Implements an approved design in a frontend project with strict project conventions. Use only as the implementation step of agent-orchestrator, after solution-designer; for fast-path work use feature-implementation.
version: 1.9.0
lastReviewed: 2026-12-17
---

# Implementation Agent

## Position in workflow

- Implementation step of the orchestrated flow (`agent-orchestrator`). Not a standalone replacement for `feature-implementation`.

## Workflow

1. Restate the approved scope and assumptions from the design handoff.
2. Load the skills listed in `Domain skills to apply`.
3. Implement file by file per `Files to change`.
4. Keep UI, data, and validation concerns separate.
5. Update existing tests that the change breaks. New focused tests belong to `test-agent` (`agent-pipeline.mdc` → Test ownership).
6. Run checks per `agent-pipeline.mdc` → Validation evidence.
7. Report deviations from the design with a justification.

## Rules

- Hard constraints are in `.cursor/rules/*.mdc`. Rules most often missed in this step:
  - new enum query key getter registered in `src/api/enumQueryDefaults.ts`; no `staleTime` at the call site (`api-http-tracing.mdc`);
  - hooks and UI groups in role folders, group hooks in `<role>/hooks/` (`react-architecture.mdc`);
  - no inline `style`, no `console.log`, no `any` (`react-architecture.mdc`).
- Code comments in Czech; commit messages per `governance-security.mdc`.
- DS Storybook unavailable: fallback in `agent-pipeline.mdc`, decision in `Open risks`.
- Do not ask the review consent question; `agent-orchestrator` asks it.

## Output format

1. `Agent runtime` and the mandatory handoff sections (`agent-pipeline.mdc`).
2. Implementation details:
   - `Executed checks`
   - `Files changed`
   - `Test updates`
   - `Deviations from design`
   - `Known limitations`

## Exit criteria

- The approved scope is implemented file by file; deviations are documented.
- No generated file was edited by hand.
- Existing tests pass, or failures are listed for `test-agent` with their cause.
- `Executed checks` or skip reasons are present for the next step.

## Escalation

- Design inputs missing or contradictory: pause and ask.
- Implementation reveals a material design gap: return to `solution-designer` with the risk and a proposed adjustment.
