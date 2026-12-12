# Closeout checklist

Choose checks by the claim, then verify the final edited state.

## A. Quoted primary sources

Compare each quotation with its attributed original, including context and
orthography. Normalize whitespace, run an exact comparison and confirm a
plausible false quote fails. Distinguish a failed fetch or extraction from
an actual mismatch. Consult [quotation cases](quote-cases.md) for source
variants, transcription, attribution, counting and manuscript-specific checks.

## B. Script, audit, or release-gate results

Leftover says a script, audit, or readiness gate "passes / all green / N items
ok".

1. Rerun the script and the gate yourself; read the itemized output, not just
   the exit code.
2. If the check could pass vacuously (empty input, wrong book selected,
   matcher always true), inject a known defect into a disposable copy and
   confirm the check fails.
3. If the leftover renamed or generalized a script, grep the repo for the old
   name: remaining hits must be explicit historical mentions, not live calls.

## C. Catalog / README / ledger consistency

Leftover claims "catalog row added / event pool drained / ledger synced".

1. Diff the catalog or ledger for the claimed row; a claim without its row is
   a finding to fix, not a note to add.
2. Resolve every new link target to an existing file.
3. Grep for stale status wording ("candidate 045") that the new artifact
   supersedes — including outside the diff's hunks: summaries, version tables,
   and nav lines near the top of files often restate ranges the diff touched
   elsewhere ("S1–S10" surviving an S11 round is the canonical miss).
4. Cross-file echoes: when an episode becomes final, other files' "next
   episode" nav lines and per-episode notes may still describe it as a
   pending candidate; grep the series directory, not just the changed file.
5. The ledger (底账) is the single record for episode scope: when a prep
   draft's coverage line ("the 挂印封金 episode runs through the north-gate
   exit") collides with the ledger's episode boundaries (011 挂印封金 / 012
   过五关), rule on the split before drafting, follow the ledger, and leave
   a correction note in the draft — do not draft on the conflicting scope.
   The same episode chain also had a "next episode: 《关羽暂住曹营》" pointer
   (episode 010's title) written into episode 008's teaser, contradicting
   both the ledger row and the same file's own "衔接" note; keep a loop over
   all "下集：《》" pointers in every closeout.

## D. Boundary claims about downstream artifacts

Leftover claims "story text / downstream files keep their current wording".

1. Open each affected downstream file and re-check its statements against the
   new verified finding; list each one as compatible or needing an edit.
2. A downstream file is only compatible if its specific numbers, attributions,
   and hedges survive the new finding.

## When to stop expanding

Closeout covers the leftover's claims and their direct consistency surface.
Once claims are re-verified, defects fixed, and ledgers synced, stop; do not
grow the round into new feature work on the same repo.
