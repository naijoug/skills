# 002 · obra/superpowers — 把设计、执行和验证串起来

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/obra/superpowers) · [★ 336,577](https://github.com/obra/superpowers/stargazers) · 2026-12-12

Superpowers 为一项跨文件改动规定了连续步骤。对本项目最有价值的问题是，交给下一位执行者时，计划里还少了哪些信息？

## 纵向拆解

1. **确定目标**。`brainstorming` 先确认问题与设计。设计得到认可后，`writing-plans` 逐项写明文件、接口、测试及预期结果。
2. **隔离执行**。进入执行时用工作树隔离改动并检查基线，再按任务采用子代理或当前会话执行。测试驱动开发和审查贯穿实现过程。
3. **结束分支**。`finishing-a-development-branch` 先查测试，再给出合并、发起 PR 或保留等分支处理选项。

### 两次变化

- [2026-09-25](https://github.com/obra/superpowers/commit/8ca22dba9a94f28898bbce59f2537ff4d87c747d) v6.4.2 精简了计划生成要求。
- [2026-12-12](https://github.com/obra/superpowers/commit/522986dabe61efd8bee711a6ffe30df679cf6195) v7.1.0 的发布记录进一步减少需求讨论中的提问，并强调加快小修复。

阶段清晰有利于接力，但小改动也要承担流程成本。两次调整都在压缩这部分开销。

## 横向对照

- **与本仓库**　两边都希望计划可执行、可核验。本地按请求区分计划、评审和执行，单独请求计划不会自动开始编码。参见[本地依据](../../skills/manual/plan/create/SKILL.md)。
- **与 [001 mattpocock/skills](001-mattpocock-skills.md)**　两边都有测试和审查。Superpowers 以设计完成等信号推进，Matt 的导航明确列出单会话、工单和原型等岔路。

## 可以验证的改进

用同一张跨模块需求卡，分别把普通任务清单和带文件、接口、验收信号的计划交给新会话。统计仍需追问的决策数，再用一行文案修正做反例，检查是否产生无关流程。

## 一手资料

[项目说明 · 522986da](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md) · [writing-plans](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md)
