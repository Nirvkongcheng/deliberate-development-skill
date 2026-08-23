# Durable Preference File Format

Use this file only when maintaining `.deliberate-development-preferences.md` at a workspace root.

Keep the file concise and human-editable. Use this format:

```markdown
# Deliberate Development Preferences

User-scoped durable preferences for this workspace. Last reviewed: YYYY-MM-DD.

## Active

- YYYY-MM-DD — Preference stated twice: <normalized, actionable instruction>

## Retired

- YYYY-MM-DD — <former instruction> — superseded by <reason or replacement>
```

Rules:

- Record a preference only after a second confirmed, substantively similar request.
- Normalize the instruction without changing its intent. Keep exceptions and scope.
- Update an active entry when the user refines it; move a permanently replaced entry to **Retired**.
- A task- or conversation-only opt-out is not retired and is not written to this file.
- Do not record credentials, private content, one-off deliverable details, or assumptions made by the agent.
