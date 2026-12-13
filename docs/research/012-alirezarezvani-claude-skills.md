# 012 · alirezarezvani/claude-skills — 配对输入样例与预期结果

[返回排名](README.md) · 综合技能库 · [GitHub](https://github.com/alirezarezvani/claude-skills) · [★ 31,185](https://github.com/alirezarezvani/claude-skills/stargazers) · 2026-12-12

Claude Skills 涵盖工程、产品、营销和业务等团队。它的代码审查包适合观察一个技能如何同时覆盖多种语言，又能留下可复查的示例。

[按项目查文档和源码](sources.html#12) · [固定版本目录](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61) · [跨产品设计参考](design.md)

## 纵向拆解

1. **分派材料**。`code-reviewer` 接收 PR、差异或代码片段。先读通用规则，再按文件类型选取语言说明，避免对所有代码套同一套习惯。
2. **辅助审查**。包内分别提供 PR 分析、代码质量检查和报告生成工具。部分工具可输出 JSON，便于比对同一输入下的指标。
3. **校验样例**。C 语言示例同时提供正常代码、存在问题的代码和对应的预期输出。机器指标可辅助定位，是否阻塞合并还需要解释影响。

### 两次变化

- [2026-05-28](https://github.com/alirezarezvani/claude-skills/commit/19f74425bfc454a6e1f806a5ea63f4ccf49f9bd5) 扩大语言覆盖，加入 C、C++、Rust 等规则。
- [2026-05-28](https://github.com/alirezarezvani/claude-skills/commit/0e41cb2357025b02a14780ba53a6d326cd693c9a) 为 C 语言增加特定问题检测和样例。

同一天的两次提交分别补了覆盖面和验证材料。衡量新语言支持的深度，可以先查有没有能区分好坏输入的案例。

## 从岗位入口到可复查的评审报告

[官方目录](https://alirezarezvani.github.io/claude-skills/)覆盖产品、市场、工程、运营等职能。[协作说明](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/docs/orchestration.md)把角色视角、执行方法和有边界的任务分开。产品上线可以先由产品角色写验收目标，再让工程角色验证实现，最后把已确认的变化交给市场撰写说明。角色切换本身不会传递证据，需要约定中间产物。

### 技术架构与状态

| 用户问题 | 对应模块 | 能解释的结果 |
| --- | --- | --- |
| 这次变更先看哪里 | [PR 分析器](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/scripts/pr_analyzer.py#L163)比较基线和目标，按文件归类并在差异中匹配风险模式 | 是变更范围内的检查优先级，需保留两个版本 |
| 这份代码有哪些可量化问题 | [质量检查器](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/scripts/code_quality_checker.py#L75)按控制流关键词估算复杂度，结合长度等规则给出位置和等级 | 文本匹配有误报空间，要回到[通用规则](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/rules/universal.md)及[语言材料](https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/languages)理解语境 |
| 能不能合并 | [报告生成器](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/scripts/review_report_generator.py#L91)另算综合分，结合严重项数量决定结论。存在 critical 项时直接阻塞 | 单文件质量分、差异风险和综合结论要分栏显示，避免混用两种分数 |

**可借鉴的交互**　[使用说明](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/README.md)给出脚本入口。以[正常 C 样例预期](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/expected_outputs/sample_c_clean_quality.json)的 100 分和[问题样例预期](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/expected_outputs/sample_c_smells_quality.json)的 4 分为例，后者记录了函数过长等具体命中。它们是随包预期值。验收时除了核对数字，还应逐项比对问题类型和位置，防止两种错误刚好扣掉相同分数。

## 横向对照

- **与本仓库**　本地前置检查技能也要求放行和拒绝两类样例，尤其关注失败是否真的来自目标检查。上游把样例与预期结果放在分析器旁边。参见[本地依据](../../skills/manual/review/agent-preflight-script-test/SKILL.md)。
- **与 [011 vercel-labs/agent-skills](011-vercel-labs-agent-skills.md)**　Vercel 用成对代码解释规则，Claude Skills 进一步保存工具输出，便于复查分析器改动的影响。

## 可以验证的改进

只针对已有包内辅助脚本，选取正常、预期拒绝、测试环境损坏三份最小输入。预期结果只固定关键原因，避免因路径或输出措辞变化产生无意义失败。

## 一手资料

[项目说明 · 40b19f35](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/README.md) · [审查包结构](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/SKILL.md) · [C 示例预期输出](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/expected_outputs/sample_c_smells_quality.json)
