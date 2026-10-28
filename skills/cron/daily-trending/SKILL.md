---
name: daily-trending
description: Use when collecting, summarizing, or reviewing daily AI industry trends, product launches, papers, and community discussions into a dated digest
---

# Trending

## Overview

Collect and organize daily AI hot topics into a concise report for quick review and follow-up.

## When to Use

- Need a daily/weekly AI trend digest
- Want a structured summary of products, papers, and industry news
- Need a repeatable format for historical tracking by date

## When Not to Use

- User asks about a specific technology's documentation or usage (use normal Q&A)
- User wants a personal learning plan based on trends (use `personal-coach`)
- User wants to record a specific learning from today (use `daily-til`)

## Modes

| Mode | Trigger | Behavior |
|------|---------|----------|
| Manual | User asks for a digest | Use the requested scope and available sources; resolve material ambiguity only |
| Scheduled (`mode=scheduled-sweep`) | Cron / launchd fires the skill with no user prompt | **Must run unattended**: use `WebSearch` (or equivalent) on the source list below; do not ask questions; save to disk |

## Suggested Workflow

1. **Fetch signals** using `WebSearch` against the sources in *Data Sources* below. Use the requested period and interests; otherwise default to the past 24 hours in the user's timezone. Start with available primary sources without a scope-confirmation pause.
2. Check publication time and event time against the requested window. Deduplicate overlapping topics; distinguish a new event from a new article about an old event.
3. Group by category (product, research, tooling, industry, community).
4. Summarize each item with why it matters.
5. **Save to** `~/.daily-trending/<YYYY-MM-DD>.md` (override via `~/.daily-trending/config.yaml: output_dir`). Create the directory if missing.

## Output Format (Recommended)

For each topic, include:

- `title`: short headline
- `category`: product / paper / tooling / industry / community
- `summary`: 1-3 sentence summary
- `why_it_matters`: impact or relevance
- `source`: direct evidence link, event/publication time and collection time

## Data Sources (Examples)

- Hacker News
- Reddit (`r/MachineLearning`, `r/LocalLLaMA`)
- arXiv
- GitHub Trending (AI/ML related)
- X/Twitter (AI researchers/builders)
- Company blogs / release notes

## Output Template

```markdown
# AI Trends — <YYYY-MM-DD>

## 🔥 Today's Highlights

### 1. <Title>
- **Category**: product / paper / tooling / industry / community
- **Summary**: <1-3 sentence summary>
- **Why it matters**: <impact or relevance>
- **Source**: <direct link and event/publication time>

### 2. <Title>
...

## Quick Stats
- Total items: <N>
- By category: product(<n>), paper(<n>), tooling(<n>), industry(<n>), community(<n>)
```

## Partial results and reruns

If a source is inaccessible, continue with available evidence and state coverage
gaps. Do not fill quotas with invented or stale news. A failed fetch is not proof
that nothing happened. In unattended runs, record the limitation without asking
a question.

For a same-date rerun, read the existing digest and merge verified new items by
source URL/event identity; preserve user annotations. Replace the final file only
after the complete draft is ready. A partial failure must not overwrite a useful
existing digest with an empty report.

## Quality Checklist

- Avoid duplicate topics across sources
- Prefer primary sources when available
- Separate facts from commentary
- Record date/time of collection

## Example Triggers

- "今天 AI 领域有什么新动态？"
- "Give me today's AI trend digest"
- "What happened in AI this week?"
- "Summarize the latest ML papers and product launches"

## References

- Trigger examples for recall/precision testing: `references/trigger-examples.md`
