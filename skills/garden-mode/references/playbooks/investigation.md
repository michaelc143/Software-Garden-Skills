# Playbook: Investigation

Use for how/why questions, architecture tracing, or root-cause analysis where no code edits are requested.

## Checklist (Copy Verbatim)

1. Frame contract: state the exact question to answer and scope boundaries
2. Locate entry points and symbol definitions using targeted search
3. Trace execution and data flow across bounded file ranges via deep-root
4. Identify runtime invariants, assumptions, and existing test coverage
5. Deliver grounded brief separating confirmed file:line facts from inferred claims

## Required Evidence

- **Grounded brief**: Every symbol, path, and condition backed by directly read `file:line` references; any inference explicitly labeled as inferred.
- **No edits**: Working tree remains clean unless the user explicitly asks to switch to `bug-fix`, `feature`, or `refactor`.
