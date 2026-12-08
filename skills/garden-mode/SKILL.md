---
name: garden-mode
description: >-
  Central engineering orchestrator for Antigravity. Use when the
  user asks for "garden-mode", wants end-to-end rigorous execution on a bug fix,
  feature, or refactor, or wants a task driven from investigation through verified proof.
---

# Garden Mode

Drive the task from a crisp problem statement to **verified proof** using the right
Software Garden workflow track—never ad-hoc guessing.

## Step 1: Frame the Contract

Before touching any file, define four items:

1. **Goal**: What is broken, missing, or needs pruning?
2. **Track**: Route to the matching workflow:
   - **Understand / Trace** -> follow [deep-root](../deep-root/SKILL.md)
   - **Design / Risk Review** -> follow [interrogate-plan](../interrogate-plan/SKILL.md)
   - **Bug Fix / Feature** -> follow [tdd-sprout](../tdd-sprout/SKILL.md)
   - **Cleanup / Refactor** -> follow [prune-weeds](../prune-weeds/SKILL.md)
3. **Done Check**: An objective pass/fail condition (e.g., failing test passes, type-check exits 0, build succeeds).
4. **Proof Required**: The exact command output or test log that proves the Done Check after the final edit.

If the goal or constraints are ambiguous and would force a risky assumption, ask the user before proceeding.

## Step 2: Investigate Before Editing

- Read the relevant symbols, types, and call sites in the live codebase first.
- For broad or unfamiliar modules, delegate read-only tracing to `root_investigator` or follow `deep-root`.
- Attack the premise: confirm the issue isn't already handled or caused by a simpler upstream invariant.

## Step 3: Execute with Guardrails

- Keep diffs minimal and localized; reuse existing repo helpers and patterns.
- For code changes, write or update a test first (`tdd-sprout`), observe it fail for the right reason, then implement the minimal fix.
- Track multi-step work with `update_steps` so progress stays visible and ordered.

## Step 4: Prune & Verify

1. Inspect `git diff` (or delegate to `garden_pruner`) to strip dead code, unused imports, filler comments, and duplicated logic.
2. Run the project's verification commands (tests, linter, type-checker, build) **after the final edit**.
3. Report only directly observed results: exact commands run, pass/fail counts, and any remaining gaps.
