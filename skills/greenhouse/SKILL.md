---
name: greenhouse
description: >-
  Project-local runtime verification generator and maintainer. Use when the user
  wants to create a `verify-<app>` skill that launches, health-checks, exercises,
  and cleans up an app, or when an existing `verify-<app>` skill needs updating
  after legitimate app changes. Do NOT use for writing unit tests (use tdd-sprout)
  or masking a failing check by weakening verification assertions.
---

# Greenhouse

Generate and maintain a project-local `.agents/skills/verify-<app>/SKILL.md`
that proves runtime behavior end-to-end instead of trusting a green build alone.

## Mode 1: Generate `verify-<app>`

1. **Inspect the App**: Read `package.json`, `pyproject.toml`, `Makefile`, or
   entrypoint scripts to find the real start command, port/URL, health endpoint,
   and state/temp artifacts.
2. **Scaffold `.agents/skills/verify-<app>/SKILL.md`** using
   [verify-template.md](./references/verify-template.md), covering five required phases:
   - **Launch**: Start the app or service and record the exact PID/handle started.
   - **Health Check**: Poll the readiness endpoint or CLI `--version`/status with a bounded timeout.
   - **Drive Changed Behavior**: Execute the real user/API/CLI flow modified by the task.
   - **Capture Evidence**: Save observed status codes, response payloads, logs, or screenshots.
   - **Scoped Cleanup**: Stop and delete **only** processes, containers, or temp files started by this verification run. Never kill pre-existing user processes.
3. **Dry-Run**: Execute the generated `verify-<app>` steps once to confirm they pass cleanly.

## Mode 2: Maintain `verify-<app>`

Update `.agents/skills/verify-<app>/SKILL.md` **only** when a legitimate app change
alters routes, CLI flags, ports, or expected schema.

- **Legitimate update**: Check `git diff` / commit intent, verify the new app contract in source, update the corresponding step, and re-run `verify-<app>`.
- **Prohibited**: Never weaken an assertion, remove a failing check, or rewrite expected output to hide a real regression. If `verify-<app>` fails because the app broke, stop and route to `bug-fix`.
