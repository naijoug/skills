# Skills 整理与内容仓库精简 — 2026-10-28

活动入口从 25 个减到 **19 个**：三个合并、两个下沉为文档、一个不可靠画像
管线停用。入口正文当次从 2,785 行降到 1,526 行；这不是实际 token 或延迟测量。
未使用使用频率遥测，取舍依据是职责重叠、知识增量与实现可靠性。

## 当前入口迁移

| 原 ID | 处理 | 当前入口或文档 | 原因 |
| --- | --- | --- | --- |
| `ng-review-deployed-is-not-public-go` | 合并 | `ng-review-agent-release-gate` 的 launch-status 模式 | 发布状态是发布证据审查的一个范围；普通应用不加载 Agent 专属控制 |
| `ng-review-audit-evidence-boundary` | 合并 | `ng-review-handoff-receipt` 的 evidence-boundary 模式 | 交接与审计报告共享声明、证据、受众和脱敏边界 |
| `ng-growth-evidence-card-loop` | 合并 | `ng-growth-personal-coach` 的 evidence-card 模式 | 能力证据是成长回顾的一种产物，不应成为每次编码的强制流程 |
| `ng-review-content-only-docs-proof-gate` | 下沉 | [内容验证](verification/content-only.md) | 仓库检查方法属于项目规范；无需独立选择一个 gate 技能 |
| `ng-plan-teaching` | 下沉 | [教学材料参考](workflows/teaching-plan.md) | 通用写作结构增量有限，按需阅读即可 |
| `ng-tool-who-am-i` | 停用 | Git 提交 `1d23902` 中的历史源码 | 四个已复现缺陷，加上未经验证的能力评分与固定画像措辞；不适合继续作为可用入口 |


合并保留主入口 ID，通过条件引用选择模式；不会把审查自动升级为发布或外联。
已停用画像管线的 HTML 嵌入、脱敏、嵌套消息与增量历史缺陷未在历史源码中修复。

## 用户确认后的目录清理

项目只保留技能内容和必要文档，保留 `.agents/` 及 `skills-lock.json`。
已移除根目录 `archive`、`scripts`、`tests`，以及旧 `.ref`、`.alma-snapshots`、
`.uploads`、项目 `.claude`、`summaries` 和 Python 缓存。Git 元数据保留。

技能包内的脚本属于技能能力的一部分，继续保留。独立包的引用检查、脚本
验证方法见 [编写说明](skill-authoring.md)。不再维护根目录测试与评分工具。

## 历史验证与安装边界

精简前的提交 `1d23902` 包含完整整理结果：33 项本地测试、19 个复制包检查、
6 条确定性路由与 285 条评分冒烟样例当时通过。评分冒烟读取标准答案，不是
真实模型评测。上述结果是历史记录；当前没有对应的根目录测试入口。

此前修复了 Claude 的 in-english 失效软链接；本次删除项目 `.claude` 不删除
用户全局安装。六个退役技能当时未发现独立安装副本。微信读书项目安装项
仅修补接口升级提示的信任边界，API 版本与来源锁保留；重装可能覆盖本地修补。
本轮清理没有修改该安装项，也没有执行真实外部账号操作。

## 从 Git 查看历史

删除的目录、manifest 与旧审查记录仍存在于提交 `1d23902`。例如：

```bash
git show 1d23902:archive/skills/2026-10-28/manifest.json
git show 1d23902:docs/skills-consolidation-2026-10-28.md
```

这些是历史对象路径，不是当前工作区文件。需要旧内容时先只读查看，只有用户
明确要求才恢复目录。合并项优先使用当前模式，避免重新引入重复技能。
