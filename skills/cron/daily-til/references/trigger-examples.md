# Trigger Examples

Use these prompts to test whether `daily-til` triggers correctly.

## Positive (Chinese)

- "跑一下今天的 TIL sweep。"
- "TIL：Rust 的 `?` 操作符可以在 main 函数中使用。"
- "记录一下：Go 的 context 取消机制。"
- "刚学到一个有用的 git 技巧，记下来。"
- "这个 bug 的解决方法值得记录。"
- "回顾一下今天的知识日记。"
- "搜索本周 TIL 里的 Docker 记录。"
- "今天学了什么？"
- "本周总结一下学到了什么。"
- "总结本月学到的知识。"
- "整理今年的 TIL 年度总结。"
- "搜索之前关于 concurrency 的记录。"
- "查找 Rust ownership 相关的知识点。"

## Positive (English)

- "Run today’s TIL sweep now."
- "Catch up on the past day’s sessions and record anything useful."
- "Record this - Flutter's RepaintBoundary."
- "I just learned about Python's walrus operator, save this."
- "Review today's learnings."
- "What did I learn today?"
- "Weekly knowledge summary."
- "This week's TIL summary."
- "Monthly knowledge review."
- "What did I learn this month?"
- "Annual knowledge retrospective."
- "2026 learning summary."
- "Find my Docker notes in this month’s TIL entries."

## Negative / Near Miss

- "复盘本周代码评审中重复出现的错误，给出下周实验。" <!-- eval: {"route":"select","skills":["weekly-retro"]} -->
- "Summarize project status for the team this week."
- "Help me implement a todo list."
- "今天有什么 AI 新闻？"
- "今天练什么？"
- "Review this pull request."
- "帮我写一个函数。"
- "What's the syntax for Python list comprehension?"
- "做一次季度评估。"
- "帮我做代码审查。"
- "Summarize the latest AI trends."

## Workflow checks

- A scheduled invocation without a prompt runs the sweep unattended.
- A search containing both TIL and a period must leave files and cursor untouched.
- A manual entry only uses the supplied context. A one-off sweep uses the cursor.
- If the journal write succeeded but the tag update failed, retry across midnight
  without duplicating the entry. Repair the tag index before advancing the cursor.
