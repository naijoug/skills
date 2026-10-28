# Trigger Examples

Use these prompts to test whether `personal-coach` triggers correctly.

## Positive (Chinese)

- "把这次已经完成的 AI 编程练习整理成能力证据卡，关联产物和验证结果。"
- "回顾这些学习与交付记录，用证据卡判断哪些能力有实际进步。"

- 帮我制定一个程序员成长计划，我想成为全栈专家。
- 今天练什么？推荐一个 15 分钟的练习。
- 本周学习回顾一下，看看完成率怎么样。
- 这个月应该深入什么主题？帮我选一个方向。
- 做一次季度评估，看看我这三个月的成长情况。
- 帮我做年度技术规划，包括技术雷达。
- 我想评估一下自己各方面的技术水平。
- 初始化我的成长路线图。
- 我的学习进度怎么样了？

## Positive (English)

- "Turn the supplied completed coding exercise into an evidence card linking the artifact and verification results."
- "Review these learning experiments and capture reusable capability evidence, with a decision on what to continue."

- Help me create a personal growth roadmap as a full-stack developer.
- What should I practice today? Give me a quick daily exercise.
- Let's do a weekly review of my learning progress.
- What topic should I deep dive into this month?
- Time for my quarterly skill assessment.
- Help me plan my annual tech strategy and build a tech radar.
- I want to assess my current skill levels across different areas.
- Initialize my growth roadmap.
- How's my learning progress looking?

## Negative / Near Miss

- Fix this bug in my React component. (Implementation task, not growth planning)
- Explain how Go channels work. (Factual question, not growth coaching)
- Review this pull request for me. (Code review, not growth assessment)
- Write a unit test for this function. (Direct task, not learning recommendation)
- What's the difference between Redux and Zustand? (Comparison question, not roadmap planning)
- Help me set up CI/CD for my project. (DevOps task, not growth coaching)
- Refactor this code to use the Strategy pattern. (Direct refactoring, not pattern learning)

## Workflow checks (not routing cases)

- No roadmap exists; the user asks for a 15-minute Go practice today. Provide that practice without six-pillar onboarding or creating a state file.
- The user already supplied goals and time for roadmap setup. Reuse them, ask only for material missing inputs, and do not ask the same questions again.
- Weekly review has no completion log. Explain the evidence gap; do not fabricate completion percentages or mark recommendations as completed.

## Consolidated workflow checks (not routing cases)

- A card requested for completed work records observed evidence, not invented human judgments or a new implementation run.
