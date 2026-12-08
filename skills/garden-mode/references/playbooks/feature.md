# Playbook: Feature

Use for adding new behavior, endpoints, CLI flags, skills, or capabilities.

## Checklist (Copy Verbatim)

1. Frame contract: state requirements, boundaries, and checkable done criteria
2. Run interrogate-plan to validate premise, caller-first types, and edge cases
3. Inspect existing code and test harness via deep-root before designing changes
4. Plant a failing test via tdd-sprout specifying the new behavior and observe it fail
5. Implement the minimal feature reusing existing repository helpers
6. Run frost-check on callers, schemas, or configs outside the diff if boundaries changed
7. Run the relevant test suite, linter, and prune-weeds after the final edit

## Required Evidence

- **Before coding**: Caller-first interface/plan check + observed failing test (Red).
- **After coding**: Passing test and check output observed after the final edit, plus `frost-check` proof if boundaries changed.
