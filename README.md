# Deliberate Development Skill

[简体中文](README.zh-CN.md)

`deliberate-development` is a vendor-neutral [Agent Skills](https://agentskills.io) package for thoughtful software delivery. It helps an agent convert a request into a concise plan, use current evidence for decisions that can become stale, limit edits to the intended scope, diagnose bugs from evidence, and validate before handoff.

## What it enforces

- A compact development brief before meaningful implementation.
- Current, primary-source research when a decision is time-sensitive.
- Explicit uncertainty, tradeoffs, and questions for material ambiguity.
- Minimal, repository-aware changes instead of opportunistic refactors.
- Evidence-led debugging and delivery-grade validation.
- Workspace-local retention of genuinely repeated user preferences.

The skill does not grant web, repository, or deployment permissions. It uses those capabilities only when they are available and authorized.

## Install

Use the complete `deliberate-development` directory with any agent host that supports the Agent Skills format. Each host chooses its own skill-discovery location, so follow that host's installation instructions or load `SKILL.md` directly.

```text
deliberate-development/
├── SKILL.md
├── references/
└── scripts/
```

The package follows the open format: `SKILL.md` has required YAML frontmatter and Markdown instructions; references and scripts are optional, portable resources. See the [Agent Skills specification](https://agentskills.io/specification).

## Structure

```text
SKILL.md                                  Agent Skills metadata and routing
references/planning-template.md           Compact development-brief template
references/research-protocol.md           Current-evidence workflow
references/debugging-and-verification.md  Bug-fix and validation workflow
references/preference-file-format.md      Durable preference-file format
scripts/validate_skill.py                 Portable structural validator
examples/                                 Representative output shapes
```

Read the references only when the corresponding task needs them; `SKILL.md` directs that routing.

## Durable preferences

After a user repeats a substantively similar instruction twice, the skill records the normalized preference in:

```text
<workspace>/.deliberate-development-preferences.md
```

The file is workspace-local, excludes secrets and one-off details, and can be overridden for a specific task or conversation by the user.

## Validate

The included validator uses only Python's standard library:

```bash
python scripts/validate_skill.py
```

It checks Agent Skills metadata conventions, reference links, and common unfinished scaffolding. It does not evaluate the quality of an agent's judgment.

## License

This project is released under the [MIT License](LICENSE).
