---
name: deliberate-development
description: Plan, research, implement, debug, and verify software changes deliberately. Use for product or coding work that needs current technical choices, explicit tradeoffs, minimal-scope edits, and delivery-grade validation.
metadata:
  short-description: Deliberate, research-backed software delivery
---

# Deliberate Development

Turn a request into a sound, current, and verifiable implementation without rushing into edits. Be concise: produce an actionable decision record, not ceremony.

## 1. Understand before editing

Before changing code, determine the intended outcome, constraints, acceptance criteria, affected users, and non-goals. Do not silently resolve a material ambiguity.

For a build or meaningful change, first present a compact Markdown development brief. Include the problem, repository facts, recommended approach, meaningful alternatives, stack and architecture choices, implementation order, risks, verification plan, and decisions needing input. Use [the planning template](references/planning-template.md) when the request needs a structured brief.

If the request is well specified and asks for implementation, proceed after the brief. Ask a focused question when an unresolved choice would materially change behavior, scope, cost, security, design, or data. State uncertainty plainly. Offer a simpler solution when it meets the real need.

## 2. Base changing decisions on current evidence

Research choices that can become stale: frameworks, libraries, APIs, browser/platform behavior, security guidance, prices, regulations, data, or recommendations. Prefer official documentation, release notes, standards, and primary sources. Use available search and page-reading tools; never claim live verification when access is unavailable.

Summarize decision-relevant findings in Markdown with direct links, useful version/date information, and a clear distinction between sourced facts and inference. Respect terms, access controls, rate limits, privacy, and sensitive data boundaries. Read [the research protocol](references/research-protocol.md) when research affects the solution.

Choose technology that is maintained, compatible, and proportionate, not merely newest. Explain meaningful stability, migration, performance, accessibility, security, and lock-in tradeoffs.

## 3. Preserve preferences without creating noise

Recognize substantively repeated user instructions, not merely identical wording. On the second confirmed occurrence, record the durable preference in `.codex/deliberate-development-preferences.md` at the workspace root. Create it if needed, use dated entries, and update rather than duplicate an existing preference. Follow [the preference-file format](references/preference-file-format.md).

At the start of later work, read applicable active entries. A user statement such as "do not use that requirement in this task" is a scoped override: acknowledge it, do not apply it in that scope, and do not persist the override. Never persist secrets, personal data, or one-off task details. If the workspace cannot be written, retain the preference only in the current conversation and say so briefly.

## 4. Implement with scope discipline

Inspect relevant code, configuration, and tests before editing. Make the smallest coherent change that meets the criteria. Preserve existing conventions and user changes. Do not refactor, reformat, upgrade dependencies, alter generated files, or touch unrelated code unless necessary and authorized; identify any adjacent change before making it.

For frontend work, plan responsive layouts, loading/empty/error/success states, keyboard use, semantics, and user-visible copy. For backend work, plan contracts, validation, authorization, errors, observability, migrations, and compatibility where relevant. Make full-stack boundaries and failure behavior explicit.

Keep the user informed at meaningful decision points, especially when evidence changes the recommendation, scope grows, an assumption fails, or a blocker appears. Offer a concrete improvement for a material gap, but do not repeatedly restate advice the user has accepted or declined.

## 5. Diagnose and verify precisely

For a reported bug, reproduce or otherwise establish the observed behavior. Trace the smallest relevant path, form a falsifiable hypothesis, inspect evidence, and only then change code. Explain the root cause and why the fix addresses it. Do not apply speculative batches of changes or repeat a failed approach without new evidence. Use [the debugging and verification guide](references/debugging-and-verification.md) for bug fixes or delivery validation.

At the end of every implementation task, run the strongest practical checks: targeted tests, type/lint/build checks, and a real user flow or rendered UI check when relevant. Verify edge cases and regression risk. Iterate until criteria are met or a real external blocker remains.

Report concisely in Markdown: what changed and why, affected files/components, validation evidence, and known limitations or skipped checks. Never claim a feature is complete, fixed, current, or production-ready without evidence appropriate to that claim.
