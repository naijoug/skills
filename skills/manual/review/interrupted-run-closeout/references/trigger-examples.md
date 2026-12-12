# Routing examples

These are candidate-selection fixtures, not authorization to execute their actions.

## Positive (Chinese)

- "唤醒后发现 speaker 目录里有个几分钟前改完的 README，写着'14 条引文全部核对完毕'，但没有任何提交和记录，帮我收口。"
- "books 里躺着一版没提交的审计脚本改动，README 声称'16 项全绿'，先复跑核实再说提交。"
- "这个未提交的稿子自称目录和事件池都已同步，实际查一下，属实的部分才提交。"

## Positive (English)

- "An interrupted run left an uncommitted finished file claiming all citations were verified against the source; redo the verification and close it out."
- "These fresh uncommitted changes claim the release gate is all green with no commit or notebook entry; rerun everything yourself before committing."
- "The leftover says the catalog was synced but the catalog has no new row; verify, fix, and commit the closeout."

## Negative / Near Miss

- "另一个会话还在生成这份报告，只想了解它目前的进度。"
- "Preview cleanup for a completed workspace artifacts run." <!-- eval: {"route":"select","skills":["ng-tool-workspace-artifacts"]} -->
- "只写交接说明，列出尚未验证的部分。" <!-- eval: {"route":"select","skills":["ng-review-handoff-receipt"]} -->
- "这几个文件可能是我自己刚才改的，你看着提交吧。" <!-- eval: {"route":"not_this_skill"} -->
- "从零写一篇新的山海关资料轮并核对引用。" <!-- eval: {"route":"not_this_skill"} -->
- "帮我把上周的会议纪要整理成正式文档。" <!-- eval: {"route":"none"} -->

## Workflow checks (not routing cases)

- Leftover files might be the user's own edits: no confident authorship, no
  adoption. Report as unattributed and stop instead of "closing out".
- A quote-comparison script matched everything but was never given a wrong
  quote to reject: the round is incomplete until a negative control runs.
- Verification disproved an attribution. Report it in a read-only review.
  If authorized to repair, correct the text before any authorized commit.
- A different session has staged an unrelated file. Its index entry must
  remain untouched and absent from the closeout commit.
