# Evidence and publication boundary

Read when reviewing claims or converting a private audit/handoff into a shareable
report. Do not run this workflow for every private debugging response.

Use the intended audience, inspected sources and existing authorization. Drafting
or reviewing a report does not authorize sending it. Missing publication authority
does not prevent preparing a redacted local draft.

For each material claim distinguish:

| Class | Meaning | Reporting |
| --- | --- | --- |
| Fact | Directly observed diff, command, trace or feedback | Link the evidence and its scope |
| Inference | Interpretation supported by facts | Explain the inference and uncertainty |
| Unverified | Required evidence is missing | Name the next check; do not invent a result |
| Private | Proof exists but cannot be shared | Use a safe summary that preserves verifiability |
| Stop publication | Audience, authority or redaction is unresolved | Finish safe local preparation and name the specific blocker |

Commands proposed are not commands run. A plausible root cause is not confirmed.
No regression, customer results and time savings require corresponding evidence.
Do not invent customers, metrics, reviews or approvals. If no real case evidence
exists, offer a clearly labeled hypothetical method example.

Redact names, credentials, private URLs, hosts and identifying paths or screenshots
from the shareable version. Preserve useful evidence shape: command, error class,
exit status, relevant diff and what the check can establish. If redaction removes
all support, narrow the claim or mark it unverified. Keep source metadata private
when it identifies a person or project.

A concise ledger can use Claim / Class / Source / Safe summary / Missing proof.
For PR handoffs, confirmed requires inspected evidence, dismissed requires a check
that rules it out, and unknown records the unrun next check. Do not force a ledger
when a short explanation conveys all material evidence and limitations.
