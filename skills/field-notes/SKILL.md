---
name: field-notes
description: >-
  TSV decision log and unattended-run audit skill. Use during multi-phase tasks
  or unattended runs (/goal, /schedule) to record every key decision, reason,
  evidence artifact, and outcome in a single-line-per-entry TSV log. Do NOT use
  for trivial one-step edits or as a substitute for running tests.
---

# Field Notes

Maintain a verifiable, append-only TSV decision log and enforce checkable finish
conditions on unattended runs.

## TSV Log Format

Write one tab-separated line per decision (no multi-line cells; replace tabs/newlines
with spaces) using the header in [schema.md](./references/schema.md):

`time	phase	decision	reason	evidence	result`

Store the log at `.garden/field-notes.tsv` in the workspace (or in the session
scratch directory if the repo should stay clean).

## Unattended Run Rule (`/goal`, `/schedule`)

Antigravity has no `/loop` command; unattended or recurring runs use `/goal` or
`/schedule`. Before starting an unattended run:

1. Write a checkable **`done means...`** threshold (exact command + exit code or
   metric that must hold, e.g., `pytest` exits 0 and `validate_plugin.py` exits 0).
2. Log each phase transition, skipped step (with reason), and verification command
   in `field-notes.tsv`.
3. Stop and report the exact blocker if the threshold cannot be met—never weaken
   the `"done means..."` condition mid-run.
