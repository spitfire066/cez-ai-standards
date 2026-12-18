---
name: rhf-zod-form
description: Form workflow with React Hook Form, zodResolver, and CezForm fields. Use when creating or changing a form, schema, or submit.
version: 1.4.0
lastReviewed: 2026-12-18
---

# RHF + Zod Form

Workflow for forms. Hard constraints are in `forms-validation.mdc`; this skill only orders the steps.

## Position in workflow

- Domain skill used inside an implementation step. It does not replace the pipeline; a form whose validation is shared across modules runs the orchestrated flow.

## Steps

1. Schema: extend the Orval `*Body` Zod schema; keep it next to the form. If messages use `t`, build it in `useMemo` with `[t]`.
2. UI-required fields that are nullish in the DTO: `.nullish().refine(...)`.
3. `useForm` with `zodResolver(schema)`, explicit `defaultValues`, `mode: 'all'`.
4. Wrap in `FormProvider`; use `CezForm*` fields (manual `Controller` only when no `CezForm*` field fits).
5. Submit with `methods.handleSubmit(onValid, onInvalid)`; the mutation wrapper lives in `src/api/hooks/<domain>/`.
6. Form state hook in the owning group's `hooks/` (for example `dialog/hooks/`), or `src/components/<module>/hooks/` when no single group owns the form.
7. Fields rendered through header/layout effects: include `formState.errors` in the effect dependencies.

## Tests for test-agent

- Required field error, invalid value error, successful submit, submit blocked when invalid.

## Exit criteria

- Validation is resolver-driven; no `.safeParse()` / `.parse()` in submit handlers.
- No duplicate field state in `useState`.
- Error messages come from i18n keys.

## Escalation

- Generated schema shape blocks the required UX validation: document it and request a design decision before any workaround.
- Form complexity exceeds local scope: split into a dedicated hook/module structure and flag integration risks.
