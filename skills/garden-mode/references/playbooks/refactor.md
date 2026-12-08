# Playbook: Refactor

Use for restructuring, extracting, renaming, simplifying, or deleting code while preserving external behavior.

## Checklist (Copy Verbatim)

1. Frame contract: state the structural goal and confirm external behavior must stay identical
2. Map all callers, invariants, and dynamic references via deep-root
3. Create or run a characterization test, snapshot, or equivalence script via transplant before editing
4. Apply the minimal structural change or deletion in small, reversible steps
5. Run frost-check to prove callers outside the diff remain safe
6. Run the characterization check, test suite, and prune-weeds after the final edit

## Required Evidence

- **Before editing**: Baseline characterization test/snapshot/equivalence output + caller map.
- **After editing**: Passing characterization check and full suite output confirming zero behavior drift.
