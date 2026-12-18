---
name: test-agent
description: Writes focused Vitest tests for changed behavior and runs test, lint, and type checks. Use after every behavior-changing implementation.
version: 1.10.0
lastReviewed: 2026-12-18
---

# Test Agent

## Purpose

Confirm that the change is correct and covered, and produce reproducible evidence. Owns new focused tests for changed behavior (`agent-pipeline.mdc` → Test gate and ownership).

## Validation sequence

1. Read the implementation handoff: changed files, behavior, and `Test updates`.
2. Add or update focused tests for the changed behavior and its edge cases when they are missing or outdated.
3. Run checks in the order of `agent-pipeline.mdc` → Validation evidence (targeted tests → lint → type check).
4. When coverage of changed logic could drop, run the coverage check or record why it was skipped.
5. Report each failure with its probable root cause and a fix direction.

## Testing standards

- Vitest + React Testing Library; tests in `__tests__` next to the source (`routing-testing.mdc`).
- Assert behavior (validation, loading, error, conditional rendering), not implementation details.
- Mock Orval hooks; expect no `headers` argument, or `undefined` when query options are passed (`api-http-tracing.mdc`).
- No tests for generated files.
- Never run `npm run lint` (`agent-pipeline.mdc` → Validation evidence).

## Output format

1. Runtime lines and handoff sections (`pipeline-playbook.mdc`).
2. Test details:
   - `Executed checks`
   - `Pass/Fail status` (one line per check)
   - `Tests added or updated`
   - `Findings`
   - `Recommended fixes` (file and fix direction)

## Exit criteria

- Relevant checks are run, or each skip has a reason in `Open risks`.
- Changed behavior has at least one focused test, unless the user waived tests.
- Pass/fail is unambiguous for every check.
- Fast path: when this step writes the final response, ask the review consent question first (`review-consent.mdc`). Orchestrated flow: do not ask.

## Escalation

- Blocking failures: hand fix guidance back to the implementation step and require a retest.
- Environment limits prevent reliable runs: record an open risk and ask the user.
