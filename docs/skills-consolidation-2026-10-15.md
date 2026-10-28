# Personal skills consolidation — 2026-10-15

活动入口由 43 个减少为 25 个。8 个通用入口停用，8 个重复入口合并进
5 个现有主入口，2 个诊断入口下沉为按需阅读的项目文档。

## 新的工作流入口

| 入口 | 模式 |
| --- | --- |
| `ng-review-handoff-receipt` | 简短交接、改动归属、已有多会话协调 |
| `ng-review-agent-preflight-script-test` | 隔离正反例、fixture 失败诊断 |
| `ng-growth-engineering` | 四种工程辅导、调试练习生成、人的假设验证 |
| `ng-growth-income-asset-validation` | 每周实验、offer 验证、已授权的单渠道发布 |
| `ng-plan-create` | 创建、修改、审查计划；保留原 ID 以兼容已有安装 |

各入口只加载当前模式的 references。合并不会把计划请求升级成实施、
把辅导升级成自动修改，也不会让发布准备获得对外发送授权。

## 旧入口迁移表

| 旧 ID | 状态 | 当前处理方式 |
| --- | --- | --- |
| `ng-tool-search` | 停用 | 直接处理请求；原文仅归档 |
| `ng-meta-example` | 停用 | 直接处理请求；原文仅归档 |
| `ng-plan-code-reading` | 停用 | 直接处理请求；原文仅归档 |
| `ng-plan-test-case` | 停用 | 直接处理请求；原文仅归档 |
| `ng-review-api-design` | 停用 | 直接处理请求；原文仅归档 |
| `ng-review-pr` | 停用 | 直接处理请求；原文仅归档 |
| `ng-review-refactor` | 停用 | 直接处理请求；原文仅归档 |
| `ng-review-next-safe-command-ladder` | 停用 | 直接处理请求；原文仅归档 |
| `ng-review-path-scoped-commit-boundary` | 合并 | `ng-review-handoff-receipt` |
| `ng-review-multi-session-control-ledger` | 合并 | `ng-review-handoff-receipt` |
| `ng-review-test-fixture-failure-semantics` | 合并 | `ng-review-agent-preflight-script-test` |
| `ng-review-bounded-probe-before-workaround` | 下沉文档 | [bounded-probes.md](diagnostics/bounded-probes.md) |
| `ng-review-monorepo-test-entrypoint-drift` | 下沉文档 | [monorepo-entrypoints.md](diagnostics/monorepo-entrypoints.md) |
| `ng-growth-debugging-kata` | 合并 | `ng-growth-engineering` |
| `ng-growth-ai-coding-hypothesis-validation` | 合并 | `ng-growth-engineering` |
| `ng-growth-weekly-income-experiment` | 合并 | `ng-growth-income-asset-validation` |
| `ng-business-single-channel-offer-publish` | 合并 | `ng-growth-income-asset-validation` |
| `ng-plan-review` | 合并 | `ng-plan-create` |

## 历史来源

这份表记录 2026-10-15 的迁移，当时活动入口为 25 个；当前为 19 个，见
[最新迁移表](skills-consolidation-2026-10-28.md)。表中“归档”描述当时操作。

2026-10-28 按用户要求移除了根目录归档、工具与测试。原包及 manifest 可从
Git 提交 `1d23902` 的 `archive/skills/2026-10-15/` 路径查看。该路径现在不在
工作区中；优先使用替代入口，不要自动恢复重复技能。

当时的验证与安装操作记录也在该提交的本文件历史版本中；它们不代表当前
存在对应测试命令，亦不构成端到端模型质量证明。
