# 🌱 Software Garden Skills

**Software Garden Skills** (`software-garden`) is a modular Antigravity plugin of agent skills, subagents, rules, and deterministic guardrails designed to help AI coding agents tend, prune, and grow healthy codebases.

Built natively for **Google Antigravity** (while remaining portable via the open `SKILL.md` standard), this repository treats software engineering as continuous gardening—combining structured workflows with executable verification so agents pull "weeds" (dead code, anti-patterns, regressions) while keeping the codebase as the single source of truth.

## ✨ Core Principles

- **Codebase as the Source of Truth:** Skills rely on live symbol tracing, type definitions, and existing test harnesses rather than stale documentation.
- **Deterministic Guardrails:** Every creative or refactoring workflow is paired with automated verification (linters, type checking, and TDD) to prevent hallucinations and regressions.
- **Lean Context Windows:** Modular skill routing and progressive disclosure keep agent context focused only on the tools and APIs needed for the task at hand.
- **Agent-Agnostic Portability:** Built on the open `SKILL.md` standard so skills work natively as an Antigravity plugin or drop cleanly into `.agents/skills/`, `.github/skills/`, or `.claude/skills/`.

## 🧰 What's Inside

- **`plugin.json`** — Antigravity plugin manifest (`software-garden`) with starter prompts.
- **`rules/AGENTS.md`** — Always-on engineering guardrails (source-of-truth grounding, prove-it-works verification, minimal diffs, anti-slop).
- **`skills/`** — Self-contained `SKILL.md` modules:
  - `garden-mode` — Central workflow orchestrator from framing the contract to verified proof.
  - `deep-root` — Deep codebase investigation (`how`/`why`) with `file:line` traces.
  - `tdd-sprout` — API-grounded, test-first implementation (Red → Green → Refactor).
  - `prune-weeds` — Dead code, duplication, and AI-bloat removal.
  - `interrogate-plan` — Adversarial design & edge-case review before coding.
- **`agents/`** — Specialized subagents:
  - `garden_pruner` — Senior diff & code-quality reviewer.
  - `root_investigator` — Read-only codebase archaeologist.
- **`scripts/`** — Zero-dependency Python tooling:
  - `validate_plugin.py` — Validates `plugin.json`, `rules/AGENTS.md`, `skills/*/SKILL.md`, `agents/*.md`, and relative links.
  - `skill_graph.py` — Generates a Mermaid dependency graph of skills and subagents.

## 🚀 Quick Start

### Install as an Antigravity Plugin

Link or copy this repository into your global Antigravity plugins directory (or your project's `.agents/plugins/`):

```bash
# Global install (symlink for live local development)
ln -s "$(pwd)" ~/.gemini/config/plugins/software-garden

# Or project-scoped install
mkdir -p your-repo/.agents/plugins
cp -r . your-repo/.agents/plugins/software-garden
```

### Use Individual Skills (Portable `SKILL.md`)

```bash
# For Antigravity / generic .agents workspaces
cp -r skills/<skill-name> your-repo/.agents/skills/

# For GitHub Copilot / Claude Code
cp -r skills/<skill-name> your-repo/.github/skills/
cp -r skills/<skill-name> your-repo/.claude/skills/
```

## ✅ Validation

Run the zero-dependency plugin validator and skill graph generator:

```bash
python3 scripts/validate_plugin.py
python3 scripts/skill_graph.py
```
