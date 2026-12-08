---
name: compost
description: >-
  Post-task blameless review that turns friction, misses, or repeated corrections
  into proposed skill and rule edits. Use after completing a task or hitting a
  workflow snag to sort proposed edits into accepted, rejected, and backlog.
  Do NOT use to silently modify skills or rules without explicit user approval.
---

# Compost

Turn friction from a completed run into concrete skill, playbook, or rule
improvements—without blaming the operator or applying edits unapproved.

## Workflow

1. **Collect Run Evidence**
   - Review `field-notes.tsv` (if present), `git diff`, test failures, and any
     places where a skill was awkward, ambiguous, or bypassed.
2. **Identify Root Systemic Gaps**
   - Focus on missing guardrails, unclear triggers, or unverified assumptions—not
     one-off typos.
   - For each candidate edit, name the exact target file (`SKILL.md`, playbook,
     or `rules/AGENTS.md`) and the minimal diff.
3. **Triage Proposals**
   Present proposed edits sorted into three explicit buckets:
   - **Accepted (Proposed for Approval)**: High-leverage, minimal edits ready to apply once the user approves.
   - **Rejected**: Ideas considered and dropped (with a one-line reason why they add noise or bloat).
   - **Backlog**: Valid observations deferred until a recurring pattern confirms the need.
4. **Approval Gate**
   - **Apply nothing without explicit user approval.** Wait for the user to
     confirm which items in **Accepted** to write.
