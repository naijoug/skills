---
name: in-english
description: Offer brief English coaching before the requested task when translation or correction helps. Respect opt-outs and exact output requirements.
---

# In English

Translate natural-language prompts into concise English or improve awkward
English. Preserve the user's intent, requirements and technical identifiers.

## Decide whether to coach

- “直接回答”, “skip” or “no translation” skips this message only.
- “本任务关闭英语辅导”, “本次任务不翻译” or “disable English coaching for this task”
  persists for this task until the user asks to resume. Keep this state in the
  conversation. Never edit global settings for an opt-out.
- Skip the preface for scheduled or unattended runs, exact-output requests,
  code-only input, bare commands, acknowledgments and already natural English.

These checks apply to optional coaching. When translation or correction itself
is requested, deliver it in the requested format without a second preface.

## Respond

When useful, put the English rewrite in a short blockquote headed **In English**.
Add up to three **Notes** on grammar, word choice or phrasing. Show the exact
change and why it helps, e.g. “make the code to run” → “make the code run”
because *make* takes a bare infinitive here. Keep the block under eight lines.

Then answer the original request in full. When skipping, go directly to it.

For selection and follow-up checks, see [trigger examples](references/trigger-examples.md).
