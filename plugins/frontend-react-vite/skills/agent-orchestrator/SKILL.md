---
name: agent-orchestrator
description: Runs the four-step delivery pipeline (design, implementation, testing, review) for non-trivial frontend tasks. Use when a task meets an orchestrated criterion in agent-pipeline.mdc (more than 5 files, routing/menu, cross-module rules, new API or state flow, security-sensitive) or the user asks for end-to-end delivery with specialized agents.
version: 2.0.0
lastReviewed: 2026-12-17
---

# Agent Orchestrator

Orchestration only. Task classification, precedence, handoff format, and evidence live in `agent-pipeline.mdc`; review consent lives in `review-consent.mdc`.

## Entry check

- Confirm the task meets at least one orchestrated criterion in `agent-pipeline.mdc`. If it meets none, tell the user and use `feature-implementation` instead.

## Sequence

1. `solution-designer`
2. Design gate (below)
3. `implementation-agent`
4. `test-agent`
5. Review consent (`review-consent.mdc`; this skill asks)
6. `code-review-agent`
7. Final summary

Never substitute `feature-implementation` for `implementation-agent` inside this sequence.

## Domain skills

Pass these to `solution-designer` and `implementation-agent` when the scope matches:

| Scope | Skill |
|---|---|
| Route, menu, navigation | `route-menu-integration` |
| Form, validation schema, submit | `rhf-zod-form` |

## Design gate

- Continue without asking when the design has no `Open questions` and matches the request. Record `Design auto-approved` in `Assumptions`.
- Stop and ask the user when the design has open questions, deviates from the request, or finds that the task fits the fast path.

## Fix loop

- When `test-agent` fails or `code-review-agent` returns `changes requested`, return to `implementation-agent` with the findings, then rerun `test-agent` and `code-review-agent`. The consent answer from step 5 still holds.
- When a finding shows a design gap, return to `solution-designer` instead.
- After 2 fix loops without success, stop and ask the user how to continue.

## Every step

- Pass the full handoff of each step to the next one.
- Each step prints its own `Agent runtime`; the orchestrator adds none.
- DS Storybook unavailable: enforce the fallback in `agent-pipeline.mdc` and require a note in `Open risks`.
- If ambiguity blocks progress, stop and ask the user.

## Exit states

- `approved`: `test-agent` passes and `code-review-agent` returns `approve`.
- `delivered without review`: `test-agent` passes and the user declined review; `Open risks` contains `Review skipped by user`.
- `blocked`: fix-loop limit reached or a user decision is pending; list the blocking items.

## Final summary

- Exit state, files changed, final `Executed checks`, and remaining `Open risks`. Evidence must match across steps.
