---
name: deep-root
description: >-
  Deep codebase investigation skill (how/why/teach). Use when the user asks how
  a feature or module works, why a behavior occurs, or before modifying unfamiliar
  code where runtime flow, types, and invariants must be mapped from source.
  Do NOT use when the user wants code edited or bugs fixed directly (use garden-mode).
---

# Deep Root Investigation

Map how the system actually works from live source code—never from memory, stale docs, or guesses.

## Workflow

1. **Locate Entry Points**
   - Search with `rg -n` for route handlers, CLI commands, exported symbols, or error strings.
   - Record exact `file:line` coordinates for every hop.

2. **Trace Data & Control Flow**
   - Read only the relevant function/class ranges (`StartLine`–`EndLine`) rather than whole large files.
   - Follow types, interfaces, state mutations, and side effects across boundaries.
   - Distinguish **confirmed** behavior (lines directly read) from **inferred** behavior (explicitly labeled as inferred).

3. **Identify Invariants & Coupling**
   - Note assumptions the code relies on (ordering, nullability, locks, env vars, schema versions).
   - Check existing tests to see what is currently asserted vs. untested.

## Output Format

Deliver a concise, grounded brief:

- **Summary**: 2–3 sentences answering the "how" or "why".
- **Execution Path**: Numbered trace with clickable `[symbol](file:///abs/path#L10-L25)` links.
- **Key Invariants & Risks**: Concrete constraints any future edit must preserve.
- **Unverified / Open Questions**: Anything not directly observed in files read.
