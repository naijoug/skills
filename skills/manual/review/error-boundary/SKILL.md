---
name: ng-review-error-boundary
description: Review a concrete error flow for typed classification, cause preservation, retry or fallback ownership and safe public responses. Support full reviews and focused PR comments.
---

# Error boundary review

Start with a concrete module, diff, design or error flow. General exception
syntax, unrelated test failures and broad API design are separate tasks. Inspect
the available target first. If necessary ask only for missing evidence that
would change the findings. Never invent code, locations, logs or test results.

## Trace each failure

Follow a dependency failure through the adapter, service and caller to the
public response and operator diagnostics. Consider handlers, workers and CLIs
as applicable. For language-specific checks see [probes](references/language-probes.md).

| Priority | Decision to check |
| --- | --- |
| P0 | Do public codes and messages stay stable without exposing SQL state, indexes, hostnames, internal paths, driver text, stacks or credentials? |
| P1 | Can the caller distinguish transient, missing, conflicting, user-correctable and unknown failures without parsing strings? Who owns retry budgets, backoff, exhaustion and approved degradation? Escalate unknown failures with context. |
| P2 | Does the type or documented contract distinguish failure from a normal empty result? Check ambiguous sentinels, generic throws and lost causes. Preserve operation context and the original cause in protected diagnostics. Look for missing failure-path tests. |
| P3 | Are policy settings observable and adjustable when needed? |

## Deliver the requested format

- **Full review.** Name the scope and callers. Map failures before broad
  refactoring advice using the columns `底层错误`, `领域错误`, `调用方动作`,
  `重试/降级策略`, `对外消息`, `证据/测试`. Tie findings to evidence,
  priority, risk, a concrete fix and tests for classification, recovery,
  redaction and cause preservation.
- **PR comments only.** Give one to three supported comments, grouped by
  owner and fix. Include location, evidence, risk, expected behavior and
  suggested tests in each. Omit the full table. If there is no supported
  issue, say so. If evidence is missing, identify the gap without expanding
  the deliverable.

For worked examples see [sample output](references/sample-review-output.md).
For authoring or selection checks see [maintenance](references/maintenance.md),
[trigger examples](references/trigger-examples.md) and [near misses](references/near-miss-eval.md).
