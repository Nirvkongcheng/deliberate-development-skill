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
        name_match = re.search(r"(?m)^name: ([a-z0-9-]+)$", metadata)
        if not name_match:
            errors.append("SKILL.md needs a lowercase hyphenated name")
        else:
            name = name_match.group(1)
            if name != skill_dir.name:
                errors.append("SKILL.md name must match the skill directory")
            if len(name) > 64 or name.startswith("-") or name.endswith("-") or "--" in name:
                errors.append("SKILL.md name violates Agent Skills naming rules")
        description_match = re.search(r"(?m)^description: (.+)$", metadata)
        if not description_match or len(description_match.group(1)) > 1024:
            errors.append("SKILL.md needs a useful description no longer than 1024 characters")
        if not re.search(r"(?m)^license: MIT$", metadata):
            errors.append("SKILL.md must declare its bundled MIT license")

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
