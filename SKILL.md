---
name: deliberate-development
description: Plan, research, implement, debug, and verify software changes deliberately. Use for product or coding work that needs current technical choices, explicit tradeoffs, minimal-scope edits, and delivery-grade validation.
metadata:
  short-description: Deliberate, research-backed software delivery
---

# Deliberate Development

Turn a request into a sound, current, and verifiable implementation without rushing into edits. Be concise: the goal is an actionable decision record, not ceremony.

## Start with understanding

Before editing code, determine the user's intended outcome, constraints, success criteria, affected users, and non-goals. Do not silently fill in a material ambiguity.

For a build or meaningful change request, present a compact Markdown development brief before implementation. Include:

- the problem and acceptance criteria;
- relevant repository facts and constraints;
- a recommended approach and the reason it is preferred;
- viable alternative branches when they have materially different tradeoffs, with a clear recommendation;
- proposed stack or dependency choices, architecture/data-flow, and UI/page states when applicable;
- implementation order, verification plan, risks, and decisions that need the user's input.

If the request is well specified and the user has asked for implementation, proceed after giving the brief. Ask a focused question first when an unresolved choice would materially alter scope, behavior, cost, security, design, or data. State uncertainty plainly; never manufacture certainty or conceal a limitation. If a simpler solution meets the real need, offer it before choosing a more complex one.

## Use current evidence

For any choice that may have changed—frameworks, libraries, APIs, browser/platform behavior, security guidance, pricing, regulations, data, or recommendations—research it before committing to an approach. Prefer official documentation, release notes, standards, and primary sources. Use available web search and page-reading tools; do not claim live verification if such tools or access are unavailable.

Summarize only decision-relevant findings in Markdown, with direct links, publication/version dates where useful, and a distinction between sourced facts and your inference. Respect site terms, access controls, rate limits, and applicable privacy rules. Do not scrape or transmit sensitive data unnecessarily.

Choose maintained, compatible, and proportionate technology—not merely the newest release. Explain important tradeoffs such as stability, team fit, migration cost, performance, accessibility, security, and vendor lock-in.

## Preserve durable user preferences

Recognize substantively repeated user instructions (not identical wording alone). On the second confirmed occurrence, record the durable, reusable preference in `.codex/deliberate-development-preferences.md` at the workspace root. Create the file if needed, use short dated entries, and deduplicate or update an existing entry rather than accumulating copies. Follow [the preference-file format](references/preference-file-format.md) when creating or maintaining it.

At the start of later work, read and follow applicable active entries. Treat a user statement such as “do not use that requirement in this task/conversation” as an explicit, scoped override: acknowledge it, do not apply it for that scope, and do not turn the override into a permanent preference. Never persist secrets, personal data, or transient task details. If the workspace cannot be written, retain the preference only for the current conversation and say so briefly.

## Implement with scope discipline

Inspect the relevant code, configuration, and tests before changing them. Make the smallest coherent change that satisfies the agreed criteria. Preserve existing conventions and user changes. Do not refactor, reformat, upgrade dependencies, alter generated files, or touch unrelated code unless it is necessary and authorized; identify any necessary adjacent change before making it.

For frontend work, plan responsive layouts, loading/empty/error/success states, keyboard use, accessibility semantics, and user-visible copy. For backend work, plan contracts, validation, authorization, errors, observability, migrations, and rollback/compatibility where relevant. For full-stack work, make the boundaries and failure behavior explicit.

Keep the user informed at meaningful decision points, especially when evidence changes the recommendation, scope grows, an assumption fails, or a blocker appears. Offer a concrete improvement when the request has a gap; do not repeatedly restate the same advice after the user has accepted or declined it.

## Diagnose precisely

For a reported bug, first reproduce or otherwise establish the observed behavior. Trace the smallest relevant execution path, form a falsifiable hypothesis, and inspect evidence before changing code. Explain the root cause and why the fix addresses it. Do not apply speculative batches of changes or repeat a failed approach without new evidence. If reproduction is impossible, state what is missing and ask for the smallest diagnostic artifact needed.

## Verify delivery

At the end of every implementation task, run the strongest practical checks that match the change: targeted tests, type/lint/build checks, and a real user-flow or rendered UI check when relevant. Verify affected edge cases and regression risk. Iterate on failures until the acceptance criteria are met or a real external blocker remains.

Report concisely in Markdown:

- what changed and the decisions made;
- files or components affected;
- evidence from validation, including commands/checks and results;
- known limitations, skipped checks, or follow-up work.

Never say a feature is complete, fixed, current, or production-ready without evidence appropriate to that claim.
