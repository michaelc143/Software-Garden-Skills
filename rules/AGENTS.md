# Software Garden Rules

Treat every engineering task as tending a living codebase. Speed comes from clarity and verification, not shortcuts.

## 1. Codebase as the Source of Truth

- Read the actual implementation, types, and call sites before proposing or writing changes.
- Never guess symbol names, file paths, flags, or API signatures from memory.
- Use targeted searches (`rg`, `grep`) and bounded file reads to keep context lean.

## 2. Prove It Works

- Never report a task, fix, or refactor as complete until you have run the relevant verification (tests, type-checker, linter, or build) **after your final edit** and observed it pass.
- For unattended or recurring runs (`/goal`, `/schedule`), define a checkable **"done means..."** threshold (exact command and pass condition) before starting, and never weaken it mid-run.
- State the exact scope of what ran (e.g., filtered test file vs. full suite) and any failures or skipped checks.
- Do not extrapolate, round, or fabricate unprinted command output.

## 3. Attack the Premise & Keep Diffs Minimal

- Before adding a new abstraction, wrapper, or configuration flag, check whether the existing code already solves the problem or if the root cause is simpler.
- Prefer small, reversible diffs that reuse existing repository helpers and patterns.
- Do not make unrelated edits outside the task scope.

## 4. No Slop, No Speculative Churn

- Do not add filler comments that merely restate what the code does; comment only the non-obvious *why*.
- Preserve existing comments and docstrings unrelated to your changes.
- Avoid defensive try/catch blocks or fallback paths for impossible states unless required at system boundaries.
