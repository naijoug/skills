# 002 · obra/superpowers — 把设计、执行和验证串起来

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/obra/superpowers) · [★ 336,577](https://github.com/obra/superpowers/stargazers) · 2026-12-12

Superpowers 为一项跨文件改动规定了连续步骤。对本项目最有价值的问题是，交给下一位执行者时，计划里还少了哪些信息？

[按项目查文档和源码](sources.html#2) · [固定版本目录](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) · [跨产品设计参考](design.md)

## 纵向拆解

1. **确定目标**。`brainstorming` 先确认问题与设计。设计得到认可后，`writing-plans` 逐项写明文件、接口、测试及预期结果。
2. **隔离执行**。进入执行时用工作树隔离改动并检查基线，再按任务采用子代理或当前会话执行。测试驱动开发和审查贯穿实现过程。
3. **结束分支**。`finishing-a-development-branch` 先查测试，再给出合并、发起 PR 或保留等分支处理选项。

### 两次变化

- [2026-09-25](https://github.com/obra/superpowers/commit/8ca22dba9a94f28898bbce59f2537ff4d87c747d) v6.4.2 精简了计划生成要求。
- [2026-12-12](https://github.com/obra/superpowers/commit/522986dabe61efd8bee711a6ffe30df679cf6195) v7.1.0 的发布记录进一步减少需求讨论中的提问，并强调加快小修复。

阶段清晰有利于接力，但小改动也要承担流程成本。两次调整都在压缩这部分开销。

## 从一次会话到可恢复的开发过程

从[移植指南](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/porting-to-a-new-harness.md)能看出，产品首先要让代理在合适的时刻想起流程。用户描述目标后，设计、计划、执行和结束分支各有入口。独立问题还可走[系统化调试](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md)、[接收审查意见](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md)和[完成前验证](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md)。这些入口让用户在流程中途加入，无需重做需求讨论。

### 技术架构与状态

| 层次 | 实现 | 对使用者的影响 |
| --- | --- | --- |
| 会话启动 | Claude 的[事件配置](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks.json)在启动、清空和压缩时运行[注入脚本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/session-start)，读入 `using-superpowers`。OpenCode 有[独立适配器](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.opencode/plugins/superpowers.js) | 复制技能目录只带走正文。是否在会话开始时加载，要查宿主接入方式 |
| 计划执行 | [子代理流程](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md)给每项工作新的上下文，按规格与质量做任务评审，最后审整条分支。也可按[当前会话执行](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md) | 长任务能隔离上下文，但每轮审查都有成本 |
| 进度隔离 | [工作目录脚本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace)按计划名建目录，用 `plan-path` 标记所有者，同名异路径时另取目录。[恢复规则](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/references/resuming.md)再核对 `progress.md` 首行 | 已完成任务可跳过，修复到一半的任务从下一轮接续，其他计划的记录不动 |
| 交付证据 | [差异打包脚本](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/review-package)用任务起点和终点生成提交列表、统计与净差异。[最终评审](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/references/final-review.md)先提取裁决和延后项再清理临时材料 | 一个任务有多次提交时，审查覆盖整段。临时目录清理前需要交付仍有价值的决定 |

**可借鉴的交互**　恢复页要显示计划路径、最近完成项、待复核差异和上次失败原因。用两个目录下同名的 `plan.md` 验收，A 已完成第 1 项，B 在第 1 项修复中。打开 B 只能继续修复，不得沿用 A 的完成状态。另参照[测试说明](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/testing.md)分别检查脚本行为和实际会话行为。

**复核提示**　测试说明提到的 `evals/` 不在这个提交的[根目录](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)，实际随仓库提供的是[测试目录](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/tests)。说明另指向 [superpowers-evals](https://github.com/prime-radiant-inc/superpowers-evals/)，本文未把外部评估环境算作内置组件。

## 横向对照

- **与本仓库**　两边都希望计划可执行、可核验。本地按请求区分计划、评审和执行，单独请求计划不会自动开始编码。参见[本地依据](../../skills/manual/plan/create/SKILL.md)。
- **与 [001 mattpocock/skills](001-mattpocock-skills.md)**　两边都有测试和审查。Superpowers 以设计完成等信号推进，Matt 的导航明确列出单会话、工单和原型等岔路。

## 可以验证的改进

用同一张跨模块需求卡，分别把普通任务清单和带文件、接口、验收信号的计划交给新会话。统计仍需追问的决策数，再用一行文案修正做反例，检查是否产生无关流程。

## 一手资料

[项目说明 · 522986da](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md) · [writing-plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md)
