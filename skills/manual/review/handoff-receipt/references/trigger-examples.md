# Routing examples

Candidate selection does not authorize executing the requested action.

## Positive (Chinese)

- "检查这篇脱敏案例有没有编造证据、泄露路径或夸大结果。"
- "我想把一次 AI 编程审查写成公开案例，帮我区分事实、推断和不能公开的证据。"
- "这份 PR 自审里写了 tests passed 和 safe to merge，请按证据边界标出哪些说法能成立。"
- "把这份 agent final report 改成可发布版本，但不要暴露客户名、私有路径和主机信息。"
- "这篇匿名案例里有命令输出、失败原因和结果声明，帮我判断哪些必须降级为 Unverified。"
- "请给这份 AI coding audit 做公开前 redaction checklist，并保留可复核的证据形状。"
- "我只有私有日志和 issue 讨论，想写成方法样板，哪些内容应该停止发布？"
- "把这段审查结论整理成 evidence ledger：Claim、Class、Required proof、Public-safe summary。"

- "为这次改动写一份交接，列出我改的文件、验证结果和下一步。"
- "这个仓库已有别人的修改，帮我确认本次授权提交只包含自己的 hunks。"
- "两个现有 agent 会话在改同一仓库，整理各自的任务、文件归属和授权边界。"

## Positive (English)

- "Write a customer-facing audit report that separates private proof from publishable claims."

- "Turn this AI coding audit into an anonymous case without leaking customer details."
- "Can I publish this review note? Which claims are actually supported by evidence?"
- "Rewrite this PR audit report so it separates facts, assumptions, and next evidence needed."
- "I have command output and a private repo path; make a public-safe case study skeleton."
- "Classify every claim in this audit as Fact, Inference, Unverified, Private, or Stop before I publish it."
- "Redact this agent handoff for a portfolio post while preserving command shape and exit-status evidence."
- "This report says no regression and production risk; check whether those claims have proof or need downgrades."
- "Build an evidence ledger for this anonymous AI coding audit sample and tell me whether to Continue, Narrow, or Stop."

- "Prepare a concise handoff with owned changes, actual checks and remaining work."
- "Check that this authorized commit excludes previously staged changes from another task."
- "Reconcile ownership between these existing sessions without launching more agents."

## Negative / Near Miss

- "修复这个独立函数的 off-by-one 错误并运行测试。"
- "Explain what git status means."

## Consolidated workflow checks (not routing cases)

- Draft a public-safe audit report without sending it; existing publication authority is separate from evidence and redaction.
