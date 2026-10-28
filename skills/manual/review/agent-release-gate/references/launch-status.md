# Deployment and launch claims

Read when assessing whether a deployment receipt supports a launch claim.

| Claim | Required evidence | Limit |
| --- | --- | --- |
| Reachable | Endpoint observation, check time and release identity | Does not establish correct user flows |
| Verified | Checks against this version and environment, with outcomes | Does not cover untested paths or audiences |
| Authorized | Existing instruction or project approval for the action and audience | Does not prove execution succeeded |

Identify the release, destination and audience from the request and existing
project controls. A preview stays a preview even when its endpoint is public.
If exposure exceeds the authorized scope, report it; changing access controls
requires authority for that correction.

A passed check for an older staging revision cannot prove the current production
release works. Name stale or missing evidence and the smallest relevant check.
A rollback note establishes a plan, not a successful rehearsal.

An already approved launch does not need a second approval because a template is
absent. A review-only task ends with the assessment; it must not send an
announcement, deploy, or change traffic on its own.
