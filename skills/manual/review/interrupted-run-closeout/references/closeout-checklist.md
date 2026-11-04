# Closeout Checklist

One entry per recurring situation. Read the row that matches the claim type in
front of you; do not read the whole file before starting.

## A. Quoted primary sources

Leftover quotes books, chronicles, wikisource pages, or API docs verbatim and
claims they were checked against the original.

1. Fetch the original page this run (do not trust cached or converted views;
   a simplified-Chinese conversion URL will miss traditional-character quotes —
   fetch the original orthography).
2. Normalize whitespace on both sides, then exact-substring compare every quote.
   Print first-diff position for each miss.
3. Negative control: fabricate one plausible-but-wrong quote and confirm the
   comparison rejects it. Without this, a matcher bug looks like "all verified".
4. Attribution claims ("these exact two characters are from source X") need the
   same check on source X specifically; a quote existing in the novel does not
   prove the chronicle used those characters.
5. Search the whole source for key terms when the claim is an absence ("the
   book never says X") — count occurrences, not spots you remember.
6. Recount the source-page list yourself. A closing line that says "N source
   pages" is itself a claim: quotes hiding in footnotes, tables, and
   cross-reference rows (e.g. a Pei Songzhi annotation or a difference table)
   add pages the list missed ("9 pages" vs the actual 10).
7. When a claimed wikisource chapter URL 404s, try the zero-padded volume form
   before concluding the source is missing (卷6 fails, 卷06 hits). A MISS from
   URL shape is a fetch error, not a verification result.
8. A leftover drafted in one orthography that quotes sources in another
   (simplified-Chinese draft quoting traditional-character pages) carries
   systematic transcription slips on homophones and near-form characters
   (瓚/甕, 震/鎮, 子/孑, 罔/罏; one six-episode chain added 鄺→鄴,
   琅→瑯, 斷→斬, 詔→詣, 蕪→蕢, 猷→猶 — near-form pairs keep recurring
   regardless of drafter care, so treat them as a standing hazard class,
   not one-off typos). Eyeballing misses them; only the exact-
   substring comparison catches the run. A variant note inside the leftover
   ("the actual page uses X") explaining away a wrong character is a
   rationalization flag: verify the variant against the fetched page before
   trusting it — one run fabricated the variant to justify its own typo.
9. When a quote MISSes, suspect the cleaner before the quote. A normalizer
   bug that deletes or keeps content — templates stripped wholesale with
   their text (`{{ProperNoun|堅}}`), wikilinks left unstripped
   (`[[w:target|display]]`), conversion markers (`-{於}-`) — yields false
   MISSes at a rate comparable to genuine quote errors. Fix the cleaner on
   the missing span and re-run; a MISS caused by cleaning is a method error,
   not a verification result.
10. Orthography converters (opencc etc.) have systematic blind spots that
    masquerade as transcription errors: variant codepoints they leave
    untouched (衞 U+885E stays 衞 while 衛 U+885B converts to 卫),
    phrase-dictionary one-way conversions (蕩覆 → 荡复, so a draft writing
    荡覆 MISSes), and asymmetric pairs (著 never becomes 着 under t2s).
    A MISS on a quote containing such characters is a converter gap until
    proven otherwise: add the equivalence class to both sides of the
    comparison and re-run before touching the quote text.
11. In-draft emphasis quotes break the extractor. A single-word curved quote
    in the prose (“君”) unbalances the quote-pairing regex, and the extractor
    then swallows whole paragraphs as one giant “quote”, littering the run
    with fragment MISSes. A minimum-length guard in the regex
    (`"([^"\n]{2,})")` makes it worse from the other side: single-character
    quoted words (宣“诏”， 一个“口”字) are silently skipped yet still open a
    pairing context, so boundaries drift the same way. When the extracted
    count looks wrong or MISSes cluster as oversized prose fragments, check
    the pairing first; keep one quote style for source citations (e.g. 「」)
    and a different one for modern emphasis.
12. Word-count and duration claims (“约 N 字”) are measurements: re-measure
    with the same script and the same counting rule before comparing
    episodes or repeating an earlier figure (005 claimed 2540 vs 2666 on a
    same-rule recount, a 126-character drift). A series-level claim built on
    mixed-caliber counts inherits the drift; state the caliber with the
    number. Repeat offenders are estimates written into notes first and
    measured later (a 4670 estimate vs 5099 measured, then a 4060 estimate
    vs 3240 measured, both inside the 010-011 chain): measure first, then
    write the number.
13. Nested pipes inside a template break "keep last parameter" cleaning —
    but only when substitution order is wrong. A wikisource annotation
    template (`{{*|謝承《[[八家後漢書#謝承|後漢書]]》曰：…}}`) contains wikilinks
    whose own pipes pre-split the body: a single-pass re-implementation that
    runs template-keep before flattening wikilinks gets
    `split('|')[-1]` = only the text after the LAST pipe (a trailing
    張璠《漢紀》 paragraph), silently dropping the rest of the annotation —
    quotes in the dropped span ("斯殆謝承之妄記也") then MISS on the
    keep-side while the strip-side deletes the whole template: a double
    MISS that looks like a transcription error but is a cleaner-order bug.
    An iterative cleaner that flattens wikilinks before template
    substitution is immune. Before ruling such a MISS, flatten nested
    wikilinks inside the template first, then split on top-level pipes;
    re-run, and confirm with a raw-substring check on the unmodified
    source (one run confirmed bug and fix this way: same quote MISS → HIT
    with zero quote-text changes — and the "official" verifier had been
    right all along; the bug was in the re-implementation).
14. A verifier run against a directory glob can verify quotes against its
    own previous output. Verification logs written into the source-page
    directory (`v_run.txt` beside the fetched pages) get picked up by
    `glob('*.txt')` as "source pages"; the log contains the draft's own
    text, so every quote "hits" — one rerun reported 132/133 OK against a
    log while the honest rerun (logs excluded) found 111. This is the
    false-OK direction and is worse than a false MISS: it certifies
    unverified text. Exclude run artifacts from the source glob by
    extension or subdir, and sanity-check page counts against the claimed
    source-page list (item 6) before trusting a sudden all-green.
15. Attribution chains are per-element claims. "The novel inherits X from
    source Y" listing several elements (weeping-over-the-corpse + the
    Sima Qian rebuke + the rescuer's lament) is not one claim but N: check
    every element against Y itself — one run attributed all three to a
    谢承 annotation that carried only the rebuke, while the lament lived in
    different book (范晔's biography) in different wording
    (「王公其不長世乎…其能久乎」 vs the novel's 「王允其無後乎…豈能久乎」).
    Source pointers inside the claim ("hhs66 para103") are claims too:
    resolve them — the passage was in 卷60下, and 卷66 (the 王允 biography)
    never mentions 蔡邕 at all.
16. Transcription errors cluster in the drafting phase, not the prep phase.
    A prep round that copies quotes verbatim from fetched pages produced zero
    slips across seven episodes, while the very next drafting round —
    reconstructing new quotes from reading memory — produced three in one
    episode (an inserted 工 in 睜開丹鳳眼, 樽 written 尊, 歸 written 歲).
    Rule: quotes added while drafting may not be written from memory; copy
    from the fetched page, then spot-check the changed spans at codepoint
    level (count the expected character in the file) — a visual diff check
    already let one fuzzy-patch fix re-introduce a wrong lookalike. The
    prep phase is not immune when it stops copying: one prep round
    reconstructed 「漢壽亭侯關雲長之印」 from memory where the page only says
    鑄印送關公 — the rule covers every quote written without the page in
    front of you.
17. A language-variant conversion URL silently rewrites the source even when
    the output script matches what you want. A zh-hant render of a
    traditional page converted 并諸郡 → 並諸郡 (variant normalization of 并),
    and because the verifier's t2s normalization maps both 并 and 並 to 并,
    every quote still "hits" — the matcher cannot see that the archived page
    no longer reproduces the original orthography. Fetch the original page
    (no /zh-hant/ path segment), and when a converted copy must be used,
    diff its extracted body against the original once before trusting it as
    a quote source.

18. A green verifier can mask a context-mismatched quote: the substring hits a
    page, but from the wrong scene. In episode 009 the drafted line quoted
    「遂起二十萬大軍」 for the 黎陽 standoff, but that exact string only occurs
    in the 東征 passage of a later chapter (novel24); the 黎陽 source reads
    「操卻自引大軍二十萬，進黎陽，拒袁紹」 (novel22). The matcher reported OK
    because the four-character substring existed somewhere in the twelve-page
    corpus. Rule: a quote is verified only when its anchor scene matches —
    short quotes (<= ~8 characters) need a scene/location check, not just a
    substring hit; when narrating "X did Y at Z", quote the sentence that
    contains Z, or drop the quotes and paraphrase.

19. An attribution label ("the chronicle says", "novel text") attached to a
    quote is itself a claim, same as the quote text. One episode drafted
    「操愕然而悔」 labeled as chronicle wording when it is novel prose (the
    chronicle has no such scene), and credited 「帝命為偏將軍」 to Cao Cao
    when the novel page reads the emperor issued the appointment (the
    chronicle's 曹公禽羽以歸，拜為偏將軍 is the same appointment from the
    other side). Rule: when the label says source X, re-check both the
    wording and the attribution on the fetched page for X before the label
    stands; a correct quote with a wrong label is still a defect.

20. Chapter-title (回目) quotes live in the page's heading layer, which the
    text extractor does not cover: a txt-corpus grep for the title string
    「袁本初敗兵折將 關雲長掛印封金」 returns zero while the raw HTML holds it
    as a `<b>…</b>` heading. A verifier built on extracted txt can never hit
    such a quote, so ruling it a transcription error is wrong. When a MISS
    involves a chapter/section title, check the raw page directly before
    judging; note the heading-layer provenance in the episode instead of
    moving the quote.

21. A fix script written in a previous round but never executed is a live
    defect, not a pending nicety. One round found novel26's two letters (the
    resignation letter 辞曹书 and the reply) missing from the extracted txt
    and pre-wrote fix_extract_011.py; the next round then drafted the 011
    prep against the still-broken pages — had the draft quoted those
    letters, every quote would have been unverifiable, a tangle surfacing
    one round late. Rule: a repair script created for a source corpus must
    be run and its output reconciled (block count + key strings) before any
    drafting that quotes from that corpus; "the script exists" is not "the
    corpus is fixed".

22. Reconstructed scene detail is the highest-risk error class: a drafter
    writes props, dialogue, or attributions the source never says, fluently
    and with confidence. One prep draft (episode 017) produced nine
    grep-confirmed true errors in a single pass, six classified as memory
    intrusion, several outright fabrications: a spear inscribed
    「常山趙子龍」 carried by a wounded soldier (the page has an unnamed
    arrow-stricken escort soldier; 「公孫瓚帳下舊將」 also zero-hit),
    淳于导 given a 三尖兩刃刀 that belongs to a different general (his
    page says 手提大刀，引著千餘軍), and two rewritten lines of bridge
    dialogue — every one quotable-sounding. A substring verifier
    can only report MISS; it cannot tell a true quote from a fluent
    invention, and when the invention borrows real strings from elsewhere
    in the corpus (item 18) it passes green. Rule: paraphrasable narration
    must never carry quote marks (概括语不混引号); every MISS gets a
    per-item go-to-source ruling, not a batch wave-through; absence
    evidence in the draft ("the source has no such scene") must be
    re-grepped with the source actually open.

23. A splice can impersonate an original. Claiming a four-character phrase
    is "verbatim chronicle text" when the source has it as two separate
    locutions (「實懷悲慚」 + 「遂欷歔流涕」, never 「悲慚流淚」) is a
    fabrication with real source material. Same family: jumping quotes —
    quoting 「棄其刀戟，折節學問」 while silently skipping the middle of
    the sentence (更疏巾單衣), which reads as continuous source text. A
    green substring check on the full phrase catches the splice only when
    the whole splice is quoted; partial splices inside paraphrase need the
    grep-the-quoted-span check. Rule: when a claim says "original wording",
    grep the quoted span as one string; if it only hits in pieces, it is a
    splice — either quote one continuous span or drop the quote marks.

24. Numeric claims must be internally consistent with the quote they
    measure. One closeout claimed "the core sentence is 23 characters"
    while quoting a 14-character excerpt of it in the same section; a
    difference table labeled a 12-character excerpt "23 字". Measure with
    one stated rule (e.g. punctuation stripped, whitespace stripped) and
    keep the excerpt-or-full-sentence choice consistent with the number:
    after fixing, the full sentence 「雲身抱弱子，即後主也，保護甘夫人，
    即後主母也，皆得免難」 is 23 characters stripped — the excerpt was the
    liar, not the count. Duration/word-count lines are measurements too
    (item 12): an 8501-character measured total replaced a `____`
    placeholder the drafting round never filled.

25. A correction list in a self-check section is itself claims, and it can
    drift from what was actually edited. One self-check said "33→23
    corrected in all three places" while two more occurrences of "33 个字"
    survived in the same draft's storytelling-notes section; another round
    recorded a grep-zero-hit finding that a later re-grep overturned
    (「劉皇叔」 "never in novel037-040" — novel038 alone has it twice, in
    the boy attendant's line and in 孔明's parting words to 諸葛均). Rule:
    after applying a correction list, re-grep the whole artifact for every
    corrected string (expect zero survivors) instead of trusting the list;
    treat a recorded zero-hit grep as unverified until re-run — key
    absence findings need a second keyword or a context re-read before
    they enter the record.

26. Quote-style drift between rounds creates silent extractor failure. A
    drafting round emitted 244 `\"` escapes in one episode while the rest
    of the series uses plain `"`; a prep draft used corner quotes 「」 while
    its verifier was built for straight quotes and silently extracted zero
    quotes — a 0-block run that looks like "no quotes to check" instead of
    "checker sees nothing". Rule: at closeout, grep the artifact for the
    series' canonical quote style and for stray escape sequences (`\"`,
    mixed 「」/"" in one file); when a verifier reports zero extracted
    quotes for a document known to contain quotes, suspect style mismatch
    before concluding the document is quote-free.

27. A self-check or notes section written before the checks ran is a
    fabrication of its own kind. Three rounds in one chain each recorded
    self-assessments the artifact itself contradicted: a prep self-check
    claimed a 44-item classification while its own sub-counts summed to 46;
    a doubt-section (存疑) entry said a risky quote had "already been
    rewritten away" while the quote still stood in the body verbatim (with
    a mis-copied character besides); a presenter-notes line described the
    body's wording as 「兩個attendee」 when the body actually reads plain
    「出席的只有两个人」 — a claim about the body that the body disproves.
    Rule: self-check sections are written after the run, from the run's
    actual output, and describe only edits already applied; every
    "already fixed / already avoided" claim is closed out by grepping the
    body for the old wording (expect zero survivors, item 25), and every
    note that quotes the body's own wording is checked against the body.

28. A remembered idiom or a compression of a long parallel sentence wears
    quote marks as fluently as a real citation. One final draft said the
    novel preserved 「过目成诵」 verbatim — grep-zero across the whole
    corpus; the page reads 「看過一遍，便不遺忘」. Same family in the same
    chain: a six-clause parallel (「為將而不通天文，不識地利，不知奇門，
    不曉陰陽，不看陣圖，不明兵勢，是庸才也」) compressed into a quoted
    「為將而不通天文是庸才」; 「全軍喜悅」 standing in for 「諸軍聞之，
    俱各喜悅」; and a cross-episode self-citation ("episode 013 said
    「有借有还」") that a grep over the whole series disproved. Rule:
    fluency is not provenance — before any four-character idiom, shortened
    parallel, or remembered catchphrase enters quote marks, grep the quoted
    span as one string across the corpus (item 23); on zero hits it is a
    modern paraphrase and stays out of the quotes.

29. Text added after a green verifier run is unverified text. Quote-level
    padding beats added to lift a word count into the target range (eight
    in one episode) carried two transcription errors — a line rewritten
    from memory as 「誰可為我引一人，探聽實信？」 where the page reads
    「誰敢直入周瑜寨中，探聽實信？」, and 你 substituted for the page's 汝 —
    and the verifier's earlier pass had been green before those additions
    existed. Rule: the final verifier run must cover the committed state;
    every post-pass edit restarts the pass ("补节拍也要过验证器"). A green
    report describes a snapshot, not the file.

30. A normalizing matcher's OK is not evidence of the source's exact
    orthography. One prep quoted 「不閑軍事」 while the fetched page reads
    「不閒軍事」: the t2s normalization maps both 閑 and 閒 to the same
    simplified character, so the comparison hit and the wording mismatch
    passed silently — the equivalence class added to defeat converter gaps
    (item 10) also erases real variant differences when the discipline is
    "match the page's characters exactly". Rule: when a series rule
    requires the page's exact wording, grep the raw page once for the final
    wording with no normalization; a normalizer hit plus a raw-grep miss is
    a wording defect, not a pass.

31. English words intrude into Chinese narration one at a time and pass
    eyeball review: handed inside a battle narration, position inside an
    analysis bullet, TA used as a pronoun, attendee inside presenter
    notes — four inside one six-episode chain. Rule: close out
    Chinese-prose artifacts with an ASCII-word residue check (a regex over
    `[A-Za-z]{2,}` against a short whitelist of tool and format names); it
    is one cheap grep that catches a class humans read straight past.

32. Two quoted spans with nothing between the closing and opening marks
    merge into one pseudo-quote: 「聯盟締造者」「天氣控制器」 written
    back-to-back, or a quote continued after a dash, extracted as a single
    block that MISSed as a unit and read like a source mismatch. Rule: in
    the artifact, never place two quote blocks adjacent without an
    intervening word — join them with 与/和 or break with a comma outside
    the quotes; when a verifier MISS looks like two quotes welded together,
    split the block before ruling on either half.

33. In a repo where another session also works, `git status --short` is
    not a commit-safety check. One commit round saw a clean-looking tree,
    ran `git add <my-file>`, and swept two files another session had
    already staged into the commit: `git add` adds to the index, it never
    clears other people's staged entries, and the `M ` prefix in
    `git status --short` means staged, not worktree-dirty. Rule: before
    committing in a shared-dirty repo, run `git diff --cached --stat` and
    name every staged file as yours; to commit only your own files, either
    commit from a clean index (`git restore --staged` the others first,
    remember their staged state to restore afterwards) or use
    `git commit -- <paths>` with an explicitly empty staging pass. A mixed
    commit is recoverable (`git reset --soft HEAD~1` then re-commit), but
    only if you notice it before pushing.

## B. Script, audit, or release-gate results

Leftover says a script, audit, or readiness gate "passes / all green / N items
ok".

1. Rerun the script and the gate yourself; read the itemized output, not just
   the exit code.
2. If the check could pass vacuously (empty input, wrong book selected,
   matcher always true), inject a known defect into a disposable copy and
   confirm the check fails. The S11-style injected-overflow-table pattern.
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
