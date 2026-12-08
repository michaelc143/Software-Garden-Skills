---
name: transplant
description: >-
  Behavior-preserving refactor and deletion playbook. Use when refactoring,
  renaming, extracting, or deleting existing code so a characterization test,
  snapshot, or equivalence script is captured BEFORE any edit or removal.
  Do NOT use for adding new features or fixing broken behavior (use tdd-sprout).
---

# Transplant

Preserve external behavior across structural rewrites and deletions by locking
in a baseline **before** touching production code.

## Rule: Baseline Before Removal

Never delete, inline, or restructure code until an executable check captures its
current behavior and passes on the unmodified code.

## Workflow

1. **Map Scope & Callers**
   - Trace all static and dynamic callers with `rg -n` (or [deep-root](../deep-root/SKILL.md)).
   - Identify inputs, outputs, side effects, and error cases of the target code.
2. **Capture Baseline (Before Any Edit)**
   - **Existing suite covers it**: Run the exact tests and record the passing output.
   - **Coverage gap**: Write a characterization test, golden snapshot, or
     equivalence script comparing old vs. new outputs on representative and edge inputs.
   - Run the baseline check and confirm it passes **before** modifying the target.
3. **Transplant in Small Steps**
   - Apply one structural move or deletion at a time.
   - If deleting code, confirm zero remaining references before removing files or symbols.
4. **Prove Equivalence (After Final Edit)**
   - Re-run the characterization check and project test suite after the final edit.
   - Remove any temporary equivalence harness only after the permanent tests pass.
