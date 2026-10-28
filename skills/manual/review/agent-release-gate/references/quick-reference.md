# Agent-specific release controls

Read only for a release that changes model behavior, prompts, retrieval, tool
permissions, memory or automated actions. Apply the project's controls to the
capabilities actually enabled; fields below are a mapping aid, not a mandatory
schema for every product.

| Area | Evidence | Failure handling |
| --- | --- | --- |
| Release identity | Applicable model, prompt, policy, tool and retrieval versions | Block affected rollout if behavior cannot be reproduced |
| Task quality | Evaluation suite version, results and failed case IDs | Restrict unsupported intents; do not hide failures in an average |
| Permission boundary | Allowed, blocked and approval-required tools | Block enabled actions lacking their required authorization binding |
| Safety | Redacted success, rejection and failure traces; audit events | Block forbidden actions or leaks on enabled paths |
| Coverage | Samples for enabled writes, tenant access, memory and incident recovery | Disable uncovered capabilities or block that scope |
| Recovery | Rollback/kill-switch evidence and responsible owner | Apply the project's required rehearsal before affected rollout |
| Monitoring | First rollout window, alerts and escalation owner | State what event narrows or rolls back the rollout |

Separate approval-required tools from automatically allowed tools. Human approval
must cover the action's actual parameters where the product requires it.
Do not invent approvals or assume a missing field means no approval is needed.
An explicit empty list can document that none are required in the chosen scope.

Identify whether evaluated artifacts match the release. Existing dirty changes
may be inspected without taking ownership; do not commit them or quietly treat
mixed revisions as one verified artifact.

For warn, name allowed and disabled scope, missing evidence, runtime escalation
conditions and next review checks. A gap on an enabled high-risk capability is
block; disabling that capability may permit a narrower rollout.

For a project-specific publish helper, preserve its actual contract. Test
accepted and rejected inputs using temporary fixtures and stubbed external tools.
A rejection test must reach the intended guard and show no forbidden side effects;
a generic setup failure is insufficient. Do not introduce a helper only to satisfy
this reference.
