---
name: ng-review-interrupted-run-closeout
description: Independently verify finished-looking, uncommitted work left by an interrupted agent. Check ownership before adopting any changes.
---

# Interrupted run closeout

Use for apparently finished work from a previous agent with unverified claims.
An ordinary handoff, an unattributed dirty tree or a request to inspect disk
usage alone does not call for adopting work.

## Establish ownership before editing

At startup look for all four signals together. The files were modified just
before this run, no notebook entry or commit accounts for them, the diff is
substantial, and it claims checks or updates already succeeded.

These signals can also describe an active writer. Check for an owning session,
workspace processes and recent verifier or generator activity. If still active,
leave those paths alone, choose independent authorized work and recheck later.
If ownership is ambiguous or the files may be user edits, report that limit
and do not adopt them. A review-only request stays read-only.

## Verify and repair

Use the matching [claim checks](references/closeout-checklist.md) for quotes,
script results, catalogs or downstream consistency. Reproduce every verification
claim independently, including counts and claimed updates to related files.
When a check could pass on empty or wrong input, confirm it rejects a known
defect in a disposable copy.

Within the authorized scope, correct disproved claims and affected records,
then rerun checks on the final state. Leave earlier notebook entries intact.
Append corrections to today's entry when maintaining a notebook. Report any
remaining uncertainty and never commit known false claims.

## Deliver within scope

Commit only when authorized. Inspect `git diff --cached --stat`, the staged
diff and the working changes for each target. Leave unrelated staged entries
intact. For wholly owned files, add new paths explicitly and use
`git commit --only -m "<message>" -- <paths>`. This includes working-tree
changes to named files. Exclude files with mixed ownership until the changes
can be isolated. Read back the commit and confirm unrelated staging is intact.

Report the original claims, checks performed, corrections, gaps and any next
action. Record them in the applicable notebook with a real commit hash only
when a commit was made.

For selection checks, see [trigger examples](references/trigger-examples.md).
