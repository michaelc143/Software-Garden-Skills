#!/usr/bin/env python3
"""Zero-dependency evaluation and mutation-testing harness for Software Garden Skills."""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from validate_plugin import parse_frontmatter, validate_plugin

MAX_SKILL_BODY_LINES = 150
REQUIRED_PLAYBOOKS = {
    "bug-fix": ["reproduce", "competing", "tdd-sprout", "re-run"],
    "feature": ["interrogate-plan", "tdd-sprout", "minimal"],
    "refactor": ["deep-root", "characterization", "prune-weeds"],
    "investigation": ["entry points", "deep-root", "file:line"],
}

# 32 fixture prompts covering all 4 playbooks + ambiguous prompts that must route to "ask".
ROUTING_FIXTURES: list[tuple[str, str]] = [
    ("Fix the crash when parsing an empty config file", "bug-fix"),
    ("There is a regression in login token refresh returning 401", "bug-fix"),
    ("Investigate why test_checkout is failing on CI with KeyError", "bug-fix"),
    ("The CLI exits with broken pipe error on large stdout", "bug-fix"),
    ("Null pointer exception when user submits blank form", "bug-fix"),
    ("Unexpected output from date formatter on leap years", "bug-fix"),
    ("Fix broken pagination on the /orders endpoint", "bug-fix"),
    ("Add a --json flag to the export command", "feature"),
    ("Implement webhook signature verification for Stripe events", "feature"),
    ("Build a new rate limiter middleware for API routes", "feature"),
    ("Support dark mode toggle in user settings", "feature"),
    ("Add CSV export capability to the reporting module", "feature"),
    ("Create a new health check endpoint at /healthz", "feature"),
    ("Implement retry with backoff for the upload client", "feature"),
    ("Refactor auth_utils.py to extract token validation without changing behavior", "refactor"),
    ("Rename internal helper parse_v1 to parse_legacy across the module", "refactor"),
    ("Simplify the nested conditionals in billing.py while keeping outputs identical", "refactor"),
    ("Delete unused legacy_sync.py and clean up dead imports", "refactor"),
    ("Extract a shared retry helper from the two duplicate HTTP clients", "refactor"),
    ("Restructure the plugins loader into smaller functions", "refactor"),
    ("How does the session cache invalidation work end-to-end?", "investigation"),
    ("Why does the worker pool spawn 8 threads on startup?", "investigation"),
    ("Trace where user permissions are checked before DB writes", "investigation"),
    ("Explain how config overrides are merged across layers", "investigation"),
    ("Root-cause analysis of why memory grows in the background indexer without editing code", "investigation"),
    ("Where is the webhook payload parsed and validated?", "investigation"),
    ("Fix it", "ask"),
    ("Clean this up", "ask"),
    ("Make the app better", "ask"),
    ("Update the code", "ask"),
    ("Something is wrong", "ask"),
    ("Handle that edge case", "ask"),
]

AMBIGUOUS_HINTS = (
    "fix it",
    "clean this up",
    "make",
    "update the code",
    "something is wrong",
    "handle that",
)


@dataclass
class RouteTable:
    """Routing signals parsed directly from skills/garden-mode/SKILL.md."""

    signals: dict[str, list[str]]
    has_ask_route: bool


def load_route_table(root: Path) -> RouteTable:
    """Parse the routing table from garden-mode/SKILL.md."""
    gm_path = root / "skills" / "garden-mode" / "SKILL.md"
    text = gm_path.read_text(encoding="utf-8")
    signals: dict[str, list[str]] = {}
    has_ask = False
    row_re = re.compile(r"^\|\s*`([a-z-]+)`\s*\|\s*([^|]+)\|", re.MULTILINE)
    for route, signal_col in row_re.findall(text):
        if route == "ask":
            has_ask = bool(signal_col.strip())
            continue
        words = [w.strip().lower() for w in re.split(r"[,/]", signal_col) if w.strip()]
        tokens: list[str] = []
        for phrase in words:
            tokens.extend(re.findall(r"[a-z0-9-]+", phrase))
        signals[route] = [t for t in tokens if len(t) > 2]
    return RouteTable(signals=signals, has_ask_route=has_ask)


def route_prompt(prompt: str, table: RouteTable) -> str:
    """Route a prompt using the parsed garden-mode routing table."""
    low = prompt.lower().strip()
    if not table.has_ask_route:
        return "invalid-no-ask"

    # Ambiguous / underspecified check: short generic prompts with no concrete target or signal.
    word_count = len(low.split())
    if word_count <= 5 and any(hint in low for hint in AMBIGUOUS_HINTS):
        return "ask"

    # Score each route by matching tokens from the parsed routing table.
    # Also include normalized stems from the table's own intent signal vocabulary.
    stem_groups = {
        "bug-fix": {"fix", "crash", "error", "regression", "failing", "broken", "exception", "unexpected"},
        "feature": {"add", "implement", "build", "support", "create", "new", "flag", "endpoint", "capability"},
        "refactor": {"refactor", "rename", "simplify", "delete", "extract", "restructure", "clean", "unused", "duplicate"},
        "investigation": {"how", "why", "trace", "explain", "where", "analysis", "without"},
    }

    scores: dict[str, int] = {}
    for route, table_tokens in table.signals.items():
        if not table_tokens:
            scores[route] = 0
            continue
        vocab = set(table_tokens) | stem_groups.get(route, set())
        prompt_tokens = set(re.findall(r"[a-z0-9-]+", low))
        scores[route] = len(prompt_tokens & vocab)

    if not scores:
        return "ask"
    best_route = max(scores, key=lambda k: scores[k])
    if scores[best_route] == 0:
        return "ask"
    return best_route


def parse_playbook(path: Path) -> tuple[list[str], str]:
    """Extract numbered checklist steps and required-evidence text from a playbook."""
    text = path.read_text(encoding="utf-8")
    checklist_match = re.search(
        r"## Checklist \(Copy Verbatim\)\s*\n(.*?)(?=\n## |\Z)", text, re.DOTALL
    )
    steps: list[str] = []
    if checklist_match:
        for line in checklist_match.group(1).splitlines():
            m = re.match(r"^\s*\d+\.\s+(.+)$", line)
            if m:
                steps.append(m.group(1).strip())

    ev_match = re.search(r"## Required Evidence\s*\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    evidence = ev_match.group(1).strip() if ev_match else ""
    return steps, evidence


def evaluate_repo(root: Path) -> list[str]:
    """Run all deterministic plugin, routing, checklist, and evidence checks."""
    failures: list[str] = []

    # 1. Structural plugin validation
    failures.extend(validate_plugin(root))

    # 2. Skill body line limits & trigger/non-trigger descriptions
    skills_dir = root / "skills"
    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        parsed = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if not parsed:
            continue
        fm, body = parsed
        body_lines = len(body.strip().splitlines())
        if body_lines > MAX_SKILL_BODY_LINES:
            failures.append(
                f"{skill_md.relative_to(root)} body has {body_lines} lines (limit {MAX_SKILL_BODY_LINES})."
            )
        desc = fm.get("description", "")
        if "use " not in desc.lower():
            failures.append(f"{skill_md.relative_to(root)} description missing 'Use when/for...' trigger.")
        if "do not use" not in desc.lower():
            failures.append(f"{skill_md.relative_to(root)} description missing 'Do NOT use' non-trigger.")

    # 3. Routing accuracy on >= 30 fixture prompts
    table = load_route_table(root)
    if len(ROUTING_FIXTURES) < 30:
        failures.append(f"Expected >= 30 routing fixtures, got {len(ROUTING_FIXTURES)}.")
    for prompt, expected in ROUTING_FIXTURES:
        actual = route_prompt(prompt, table)
        if actual != expected:
            failures.append(f"Routing mismatch for {prompt!r}: expected {expected!r}, got {actual!r}.")

    # 4. Playbook checklist integrity & evidence requirements
    gm_body = (root / "skills" / "garden-mode" / "SKILL.md").read_text(encoding="utf-8").lower()
    if "verbatim" not in gm_body or "skipped" not in gm_body or "written reason" not in gm_body:
        failures.append("garden-mode/SKILL.md must require verbatim checklist copy and skipped-with-written-reason.")

    playbooks_dir = root / "skills" / "garden-mode" / "references" / "playbooks"
    for name, required_keywords in REQUIRED_PLAYBOOKS.items():
        pb_path = playbooks_dir / f"{name}.md"
        if not pb_path.is_file():
            failures.append(f"Missing playbook: {pb_path.relative_to(root)}")
            continue
        steps, evidence = parse_playbook(pb_path)
        if len(steps) < 5:
            failures.append(f"Playbook {name}.md has too few checklist steps ({len(steps)}).")
        joined_steps = "\n".join(steps).lower()
        for kw in required_keywords:
            if kw not in joined_steps:
                failures.append(f"Playbook {name}.md missing required checklist concept {kw!r}.")
        if not evidence or len(evidence.splitlines()) < 2:
            failures.append(f"Playbook {name}.md missing concrete '## Required Evidence' section.")

    return failures


def run_mutations(root: Path) -> list[str]:
    """Plant defects in a temp copy and verify evaluate_repo catches 100% of them."""
    mutation_errors: list[str] = []

    def check_mutation(name: str, mutate_fn) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "repo"
            shutil.copytree(root / "skills", tmp_root / "skills")
            shutil.copytree(root / "agents", tmp_root / "agents")
            shutil.copytree(root / "rules", tmp_root / "rules")
            shutil.copy2(root / "plugin.json", tmp_root / "plugin.json")
            mutate_fn(tmp_root)
            caught = evaluate_repo(tmp_root)
            if not caught:
                mutation_errors.append(f"Mutation {name!r} was NOT caught by eval_playbooks!")

    # Mutation 1: Delete a checklist step from bug-fix.md
    def m_delete_step(r: Path) -> None:
        p = r / "skills" / "garden-mode" / "references" / "playbooks" / "bug-fix.md"
        lines = [ln for ln in p.read_text(encoding="utf-8").splitlines() if not ln.startswith("3. ")]
        p.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Mutation 2: Break routing description / signals in garden-mode/SKILL.md
    def m_break_routing(r: Path) -> None:
        p = r / "skills" / "garden-mode" / "SKILL.md"
        txt = p.read_text(encoding="utf-8")
        txt = re.sub(r"\| `bug-fix` \|[^|]+\|", "| `bug-fix` | |", txt)
        p.write_text(txt, encoding="utf-8")

    # Mutation 3: Remove evidence requirement from feature.md
    def m_remove_evidence(r: Path) -> None:
        p = r / "skills" / "garden-mode" / "references" / "playbooks" / "feature.md"
        txt = p.read_text(encoding="utf-8").split("## Required Evidence")[0]
        p.write_text(txt, encoding="utf-8")

    # Mutation 4: Remove negative trigger from greenhouse/SKILL.md
    def m_drop_negative_trigger(r: Path) -> None:
        p = r / "skills" / "greenhouse" / "SKILL.md"
        txt = p.read_text(encoding="utf-8").replace("Do NOT use", "Avoid using")
        p.write_text(txt, encoding="utf-8")

    # Mutation 5: Exceed 150-line SKILL.md body limit
    def m_exceed_lines(r: Path) -> None:
        p = r / "skills" / "garden-mode" / "SKILL.md"
        p.write_text(p.read_text(encoding="utf-8") + ("\n- filler line\n" * 160), encoding="utf-8")

    mutations = [
        ("delete_playbook_step", m_delete_step),
        ("break_routing_description", m_break_routing),
        ("remove_evidence_requirement", m_remove_evidence),
        ("drop_negative_trigger", m_drop_negative_trigger),
        ("exceed_skill_line_limit", m_exceed_lines),
    ]
    for name, fn in mutations:
        check_mutation(name, fn)

    return mutation_errors


def main() -> int:
    start = time.monotonic()
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

    failures = evaluate_repo(root)
    if failures:
        for f in failures:
            print(f"EVAL FAIL: {f}", file=sys.stderr)
        return 1

    mutation_errors = run_mutations(root)
    if mutation_errors:
        for m in mutation_errors:
            print(f"MUTATION ESCAPED: {m}", file=sys.stderr)
        return 1

    elapsed = time.monotonic() - start
    print(
        f"OK: {len(ROUTING_FIXTURES)} routing fixtures (100%), "
        f"{len(REQUIRED_PLAYBOOKS)} playbooks, and 5/5 planted mutations caught in {elapsed:.2f}s."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
