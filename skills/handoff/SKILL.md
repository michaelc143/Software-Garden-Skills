---
name: handoff
description: >-
  Session handoff skill for pausing at an atomic boundary and resuming cleanly.
  Use when pausing multi-step work to write a structured resume note, or when
  resuming from an existing branch and field-notes decision log. Do NOT use for
  completed tasks (use compost) or initial planning (use interrogate-plan).
---

# Handoff

Pause only at an atomic boundary, and resume from verified state—never memory.

## Mode 1: Pause at an Atomic Boundary

1. **Reach a Clean Boundary**: Finish the current small step so tests either pass
   or fail on a single known reproduction, and commit or cleanly stage WIP on the
   feature branch (never `main`).
2. **Write the Resume Note** (e.g., `.garden/handoff.md` or user-facing summary):
   - **Branch & Commit**: `git branch --show-current` and `git rev-parse --short HEAD`.
   - **Checkable Done Means**: Exact command(s) and pass criteria remaining.
   - **Completed vs. Next Step**: Verbatim checklist status from `garden-mode`.
   - **Decision Log**: Link to `field-notes.tsv` (decisions, skipped steps, evidence).
   - **Last Observed Output**: Exact pass/fail command output before pausing.

## Mode 2: Resume from Branch + Decision Log

1. **Inspect State First**: Run `git status`, `git log -n 5 --oneline`, and read
   the resume note plus `field-notes.tsv` before touching any file.
2. **Re-Verify Baseline**: Run the last recorded check command to confirm the
   workspace matches the handoff state.
3. **Continue Verbatim**: Restore the remaining checklist steps into `update_steps`
   and continue from the next `pending` item.
