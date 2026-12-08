#!/usr/bin/env python3
"""Generate a Mermaid skill & subagent graph for Software Garden Skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from validate_plugin import parse_frontmatter

REF_RE = re.compile(r"\b([a-z][a-z0-9_-]*)\b")


def collect_components(root: Path) -> tuple[dict[str, str], dict[str, str], list[tuple[str, str]]]:
    """Collect skills, agents, and cross-references between them."""
    skills: dict[str, str] = {}
    agents: dict[str, str] = {}
    bodies: dict[str, str] = {}

    skills_dir = root / "skills"
    if skills_dir.is_dir():
        for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
            parsed = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if parsed:
                fm, body = parsed
                name = fm.get("name", skill_md.parent.name)
                skills[name] = fm.get("description", "")
                ref_texts = [
                    p.read_text(encoding="utf-8")
                    for p in sorted((skill_md.parent / "references").rglob("*.md"))
                ] if (skill_md.parent / "references").is_dir() else []
                bodies[name] = "\n".join([body, *ref_texts])

    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for agent_md in sorted(agents_dir.glob("*.md")):
            parsed = parse_frontmatter(agent_md.read_text(encoding="utf-8"))
            if parsed:
                fm, body = parsed
                name = fm.get("name", agent_md.stem)
                agents[name] = fm.get("description", "")
                bodies[name] = body

    all_nodes = set(skills) | set(agents)
    edges: list[tuple[str, str]] = []
    for src, body in bodies.items():
        seen: set[str] = set()
        for token in REF_RE.findall(body):
            if token in all_nodes and token != src and token not in seen:
                edges.append((src, token))
                seen.add(token)
    return skills, agents, edges


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    skills, agents, edges = collect_components(root)

    print("```mermaid")
    print("flowchart LR")
    for name in sorted(skills):
        print(f'  {name}["Skill: {name}"]')
    for name in sorted(agents):
        print(f'  {name}["Agent: {name}"]')
    for src, dst in edges:
        print(f"  {src} --> {dst}")
    print("```")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
