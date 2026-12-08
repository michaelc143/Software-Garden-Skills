# Playbook: Bug Fix

Use for broken behavior, regressions, failing tests, or runtime errors.

## Checklist (Copy Verbatim)

1. Frame contract: state the observed bug, expected behavior, and exact repro command
2. Reproduce the bug live and capture the failing output before editing
3. Investigate root cause and rule out at least one competing cause with file:line evidence
4. Write or update a failing test via tdd-sprout and observe it fail for the expected reason
5. Implement the minimal fix grounded in live repository types
6. Re-run the original reproduction command and confirm the bug no longer occurs
7. Run the relevant test suite, linter, and prune-weeds after the final edit

## Required Evidence

- **Before fix**: Failing repro output + `file:line` root-cause trace + ruled-out alternative.
- **After fix**: Passing output of the original repro command **and** the project checks run after the final edit.
