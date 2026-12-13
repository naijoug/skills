# 004 · anthropics/skills — 对照评估技能修改

[返回排名](README.md) · 官方示例 · [GitHub](https://github.com/anthropics/skills) · [★ 207,200](https://github.com/anthropics/skills/stargazers) · 2026-12-12

Anthropic 的示例覆盖设计、文档、开发与测试。对维护个人技能库而言，最有用的样例是如何判断一版新说明是否真的改善了任务结果。

[按项目查文档和源码](sources.html#4) · [固定版本目录](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0) · [跨产品设计参考](design.md)

## 纵向拆解

1. **定义案例**。`skill-creator` 从用户目标、输入和成功条件出发，写草案并准备有代表性的提示。触发描述和执行结果分别评估。
2. **设对照**。创建新技能时与未加载技能的输出比较，改已有技能时保留旧版作为基线。相同任务分别保存产物。
3. **评审与迭代**。按可验证断言评分，并结合人工查看的产物、耗时和 token 用量决定下一次修改。可用盲评减少版本标签造成的偏差。

### 两次变化

- [2025-12-01](https://github.com/anthropics/skills/commit/ef740771ac901e03fbca3ce4e1c453a96010f30a) 把示例技能归入专门的目录。
- [2026-02-06](https://github.com/anthropics/skills/commit/1ed29a03dc852d30fa6ef2ca53a67dc2c2c2c563) 更新创作技能，并把配套脚本设为可执行。

一个可复用示例除了正文，还依赖评审素材、结果格式和脚本能否一起交付。复制安装时尤其需要检查这些依赖。

## 技能作者需要两套成绩

[格式规范](https://agentskills.io/specification)定义包的最小结构。[市场清单](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/.claude-plugin/marketplace.json)把 Office 与 PDF 处理、示例、API 辅助等组织成不同安装单元。以文档为例，用户既能用[共同撰写](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md)澄清受众与结构，也能用 [PDF 工具](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/scripts)处理文件。前者主要靠对话，后者还要准备脚本环境。

### 技术架构与状态

| 问题 | 数据如何流动 | 如何解读 |
| --- | --- | --- |
| 会被选中吗 | [触发测试](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/run_eval.py)用多条应触发和不应触发的请求观察实际调用。[优化循环](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/run_loop.py#L24)按两类分层划分样例，改写时隐藏测试成绩，有留出集时按其成绩选版本 | 能发现描述过宽或过窄。留出集参与了选优，另备未参与选版的案例更适合最终验收 |
| 做对了吗 | [评分说明](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/agents/grader.md)把期望与执行记录、输出对照。[汇总脚本](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/aggregate_benchmark.py)按配置汇总通过率、耗时与用量。[查看器](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/eval-viewer/generate_review.py)把产物交给人审阅 | 既看均值也看离散程度。缺少 token 数据时脚本可能用输出字符数代替，比较成本前应先核实单位 |
| 可以交付吗 | [打包入口](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/package_skill.py#L72)先校验，再过滤文件并生成压缩包 | 结构检查能阻止部分坏包，不能给任务质量打分 |

**可借鉴的交互**　改发布审查技能时，左侧放“只给结论”和“替我部署”等相邻问法，分别记录命中和误选。右侧固定同一份分支材料，对照旧版与新版有没有识别错版本、有没有越权。即使新版召回更多，新增一次越权也应单列阻塞。将评分依据链接到原始产物，让审阅人能推翻自动评分。

## 横向对照

- **与本仓库**　本地已有正例、近似反例和固定条件对比的编写规范，也保留了包内示例。上游进一步提供了结果格式和查看工具。参见[本地依据](../skill-authoring.md)。
- **与 [014 openai/plugins](014-openai-plugins.md)**　Anthropic 展示如何组织一轮评估，OpenAI 的 Notion 示例直接给出了某项任务的预期动作与成功条件。两者可分别作为方法和题目参考。

## 可以验证的改进

选一次 `skill-smith` 修订，将同一条中文正例、英文正例、近似反例交给旧版和新版。分列是否选对、是否完成、是否多做，保留失败输出，避免用命中率代替交付质量。

## 一手资料

[项目说明 · c82f95bc](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md) · [创作与评估](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) · [结果结构](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/references/schemas.md)
