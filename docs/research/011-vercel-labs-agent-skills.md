# 011 · vercel-labs/agent-skills — 用正反代码说明一条规则

[返回排名](README.md) · 官方示例 · [GitHub](https://github.com/vercel-labs/agent-skills) · [★ 35,828](https://github.com/vercel-labs/agent-skills/stargazers) · 2026-12-12

Vercel 的技能把 React、界面规范和部署等技术任务拆开。以 React 性能审查为例，它让开发者能从摘要追到一段具体代码。

## 纵向拆解

1. **识别场景**。`react-best-practices` 面向 React 和 Next.js 的开发、审查和重构。入口按影响程度组织请求瀑布、包体积、渲染等主题。
2. **定位规则**。例如提前返回的分支不需要用户数据，却在判断前等待请求。`async-defer-await` 展示如何把等待移到实际需要数据的分支。
3. **解释收益**。以同一输入下跳过的无用等待说明收益。另有 `vercel-optimize` 从部署指标定位路由，适合需要结合线上证据的任务。

### 两次变化

- [2026-05-26](https://github.com/vercel-labs/agent-skills/commit/2f423a2f30bcd6fd1a687e2cd52c569ada179e88) 增加写作规范技能，覆盖范围延伸到内容表达。
- [2026-08-15](https://github.com/vercel-labs/agent-skills/commit/34a448a01ae3c55985cfa95f01a3633b8c6acd0b) 发布技能发现索引。

当技能跨越性能、写作和交付多个主题时，发现索引帮助用户选包，包内的规则目录帮助执行者定位改法。

## 横向对照

- **与本仓库**　本地错误边界评审同样关注行为后果，例如调用方能否判断是否重试。Vercel 的正反代码对有助于把判断落到具体分支。参见[本地依据](../../skills/manual/review/error-boundary/SKILL.md)。
- **与 [012 alirezarezvani/claude-skills](012-alirezarezvani-claude-skills.md)**　Vercel 围绕一个技术栈细分规则，Claude Skills 的审查包先按语言选择规则，再配合脚本和结果样例。

## 可以验证的改进

为错误边界补一组最小对照材料。一例将依赖失败吞成空结果，另一例保留领域错误和诊断上下文。检查审查者能否指出调用方会做出什么不同决定。

## 一手资料

[项目说明 · 18e8440f](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/README.md) · [React 规则索引](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md) · [延迟等待的正反例](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/rules/async-defer-await.md)
