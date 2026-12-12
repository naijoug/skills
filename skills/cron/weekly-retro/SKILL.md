---
name: weekly-retro
description: Review recurring engineering friction in a week of work and design next-week experiments from commits, incidents, notes or review feedback.
---

# Weekly coding retrospective

Focus on recurring engineering problems. A status update, TIL digest, future
study plan or a single incident report calls for a different output.

## Select evidence

- **Manual.** Use available commits, PR comments, incidents, time sinks, notes
  or the user's recollection. A subset can be sufficient. Ask for a specific
  example only when the missing evidence prevents a useful assessment.
- **Scheduled** (`mode=scheduled-sweep`). Follow the [collection guide](references/scheduled-sources.md)
  for the previous seven days. Work unattended, note coverage gaps and save to
  `~/.weekly-retro/<YYYY-MM-DD>.md`. If nothing is available, report the gap
  without inventing a pattern or overwriting a useful report.

## Turn observations into experiments

1. Summarize wins, attempts and where time went. Identify concrete examples of
   repeated bugs, rework or review feedback. Count multiple accounts of the
   same incident once. Label an isolated observation as such.
2. For each pattern connect evidence to impact. Distinguish observed effects
   from hypotheses about knowledge, process, tooling or habits. Note counterexamples
   and project-specific constraints when they affect the conclusion.
3. Choose one to three feasible experiments for next week when supported.
   Give each a concrete action, time limit and observable success signal.
   For example, sketch boundary cases before writing validators and track
   how often review finds a missing case. Report unknown baselines honestly.

For selection checks, see [trigger examples](references/trigger-examples.md).
