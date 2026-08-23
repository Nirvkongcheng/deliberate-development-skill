#!/usr/bin/env python3
"""Validate the portable structure of the deliberate-development skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_REFERENCES = (
    "references/planning-template.md",
    "references/research-protocol.md",
    "references/debugging-and-verification.md",
    "references/preference-file-format.md",
)


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"Missing {skill_file}"]

    try:
        skill_text = skill_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["SKILL.md must be UTF-8 encoded"]

    frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", skill_text, re.DOTALL)
    if not frontmatter:
        errors.append("SKILL.md must start with YAML frontmatter")
    else:
        metadata = frontmatter.group(1)
        if not re.search(r"(?m)^name: deliberate-development$", metadata):
            errors.append("SKILL.md must declare name: deliberate-development")
        if not re.search(r"(?m)^description: .{20,}$", metadata):
            errors.append("SKILL.md needs a useful description")

    for token in ("TODO", "[INSERT", "<your"):
        if token in skill_text:
            errors.append(f"SKILL.md contains unfinished scaffold text: {token}")

    linked_references = set(re.findall(r"\]\((references/[^)#]+\.md)(?:#[^)]+)?\)", skill_text))
    for relative_path in REQUIRED_REFERENCES:
        if relative_path not in linked_references:
            errors.append(f"SKILL.md does not link {relative_path}")
    for relative_path in linked_references:
        if not (skill_dir / relative_path).is_file():
            errors.append(f"Linked reference does not exist: {relative_path}")

    ui_file = skill_dir / "agents" / "openai.yaml"
    if not ui_file.is_file():
        errors.append("Missing agents/openai.yaml")
    else:
        ui_text = ui_file.read_text(encoding="utf-8")
        if 'display_name: "Deliberate Development"' not in ui_text:
            errors.append("openai.yaml needs the expected display name")
        if "$deliberate-development" not in ui_text:
            errors.append("openai.yaml default prompt must name the skill")

    return errors


def main() -> int:
    skill_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate(skill_dir)
    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Skill validation passed: {skill_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
