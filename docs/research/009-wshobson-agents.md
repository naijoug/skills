# 009 · wshobson/agents — 跨宿主复用同一套审查方法

[返回排名](README.md) · 插件集合 · [GitHub](https://github.com/wshobson/agents) · [★ 43,478](https://github.com/wshobson/agents/stargazers) · 2026-12-12

wshobson/agents 将专业角色、技能和命令放在同一主题插件中。研究它时，需要分开看哪些内容可移植，哪些能力由宿主提供。

[按项目查文档和源码](sources.html#9) · [固定版本目录](https://github.com/wshobson/agents/tree/5f9deaac0f4162d47171d2ba67981ef7ddac9252) · [跨产品设计参考](design.md)

## 纵向拆解

1. **组织源文件**。作者维护一套以 Markdown 为主的源文件。部分宿主直接使用原包，其余通过适配生成角色配置、技能或提示模板。
2. **拆分评审**。以 `multi-reviewer-patterns` 为例，不同角色独立看不同质量维度，再按位置和问题本身判断是否重复。
3. **合并发现**。同一行同一问题合并并保留来源，同一行不同问题分别记录。合并时若严重程度冲突，该技能取较高级别。静态评分另有内容摘要和快照，用于检查评分变化。

### 两次变化

- [2026-02-05](https://github.com/wshobson/agents/commit/0752775afcfdbaa409a61704ecc7a72fc421c1eb) 加入用于多代理团队协作的插件。
- [2026-11-22](https://github.com/wshobson/agents/commit/12bcec79ec7f24868bc75fe8cd21428ebf5e96d0) 增加特定工作流的实测评分卡。

静态检查可以回答包结构或评分是否变化。工作流实测才触及任务结果，且结论只适用于被测组合。

## 同一套评审如何交给不同宿主

按[插件目录](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/plugins.md)选择主题，按[角色目录](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/agents.md)确定谁负责，再查[使用指南](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/usage.md)决定调用方式。只需要一份审查准则时可以只取技能。需要角色、命令或并行协作时，还要看[宿主能力表](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/harnesses.md)。

### 技术架构与状态

1. **统一源文件**　[架构说明](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/architecture.md)把 `plugins/` 下的角色、技能、命令当作来源。[能力定义](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/tools/adapters/capabilities.py)分别记录命令、角色、工具限制、并行和钩子支持。安装成功后仍有必要展示哪些行为会降级。
2. **适配与校验**　以 [Codex 适配器](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/tools/adapters/codex.py#L268)为例，生成角色配置、处理命令与技能同名、把超长正文拆到引用文件。[结构校验器](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/tools/validate_generated.py)解析生成物、报告路径和问题。它能发现格式错误，无法证明不同模型执行结果相同。
3. **合并与验收**　[多评审者规则](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/agent-teams/skills/multi-reviewer-patterns/SKILL.md#L43)先比位置再比问题，保留贡献者。[实测规则](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/verified/README.md#L37)另设[判定程序](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/tools/verified/judge.py)，检查保护文件、隐藏测试、构建及遇到歧义是否停下来提问。该组成绩对应具体工作流、模型和案例，不能套给整个免费目录。

**可借鉴的交互**　一个文件同一行收到“空输入崩溃”两份、“错误信息不清楚”一份。合并页应显示两项、三个来源。对第一项同时保留两位评审者的原始严重度和依据，允许复核者写下最终判断。切换宿主后，若角色只剩普通技能，要在启动前提示。

## 横向对照

- **与本仓库**　本地仅在明确要求时交叉审查，遇到意见分歧时按代码证据判断。可借鉴上游按问题去重的做法，严重程度仍要单独核实。参见[本地依据](../../skills/manual/plan/create/references/cross-review.md)。
- **与 [006 addyosmani/agent-skills](006-addyosmani-agent-skills.md)**　Addy 的发布命令规定评审角色及最终结论，这里的合并规则可以独立用于代码、计划或其他评审。

## 可以验证的改进

构造三条评审意见，其中两条描述同一问题，第三条位于同一行但根因不同。理想结果保留两个问题和三条来源，避免按行号直接去重。

## 一手资料

[项目说明 · 5f9deaac](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/README.md) · [多评审者合并规则](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/plugins/agent-teams/skills/multi-reviewer-patterns/SKILL.md) · [静态评估说明](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/evals/README.md)
