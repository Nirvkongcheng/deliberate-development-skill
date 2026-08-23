# Development Brief Template

Use this template for feature work, redesigns, integrations, or any change whose approach is not obvious. Omit sections that do not affect the decision; keep the final brief compact.

```markdown
## Development Brief

### Goal
- Problem:
- Users and outcome:
- Acceptance criteria:
- Non-goals:

### Evidence and constraints
- Relevant repository facts:
- External constraints or assumptions:

### Options
| Option | Benefits | Costs / risks | Recommendation |
| --- | --- | --- | --- |
| Recommended approach | | | Yes |
| Alternative, if material | | | No / conditional |

### Proposed design
- Stack and dependencies:
- Architecture and data flow:
- UI states or API contracts, when applicable:

### Delivery plan
1.
2.
3.

### Verification
- Checks:
- User-flow or rendered validation:
- Risks and open decisions:
```

Rules:

- Recommend one option unless the user must choose.
- Do not invent repository facts. Label assumptions and ask when an assumption is material.
- Treat tables and diagrams as optional: use them only when they clarify a real comparison or flow.
- Do not turn a short, unambiguous maintenance request into a long planning exercise.
