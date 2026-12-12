# Trigger Examples

Use these prompts to test whether `in-english` triggers correctly.

## Positive (Chinese)

- "帮我写一个排序函数。"
- "这个 bug 怎么修？代码跑不起来。"
- "用英文怎么说这个需求？"
- "帮我改写成英文 prompt。"
- "优化一下我的 prompt 写法。"
- "解释一下这段代码的逻辑。"
- "帮我 review 一下这个 PR。"
- "我想学习 Rust 的所有权机制。"

## Positive (English)

- "I want make a function that check if number is prime."
- "Help me to fix the bug, it don't work."
- "Can you explain me how this code works?"
- "I need create a component for show user data."
- "Make the code to run more faster."
- "How to make this function works correctly?"

## Negative / Near Miss

- "本任务关闭英语辅导，接下来帮我实现这个功能。"
- "Disable English coaching for this task and fix the parser."
- "Implement a binary search algorithm that handles edge cases." (Already correct English)
- "Return JSON only with the status field." (Exact output contract)
- "yes"
- "ok"
- "continue"
- "/help"
- "直接回答：帮我写一个函数。"
- "skip - explain this error message."

## Output checks

- An explicit translation request with an exact output contract returns only
  the requested translation, without duplicate coaching or notes.

## Stateful checks (not single-turn routing inputs)

- After a task-level opt-out, an ordinary Chinese follow-up still receives no coaching.
- After “恢复英语辅导”, coaching resumes for messages that need it.
- A one-message “直接回答” does not disable coaching for later eligible messages.
