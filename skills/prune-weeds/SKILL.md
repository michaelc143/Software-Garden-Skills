---
name: prune-weeds
description: >-
  Code quality, dead-code removal, and anti-slop pruning skill. Use when the user
  asks to clean up a diff, remove dead code or AI bloat, simplify over-engineered
  abstractions, or audit pending changes before commit or PR.
  Do NOT use to add new features or rewrite untested modules without characterization tests.
---

# Prune Weeds

Remove dead code, redundant abstractions, and filler without changing intended behavior.

## What Counts as a Weed

- **Dead code**: Unreachable branches, unused imports, unreferenced helpers, or commented-out blocks.
- **Redundant abstractions**: Single-use wrappers, pass-through classes, or premature factories that obscure control flow.
- **Duplicated logic**: Copy-pasted blocks that should share a small, parameterized helper.
- **Slop comments**: Comments that narrate *what* obvious code does instead of explaining *why* a non-obvious constraint exists.
- **Speculative fallbacks**: Catch-all handlers or default branches for states that cannot occur.

## Workflow

1. **Inspect Scope**
   - Run `git diff` or `git status` (or read the target module) to establish the exact boundary.
   - Do not prune unrelated files outside the requested scope.

2. **Prune Methodically**
   - Follow [transplant](../transplant/SKILL.md): capture a passing baseline (existing
     tests or a characterization check) **before** deleting or inlining any code.
   - Gate every "dead code" claim on [frost-check](../frost-check/SKILL.md): verify
     zero static, dynamic, config, or test callers and prove removal is safe with real code.
   - Preserve existing docstrings and comments that document public APIs or non-obvious invariants.

3. **Verify Zero Regressions**
   - Run the repository's test suite, linter, and type-checker **after** the final prune edit.
   - Confirm `git diff` is smaller, cleaner, and passes all checks.
