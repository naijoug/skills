# 012 · alirezarezvani/claude-skills — 配对输入样例与预期结果

[返回排名](README.md) · 综合技能库 · [GitHub](https://github.com/alirezarezvani/claude-skills) · [★ 31,185](https://github.com/alirezarezvani/claude-skills/stargazers) · 2026-12-12

Claude Skills 涵盖工程、产品、营销和业务等团队。它的代码审查包适合观察一个技能如何同时覆盖多种语言，又能留下可复查的示例。

## 纵向拆解

1. **分派材料**。`code-reviewer` 接收 PR、差异或代码片段。先读通用规则，再按文件类型选取语言说明，避免对所有代码套同一套习惯。
2. **辅助审查**。包内分别提供 PR 分析、代码质量检查和报告生成工具。部分工具可输出 JSON，便于比对同一输入下的指标。
3. **校验样例**。C 语言示例同时提供正常代码、存在问题的代码和对应的预期输出。机器指标可辅助定位，是否阻塞合并还需要解释影响。

### 两次变化

- [2026-05-28](https://github.com/alirezarezvani/claude-skills/commit/19f74425bfc454a6e1f806a5ea63f4ccf49f9bd5) 扩大语言覆盖，加入 C、C++、Rust 等规则。
- [2026-05-28](https://github.com/alirezarezvani/claude-skills/commit/0e41cb2357025b02a14780ba53a6d326cd693c9a) 为 C 语言增加特定问题检测和样例。

同一天的两次提交分别补了覆盖面和验证材料。衡量新语言支持的深度，可以先查有没有能区分好坏输入的案例。

## 横向对照

- **与本仓库**　本地前置检查技能也要求放行和拒绝两类样例，尤其关注失败是否真的来自目标检查。上游把样例与预期结果放在分析器旁边。参见[本地依据](../../skills/manual/review/agent-preflight-script-test/SKILL.md)。
- **与 [011 vercel-labs/agent-skills](011-vercel-labs-agent-skills.md)**　Vercel 用成对代码解释规则，Claude Skills 进一步保存工具输出，便于复查分析器改动的影响。

## 可以验证的改进

只针对已有包内辅助脚本，选取正常、预期拒绝、测试环境损坏三份最小输入。预期结果只固定关键原因，避免因路径或输出措辞变化产生无意义失败。

## 一手资料

[项目说明 · 40b19f35](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/README.md) · [审查包结构](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/SKILL.md) · [C 示例预期输出](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/expected_outputs/sample_c_smells_quality.json)
