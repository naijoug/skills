---
name: ng-review-agent-release-gate
description: Assess release readiness or a public launch claim against versioned evidence, verified behavior and existing authorization. Use for release reviews, not routine deployment.
---

# Release Evidence Review

Produce an evidence-backed release decision for the version, environment and
intended audience. A review does not authorize deployment or announcement.
The existing ID remains stable for installed callers.

## Select the scope

- Reachability versus verified behavior versus public launch authority: read
  [launch status](references/launch-status.md). Use this mode for ordinary apps too.
- An AI agent's evaluations, tool permissions and rollout controls: read
  [agent controls](references/quick-reference.md).
- Need a detailed report example: read [filled example](references/filled-example.md).

Use only the applicable mode. Collect the release identity, requested claim,
actual check results and existing authority. Read dirty diffs when needed to
identify the release; uncommitted work does not by itself prevent read-only review.
Do not mix evidence from different revisions or environments.

## Decide and deliver

Use the project's release contract. Mark absent components as not applicable
with a reason; do not require retrieval, tool schemas or ADR templates for an
application that does not use them. Missing required evidence is not a pass.

- Pass: evidence supports the requested scope and applicable controls.
- Warn: only a named subset is supported; state restrictions and upgrade evidence.
- Block: a required condition fails on an enabled path; state the re-entry check.

For a restricted rollout, name the observed condition that requires rollback or
further restriction and the responsible owner when known. A documented rollback
plan is different from an exercised rollback.

Accept existing authorization within its scope. Missing authority blocks only
the affected external action; complete the review and authorized local work.
Do not invent signoff filenames, magic phrases or new guard scripts. If the task
changes a real publish guard, test relevant allow/deny behavior in isolation.

Report version/environment, supported claims, actual checks, authorized audience,
remaining gaps and next action. Use a short result when a full field map adds no
value. For public-safe reporting, use the evidence-boundary mode of
`ng-review-handoff-receipt` if installed.

For routing maintenance, see [trigger examples](references/trigger-examples.md).
