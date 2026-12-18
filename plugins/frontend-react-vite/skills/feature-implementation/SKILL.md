---
name: feature-implementation
description: Fast-path implementation of a low-risk frontend change that meets no orchestrated criterion in agent-pipeline.mdc.
version: 2.1.0
lastReviewed: 2026-12-18
---

# Feature Implementation

## Position in workflow

- Fast path only. Eligibility is defined in `agent-pipeline.mdc` → Task classification.
- Flow: this skill → `test-agent` (when runtime behavior changes) → review consent.

## Preflight

1. Check the task against the orchestrated criteria. If one applies, switch to `agent-orchestrator`.
2. Identify the target module (`src/components/<module>`). With 3–5 production files, write a short file-level plan into `Assumptions`.
3. Check `ds-storybook-mcp` for a DS component; if unavailable, use the fallback in `pipeline-playbook.mdc` and record it.
4. For a form, load `rhf-zod-form`.

## Workflow

1. Implement within the confirmed scope; no unrelated refactors.
2. Place hooks and UI groups per `react-architecture.mdc`.
3. Keep visible text behind i18n keys (`cs`).
4. Call Orval hooks directly; follow `api-http-tracing.mdc` for wrappers and enum queries.
5. Update existing tests that the change breaks. New focused tests belong to `test-agent`.
6. Run checks per `agent-pipeline.mdc` → Validation evidence.
7. Code comments in Czech; commit messages per `governance-security.mdc`.

## Handoff

- Runtime behavior changed: stop and hand off to `test-agent`. The task is not complete before `test-agent` passes.
- Non-behavioral edit only (wording-only i18n text, comments): skip `test-agent`, record the reason in `Open risks`, and ask the review consent question before the final response (`review-consent.mdc`).

## Output format

1. Runtime lines and handoff sections (`pipeline-playbook.mdc`).
2. `Executed checks`, `Files changed`, `Test updates`.

## Exit criteria

- Requested scope is implemented without unrelated refactors.
- Lint and type check are clean for touched files.
- No generated file was edited by hand; no blocking rule violation remains.
- `test-agent` handoff done for behavior changes; unresolved risks are documented.

## Escalation

- An orchestrated criterion appears during work: stop and switch to `agent-orchestrator`, passing the work done so far.
- Requirements ambiguous or conflicting: stop and ask.
