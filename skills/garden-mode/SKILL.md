---
name: garden-mode
description: >-
  Central engineering orchestrator for Antigravity. Use when the user asks for
  "garden-mode", wants end-to-end execution on a bug fix, feature, refactor, or
  codebase investigation, or wants a task driven from contract framing through
  verified proof. Do NOT use for simple one-line questions, pure documentation
  lookups, or when the user explicitly requests a single standalone skill directly.
---

# Garden Mode

Drive every engineering task from an explicit contract to **verified proof** by
routing to a structured playbook—never ad-hoc guessing.

## Step 1: Route to a Playbook (or Ask)

Classify the request into exactly one route:

| Route | Intent Signals | Playbook to Load |
| :--- | :--- | :--- |
| `bug-fix` | Broken behavior, error, regression, failing test, unexpected output | [bug-fix.md](./references/playbooks/bug-fix.md) |
| `feature` | New capability, endpoint, flag, UI behavior, or requirement | [feature.md](./references/playbooks/feature.md) |
| `refactor` | Restructure, rename, extract, simplify, or delete code without changing behavior | [refactor.md](./references/playbooks/refactor.md) |
| `investigation` | How/why question, trace execution, root-cause analysis without editing | [investigation.md](./references/playbooks/investigation.md) |
| `ask` | Ambiguous goal, missing target, or conflicting constraints | Ask the user before loading a playbook |

If the request matches `ask` (for example, "fix it", "clean this up" with no target,
or unclear whether behavior should change), ask a clarifying question and stop.

## Step 2: Load Playbook & Copy Checklist Verbatim

1. Read **only** the selected file under `references/playbooks/` (progressive disclosure).
2. Copy every numbered checklist step from that playbook **verbatim** into `update_steps`.
3. **Never drop a step.** If a step genuinely does not apply, keep it in the list,
   mark it `skipped`, and state the written reason in your update.
4. For unattended runs (`/goal` or `/schedule`), record a checkable `"done means..."`
   threshold and log decisions via [field-notes](../field-notes/SKILL.md).

## Step 3: Execute with Guardrails

- Keep diffs minimal and localized; reuse existing helpers and patterns.
- Do not mark any step `done` without its required **evidence** (file:line trace,
  test failure/pass log, or command output observed after the final edit).
- Before finishing code changes, run [prune-weeds](../prune-weeds/SKILL.md) (or
  delegate to `garden_pruner`) and [frost-check](../frost-check/SKILL.md) when
  callers or boundaries outside the diff could be affected.
