# Maintaining error boundary review

Read only when editing this skill or its fixtures. Runtime reviews do not need
these authoring checks. Paths are relative to the skill directory.

Update candidate-selection cases in `trigger-examples.md` when scope changes.
Use realistic prompts, explicit redirects when needed and near misses. The
`routing-cases.json` file carries a small separate heuristic smoke fixture and
semantic review criteria in `must_mention` / `must_avoid`; these are rubric ideas,
not exact output strings.

Run `python3 scripts/validate_error_boundary_skill.py` for resource presence and
fixture schema. Inspect metadata and bundled links separately; there is no
repository-wide quality suite.
Equivalent headings or prose may change without failing a string-presence test.

Run `python3 scripts/dry_run_routing_cases.py --json --output <artifact.json>` for
the deterministic heuristic and actual CLI output contract. A failed route means
the small heuristic and its fixture disagree; it is not evidence of model failure.
Do not report a passing heuristic or perfect scorer as a model quality score.

For actual behavior evaluation, give the agent a representative diff or incomplete
request, inspect its resulting comments/artifacts and score supported findings,
unsupported assertions and scope. Keep that evaluation distinct from this package
check. Do not force an exact heading, example path or phrase in an otherwise
correct response.
