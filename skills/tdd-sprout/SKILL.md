---
name: tdd-sprout
description: >-
  API-grounded, test-driven implementation skill. Use when fixing a bug or adding
  a feature so that live types and existing test harnesses are checked first, a
  failing test is observed before the fix, and all checks pass after the final edit.
  Do NOT use for read-only investigations (use deep-root) or pure refactors (use transplant).
---

# TDD Sprout

Ground every change in live repository types and prove the fix with a failing-then-passing test.

## Workflow

1. **Ground in Live Code & Test Harness**
   - Inspect the target module's types, interfaces, and existing tests.
   - Reuse the project's existing test runner, fixtures, and assertion style—do not invent a new harness.

2. **Plant the Failing Test (Red)**
   - Write or update a focused test that reproduces the bug or specifies the new behavior.
   - Run the test and **confirm it fails for the expected reason** (not a syntax error or missing import).

3. **Implement the Minimal Change (Green)**
   - Write the smallest, cleanest change that makes the test pass.
   - Follow existing repo conventions and helper utilities.

4. **Refactor & Verify (Refactor)**
   - Remove any temporary debug code or duplication introduced during implementation.
   - Run the relevant unit/integration tests, linter, and type-checker **after the final edit**.
   - Report the exact command(s) run and the observed pass/fail output.
