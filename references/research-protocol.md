# Research Protocol

Read this before research that affects a technical, product, security, legal, financial, or time-sensitive decision.

## Decide whether research is needed

Research when the fact, API, dependency, support status, price, policy, recommendation, or data may have changed. Repository-local facts should be inspected locally first. Stable, well-established concepts normally do not need web research.

## Gather evidence

1. Write the decision to be made and the minimum evidence needed.
2. Prefer official documentation, release notes, standards, vendor status pages, and original papers or announcements.
3. Use secondary sources only for context or where a primary source is unavailable; label their limitations.
4. Record version, release date, compatibility range, or retrieval date when it changes the conclusion.
5. Stop once evidence is sufficient to choose safely. Do not browse for its own sake.

## Report the result

Use a short Markdown section:

```markdown
### Current evidence
- **Fact:** <claim> — [source](https://example.com), <version/date if useful>.
- **Inference:** <how the evidence changes the recommendation>.
- **Caveat:** <remaining uncertainty or constraint>.
```

Never present an inference as a source fact. Never imply that an inaccessible, paywalled, blocked, or unsearched source was checked.

## Safety and boundaries

Follow site terms, robots directives where applicable, access controls, rate limits, and privacy requirements. Do not use credentials outside their intended scope. Do not collect or expose private data when public metadata or an aggregate result is sufficient.
