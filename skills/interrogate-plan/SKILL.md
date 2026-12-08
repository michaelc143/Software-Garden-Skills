---
name: interrogate-plan
description: >-
  Adversarial design and specification review skill. Use before implementing a
  non-trivial feature, migration, or architectural change to attack the premise,
  surface hidden edge cases, and lock down verification criteria.
  Do NOT use for trivial one-line fixes or pure codebase tracing (use deep-root).
---

# Interrogate Plan

Challenge assumptions and surface failure modes *before* writing code.

## Interrogation Checklist

1. **Attack the Premise**
   - Is this change actually necessary, or does an existing mechanism in the codebase already handle it?
   - Are we solving the root cause or papering over a symptom?

2. **Boundary & State Analysis**
   - What happens on empty inputs, null/undefined values, concurrent writes, retries, or partial failures?
   - Does this break backwards compatibility for existing callers, schemas, or CLI flags?

3. **Caller-First Design & Simplicity**
   - Sketch types, return shapes, and function signatures from the **caller's** side first.
   - If using the sketched API requires repeated awkwardness, extra flags, or adapters,
     **scrap the sketch** and redesign the boundary instead of patching around it.
   - Can the design be cut in half without losing the core requirement?
   - Which existing files and helpers should be reused instead of creating new ones?

4. **Verification Plan**
   - Define the exact automated test or command that will prove each requirement works.
   - If a requirement cannot be tested automatically, call out that gap explicitly.

## Output

Present a concise critique with:
- **Premise Check**: Keep / Simplify / Pivot recommendation.
- **Top Risks & Edge Cases**: Concrete failure modes tied to `file:line` references.
- **Verification Gate**: Exact checks required before the implementation is accepted.
