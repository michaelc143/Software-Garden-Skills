# Template: `.agents/skills/verify-<app>/SKILL.md`

Replace `<app>` and bracketed placeholders from live repository files.

```markdown
---
name: verify-<app>
description: >-
  End-to-end runtime verification for <app>. Use after modifying <app> to
  launch it, verify health, exercise changed behavior, capture evidence, and
  clean up test-created resources. Do NOT use as a substitute for unit tests.
---

# Verify <app>

## 1. Launch
- Start command: `[exact command from repo]`
- Record PID / temp dir created by this run: `[e.g., VERIFY_PID=$!, TMP_DIR=...]`

## 2. Health Check
- Poll `[health URL or CLI readiness check]` with bounded timeout (e.g., 15s max).
- Abort and dump startup logs if readiness fails.

## 3. Drive Changed Behavior
- Execute `[exact curl / CLI / browser flow exercising the changed feature]`.
- Assert `[expected HTTP status, output, or state transition]`.

## 4. Capture Evidence
- Record exact command, exit code, and observed output/log snippet.

## 5. Scoped Cleanup
- Terminate **only** `VERIFY_PID` and remove **only** `TMP_DIR` created in Step 1.
- Never run `killall`, `pkill -f`, or delete pre-existing workspace data.
```
