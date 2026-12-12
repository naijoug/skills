---
name: daily-trending
description: Compile or review a dated AI industry digest covering launches, research, developer tools and community news for the requested period.
---

# AI trend digest

Use for external developments. Personal learning records, practice plans,
single-product documentation and standalone version checks have different goals.

## Collect and verify

Use the requested dates and topics, defaulting to the last 24 hours in the
user's time zone. Start with available sources. Ask only about material ambiguity
in interactive work. For a scheduled run (`mode=scheduled-sweep`), work
unattended and save the digest without questions.

Search the web for first-party announcements, releases and papers. Use arXiv,
GitHub Trending, Hacker News, Reddit, X and community blogs as relevant. Prefer
original sources and check both publication date and event date. Distinguish a
new event from renewed coverage of an old one. Group sources describing the
same event. State unavailable sources and incomplete coverage, especially when
nothing surfaced. Never fill a quota with older or invented items.

## Deliver and merge

Use a dated title, the reporting window and collection time. Group items by
product, research, tooling, industry or community. For each give a short title,
a factual summary, direct evidence and event/publication dates. Separate your
assessment of significance from reported facts. If useful, count distinct events
overall and per category.

Save to `~/.daily-trending/<YYYY-MM-DD>.md` unless `output_dir` in
`~/.daily-trending/config.yaml` overrides the directory. Create it as needed.
For reruns, read the existing report and merge verified items by source URL
and event identity. Preserve user annotations. Replace the file only once the
draft is ready. A partial failure must never replace a useful report with an
empty one.

For selection checks, see [trigger examples](references/trigger-examples.md).
