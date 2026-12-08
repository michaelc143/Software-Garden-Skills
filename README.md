# 🌱 Software Garden Skills

**Software Garden Skills** (`software-garden`) is an Antigravity plugin of `SKILL.md` skills, read-only review subagents, always-on rules, and zero-dependency Python verification scripts designed to make coding agents measurably more deterministic.

## ✨ Core Principles

- **Codebase as the Source of Truth:** Skills rely on live symbol tracing, type definitions, and existing test harnesses rather than stale documentation.
- **Playbook Routing & Verbatim Checklists:** `garden-mode` routes requests to a dedicated playbook (`bug-fix`, `feature`, `refactor`, `investigation`) or `ask` when ambiguous, copying every step verbatim and requiring written reasons for any skipped step.
- **Prove It Works:** Every fix, refactor, or blast-radius check requires observed command output run after the final edit.
- **Lean Context Windows:** Every `SKILL.md` body stays under 150 lines; detailed playbooks and templates live in `references/` and load on demand.

## 🧰 What's Inside

- **`plugin.json`** — Antigravity plugin manifest (`software-garden`) with starter prompts.
- **`rules/AGENTS.md`** — Always-on guardrails (source-of-truth grounding, prove-it-works verification, checkable `"done means..."` thresholds for unattended runs, minimal diffs, anti-slop).
- **`skills/`** — Self-contained `SKILL.md` modules:
  - `garden-mode` — Playbook router (`bug-fix`, `feature`, `refactor`, `investigation`, `ask`) with verbatim checklist enforcement.
  - `greenhouse` — Generates and maintains project-local `.agents/skills/verify-<app>/SKILL.md` runtime checks (never weakens checks to hide bugs).
  - `transplant` — Behavior-preserving refactor/deletion playbook requiring a baseline characterization test, snapshot, or equivalence script before edits.
  - `frost-check` — Blast-radius skill that enumerates external consumers and proves safety by running real code; gates "dead code" claims.
  - `deep-root` — Read-only `how`/`why` investigation with `file:line` traces.
  - `tdd-sprout` — Test-first implementation (Red → Green → Refactor).
  - `prune-weeds` — Dead code, duplication, and anti-slop pruning gated on `transplant` and `frost-check`.
  - `interrogate-plan` — Adversarial design review with caller-first interface sketching.
  - `field-notes` — Append-only TSV decision log (`time`, `phase`, `decision`, `reason`, `evidence`, `result`) and unattended `"done means..."` contract.
  - `compost` — Blameless post-task review sorting proposed skill/rule edits into `accepted`, `rejected`, and `backlog` (requires explicit user approval).
  - `handoff` — Atomic-boundary pause/resume workflow backed by git branch state and `field-notes.tsv`.
- **`agents/`** — Read-only specialized subagents (never edit files):
  - `garden_pruner` — Panel review lead & code-quality reviewer sorting findings into `Act On`, `Consider`, `Noted`, and visible `Dismissed`.
  - `frost_reviewer` — Blast-radius, external caller, and invariant reviewer.
  - `spec_reviewer` — Requirements fidelity and verification-evidence reviewer.
  - `root_investigator` — Read-only codebase archaeologist.
- **`scripts/`** — Zero-dependency Python tooling:
  - `validate_plugin.py` — Validates `plugin.json`, `rules/AGENTS.md`, `skills/*/SKILL.md`, `agents/*.md`, and relative links.
  - `eval_playbooks.py` — Runs 32 routing fixture checks (including ambiguous `ask` cases), playbook checklist/evidence checks, `SKILL.md` line/trigger checks, and 5 planted-defect mutation tests in an isolated temp directory.
  - `skill_graph.py` — Generates a Mermaid dependency graph of skills, references, and subagents.

## 🚀 Quick Start

```bash
# Global Antigravity plugin install (symlink for local development)
ln -s "$(pwd)" ~/.gemini/config/plugins/software-garden

# Or project-scoped install
mkdir -p your-repo/.agents/plugins
cp -r . your-repo/.agents/plugins/software-garden
```

## ✅ Verification & Evals

Clone the repo and run one command to validate structure, routing accuracy, playbook invariants, and mutation detection:

```bash
python3 scripts/validate_plugin.py && python3 scripts/eval_playbooks.py
python3 scripts/skill_graph.py
```

## 🔍 Antigravity Platform Notes

- **Subagent model diversity:** Antigravity `agents/*.md` does not support per-role model IDs (`invoke_subagent` accepts only `inherit`, `flash_lite`, `flash`, or `pro` at call time), so panel review diversifies by **rubric** (`garden_pruner`, `frost_reviewer`, `spec_reviewer`).
- **Unattended runs:** Antigravity uses `/goal` and `/schedule` for unattended or recurring execution; `field-notes` and `rules/AGENTS.md` anchor checkable `"done means..."` thresholds to `/goal` and `/schedule`.
