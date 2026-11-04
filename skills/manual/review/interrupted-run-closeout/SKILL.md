---
name: ng-review-interrupted-run-closeout
description: Use when a scheduled or agent run left fresh uncommitted files with unverified claims - recent mtime, no notebook entry, not committed - and the leftovers must be independently verified, corrected, and closed out before committing.
---

# Interrupted Run Closeout

An interrupted run leaves finished-looking but unrecorded work behind. Close it
out in one pass: recognize the leftover, redo every verification claim with your
own tools, fix what the verification disproves, synchronize the ledgers the
leftover claims were already updated, then commit with evidence.

## Recognize the pattern

All four signals together, checked at run start:

- File mtime falls inside the window just before this run woke up.
- No notebook entry covers the work; no commit contains it.
- The diff is substantial (a finished artifact, not a scratch edit).
- The text contains self-assessed claims: "verified", "all green",
  "catalog synced", "quoted from the primary source".

If the files could plausibly be the user's own edits, do not adopt them; report
them as unattributed and stop. This skill only closes out work that a previous
agent run evidently produced.

A live run produces the same four signals: fresh mtime, no notebook entry, no
commit, substantial diff. The mid-state of an active writing session and an
interrupted leftover are isomorphic on disk; the only difference is whether a
process still owns the work. Before adopting anything, check for a live owner:
agent processes for this workspace in `ps`, a verifier or generator script
regenerated minutes ago. If one is running, the artifact is in-progress, not
orphaned — do not touch its write paths this round, pick orthogonal work, and
re-check on the next wake-up. Only work with no live owner becomes closeout
material (observed twice in one chain: a writer session held a finished-looking
draft across two scheduled rounds; a third round found it landed and committed).

## Non-negotiables

- Never commit on the strength of the leftover text's own claims. Redo the
  verification this run, with a method whose failure you can observe.
- A verification that could pass vacuously needs a negative control: a
  fabricated citation must fail the comparison; an injected defect must trip
  the audit or gate.
- When verification disproves a claim, fix the artifact first, then commit.
  Do not commit a known-false statement with a note attached.
- Sync what the leftover claims was synced: catalogs, README ledgers, link
  targets, event pools. A leftover that says "catalog row added" while the
  catalog has no such row is itself a finding.
- Earlier notebook entries that misrecorded state are corrected by an appended
  note in today's entry, never by editing history.

## Verify by claim type

Pick the matching pattern in [closeout checklist](references/closeout-checklist.md):

- Quoted primary sources: fetch the original page, normalize whitespace,
  exact-substring compare every quote, plus one fabricated-quote negative
  control.
- Script or release-gate results: rerun the script and gate yourself; add an
  injected-defect negative control when the script could report success
  vacuously.
- Catalog/README consistency: diff the ledgers, resolve every new link target.
- Boundary claims ("downstream text unchanged"): re-check each affected
  downstream file against the new finding.

## Deliver

Commit only this closeout's files with explicit paths after inspecting the
staged diff. Record in the notebook: what was claimed, what you re-verified and
how, what failed and was fixed, the commit hash, and the next actionable step.
State unverified remnants instead of implying completion.

For routing maintenance, see [trigger examples](references/trigger-examples.md).
