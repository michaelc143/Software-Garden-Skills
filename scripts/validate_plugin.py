#!/usr/bin/env python3
"""Zero-dependency validator for Antigravity plugin structure and manifests."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ALLOWED_PLUGIN_FIELDS = {
    "name",
    "description",
    "logo",
    "suggestedPrompts",
    "displayName",
    "version",
    "author",
    "homepage",
    "repository",
    "disabled",
}

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\.\.?/[^)#]+)(?:#[^)]*)?\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    """Extract simple key-value YAML frontmatter without third-party packages."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None

    data: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    def flush() -> None:
        if current_key is not None:
            data[current_key] = " ".join(part.strip() for part in buf if part.strip()).strip("\"'")

    for line in lines[1:end_idx]:
        if not line.startswith((" ", "\t")) and ":" in line:
            flush()
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            buf = [] if val in (">-", ">", "|", "|-") else [val]
        elif current_key is not None:
            buf.append(line)
    flush()
    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def validate_plugin(root: Path) -> list[str]:
    """Validate plugin.json, rules, skills, and agents under root."""
    errors: list[str] = []
    manifest_path = root / "plugin.json"
    if not manifest_path.is_file():
        return ["Missing required plugin.json at repository root."]

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in plugin.json: {exc}"]

    if not isinstance(manifest, dict):
        return ["plugin.json must be a JSON object."]

    unknown = set(manifest.keys()) - ALLOWED_PLUGIN_FIELDS
    if unknown:
        errors.append(f"Unknown top-level fields in plugin.json: {sorted(unknown)}")

    name = manifest.get("name", "")
    if not isinstance(name, str) or not KEBAB_RE.match(name):
        errors.append(f"plugin.json 'name' must be lowercase kebab-case, got: {name!r}")

    prompts = manifest.get("suggestedPrompts", [])
    if prompts:
        if not isinstance(prompts, list) or len(prompts) > 3:
            errors.append("plugin.json 'suggestedPrompts' must be a list of at most 3 strings.")

    rules_file = root / "rules" / "AGENTS.md"
    if rules_file.is_file():
        rules_text = rules_file.read_text(encoding="utf-8")
        if rules_text.lstrip().startswith("---"):
            errors.append("rules/AGENTS.md must be plain markdown with no YAML frontmatter.")

    skills_dir = root / "skills"
    if skills_dir.is_dir():
        for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"Skill directory '{skill_dir.name}' is missing SKILL.md.")
                continue
            parsed = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if parsed is None:
                errors.append(f"{skill_md.relative_to(root)} is missing YAML frontmatter.")
                continue
            fm, body = parsed
            if fm.get("name") != skill_dir.name:
                errors.append(
                    f"{skill_md.relative_to(root)} frontmatter name {fm.get('name')!r} "
                    f"does not match directory '{skill_dir.name}'."
                )
            if not fm.get("description"):
                errors.append(f"{skill_md.relative_to(root)} is missing frontmatter 'description'.")
            for match in LINK_RE.finditer(body):
                target = (skill_dir / match.group(1)).resolve()
                if not target.exists():
                    errors.append(
                        f"{skill_md.relative_to(root)} has broken relative link: {match.group(1)}"
                    )

    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for agent_md in sorted(agents_dir.glob("*.md")):
            parsed = parse_frontmatter(agent_md.read_text(encoding="utf-8"))
            if parsed is None:
                errors.append(f"{agent_md.relative_to(root)} is missing YAML frontmatter.")
                continue
            fm, _ = parsed
            if not fm.get("name"):
                errors.append(f"{agent_md.relative_to(root)} is missing frontmatter 'name'.")
            if not fm.get("description"):
                errors.append(f"{agent_md.relative_to(root)} is missing frontmatter 'description'.")

    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate_plugin(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: {root.name} passed all plugin validation checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
