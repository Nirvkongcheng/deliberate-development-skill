# Deliberate Development Skill

`deliberate-development` is a Codex skill for thoughtful software delivery. It helps an agent convert a request into a concise plan, use current evidence for decisions that can become stale, limit edits to the intended scope, diagnose bugs from evidence, and validate before handoff.

## What it enforces

- A compact development brief before meaningful implementation.
- Current, primary-source research when a decision is time-sensitive.
- Explicit uncertainty, tradeoffs, and questions for material ambiguity.
- Minimal, repository-aware changes instead of opportunistic refactors.
- Evidence-led debugging and delivery-grade validation.
- Workspace-local retention of genuinely repeated user preferences.

The skill does not grant web, repository, or deployment permissions. It uses those capabilities only when they are available and authorized.

## Install

Clone or copy this directory into your Codex skills directory as `deliberate-development`:

```text
~/.codex/skills/deliberate-development/
```

Then invoke it explicitly:

```text
Use $deliberate-development to plan, research, implement, and verify this change.
```

Codex may also select the skill automatically for relevant software-delivery work.

## Structure

```text
SKILL.md                                  Core instructions and routing
agents/openai.yaml                        Codex UI metadata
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
<workspace>/.codex/deliberate-development-preferences.md
```

The file is workspace-local, excludes secrets and one-off details, and can be overridden for a specific task or conversation by the user.

## Validate

The included validator uses only Python's standard library:

```bash
python scripts/validate_skill.py
```

It checks required metadata, reference links, UI metadata, and common unfinished scaffolding. It does not evaluate the quality of an agent's judgment.

## License

This project is released under the [MIT License](LICENSE).
