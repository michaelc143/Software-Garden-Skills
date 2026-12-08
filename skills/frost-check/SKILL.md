---
name: frost-check
description: >-
  Blast-radius and safety-proof skill. Use before or after modifying shared
  interfaces, schemas, configs, or deleting "dead code" to find what could break
  outside the diff and prove the one fact that makes it safe by running real code.
  Do NOT use for isolated internal edits with no external callers or consumers.
---

# Frost Check

Map what a change could break **outside the diff**, then prove safety by running
real code—not by guessing from static grep alone.

## Workflow

1. **Enumerate External Surfaces**
   - Identify every boundary touched by the diff: public signatures, CLI flags,
     JSON/DB schemas, config keys, environment variables, or exported symbols.
   - Search the entire repo (plus docs, tests, scripts, and configs) for consumers
     and dynamic references (`getattr`, reflection, string keys, entrypoints).
2. **State the Load-Bearing Fact**
   - Name the single concrete invariant that makes the change safe (e.g., "zero
     callers pass 3rd arg", "legacy key is never read at runtime", "fallback
     preserves exit code 0").
3. **Prove It by Running Real Code**
   - Execute the caller's test suite, integration script, or a targeted command
     that exercises the external boundary **after** the final edit.
   - If you cannot run real code across the boundary, report the unverified gap
     explicitly instead of claiming it is safe.

## Dead-Code Gate

Never claim a symbol, file, or branch is "dead code" from a single static `rg`
match alone. Run `frost-check` across dynamic imports, config/CLI dispatchers,
and tests before deleting.
