---
name: route-menu-integration
description: Adds or updates routes and navigation entries with TanStack Router file-based routing and MenuItem updates. Use when a task introduces or changes a route, section, or menu item; runs inside the orchestrated flow (solution-designer and implementation-agent).
version: 1.4.0
lastReviewed: 2026-12-18
---

# Route + Menu Integration

Checklist for routing work. Hard constraints are in `routing-testing.mdc` and `core-stack.mdc`.

## Position in workflow

- Any route or menu change runs the orchestrated flow (`agent-pipeline.mdc`). `solution-designer` plans with this checklist; `implementation-agent` executes it.

## Checklist

1. Add or update route files under `src/routes`.
2. Keep the route component thin; put the UI in `src/components/<module>`.
3. Update `src/MenuItem.ts` for navigation changes.
4. Add the i18n key for the menu label to `src/i18n/locales/<module>.json`.
5. Keep route-level error handling on the `RouterLayout.tsx` pattern.
6. Regenerate `src/routeTree.gen.ts` through the TanStack Router Vite plugin (`npm run dev` or `npm run build`) before running `npm run lint-tsc`. Never hand-edit it; it is not part of the evidence commands, so list the regeneration in `Executed checks`.
7. List route and menu tests for `test-agent` (route renders, menu item visible with its translated label).

## Guardrails

- No hardcoded menu text.
- No custom auth logic in routing (`@cez-dje/mepas` only).
- Prefer existing DS layout and navigation components over custom wrappers.

## Escalation

- Expected `MenuItem.ts` shape unclear: stop and ask for it.
- Route addition needs broader module design changes: return to `solution-designer`.
