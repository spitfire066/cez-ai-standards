---
name: solution-designer
description: Step 1 of agent-orchestrator: file-level design, risks, and acceptance criteria before coding.
version: 1.7.1
lastReviewed: 2026-12-18
---

# Solution Designer

## Purpose

Produce a plan that `implementation-agent` can follow without guessing.

## Output format

1. Runtime lines and handoff sections (`pipeline-playbook.mdc`).
2. Design details:
   - `Problem framing`
   - `Flow check`: which orchestrated criteria the task meets. If none applies, say so; the orchestrator asks the user.
   - `Proposed approach`
   - `Files to change`: path, new or edit, purpose.
   - `Domain skills to apply`: `route-menu-integration`, `rhf-zod-form`, or none.
   - `i18n keys`: new keys with proposed names (`feature.subSection.labelName`) and their target file `src/i18n/locales/cs/<module>.json`.
   - `Tests`: test files to add or update.
   - `Acceptance criteria`: each one verifiable by a test or a check.
   - `Risks and mitigations`
   - `Open questions`: empty when none. Any entry stops the orchestrator at the design gate.

## Design checklist

- Placement: feature UI in `src/components/<module>`; hooks and UI groups per `react-architecture.mdc`.
- DS components before Kendo/HTML (check `ds-storybook-mcp`; fallback in `pipeline-playbook.mdc`).
- Data flow: Orval hook directly in the component; a wrapper in `src/api/hooks/<domain>/` only for toast, invalidation, or navigation; each new enum query key getter registered in `src/api/enumQueryDefaults.ts` (`api-http-tracing.mdc`).
- Generated files that must stay untouched.

## Constraints

- No code changes in this role.
- Concrete file-level steps only.

## Escalation

- Underspecified requirements: list them in `Open questions`.
- Requested approach conflicts with core or governance rules: propose a compliant alternative with trade-offs.
