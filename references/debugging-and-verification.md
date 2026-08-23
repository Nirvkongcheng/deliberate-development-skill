# Debugging and Verification Guide

Read this for user-reported bugs, risky changes, or final delivery verification.

## Debugging loop

1. Record the expected result, actual result, scope, environment, and reproduction steps.
2. Reproduce the failure or explain exactly why reproduction is not yet possible.
3. Inspect the narrowest relevant path: inputs, state, boundary, logs, and recent change.
4. Write a falsifiable hypothesis and test it with the smallest useful observation.
5. Implement the smallest fix supported by the evidence.
6. Re-run the original reproduction, then test the nearby regression surface.

Ask for the smallest missing artifact (error text, minimal reproduction, environment/version, or trace) when evidence is insufficient. Do not make a batch of unrelated speculative edits.

## Verification matrix

Choose checks proportional to the change:

| Change | Expected evidence |
| --- | --- |
| Logic or regression fix | Focused test plus original reproduction |
| Typed application code | Targeted test and type check |
| UI behavior | Rendered or interactive user-flow check, including relevant states |
| API or data contract | Request/response checks, validation and error cases |
| Dependency or platform change | Compatibility, build, and affected-flow checks |
| Security-sensitive change | Authorization and negative-path checks; specialist review when warranted |

Report commands/checks actually run and their result. Clearly state a skipped check and why it was not possible. Do not mark work complete solely because code compiles.
