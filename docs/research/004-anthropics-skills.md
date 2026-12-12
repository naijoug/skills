# 004 · anthropics/skills — 对照评估技能修改

[返回排名](README.md) · 官方示例 · [GitHub](https://github.com/anthropics/skills) · [★ 207,200](https://github.com/anthropics/skills/stargazers) · 2026-12-12

Anthropic 的示例覆盖设计、文档、开发与测试。对维护个人技能库而言，最有用的样例是如何判断一版新说明是否真的改善了任务结果。

## 纵向拆解

1. **定义案例**。`skill-creator` 从用户目标、输入和成功条件出发，写草案并准备有代表性的提示。触发描述和执行结果分别评估。
2. **设对照**。创建新技能时与未加载技能的输出比较，改已有技能时保留旧版作为基线。相同任务分别保存产物。
3. **评审与迭代**。按可验证断言评分，并结合人工查看的产物、耗时和 token 用量决定下一次修改。可用盲评减少版本标签造成的偏差。

### 两次变化

- [2025-12-01](https://github.com/anthropics/skills/commit/ef740771ac901e03fbca3ce4e1c453a96010f30a) 把示例技能归入专门的目录。
- [2026-02-06](https://github.com/anthropics/skills/commit/1ed29a03dc852d30fa6ef2ca53a67dc2c2c2c563) 更新创作技能，并把配套脚本设为可执行。

一个可复用示例除了正文，还依赖评审素材、结果格式和脚本能否一起交付。复制安装时尤其需要检查这些依赖。

## 横向对照

- **与本仓库**　本地已有正例、近似反例和固定条件对比的编写规范，也保留了包内示例。上游进一步提供了结果格式和查看工具。参见[本地依据](../skill-authoring.md)。
- **与 [014 openai/plugins](014-openai-plugins.md)**　Anthropic 展示如何组织一轮评估，OpenAI 的 Notion 示例直接给出了某项任务的预期动作与成功条件。两者可分别作为方法和题目参考。

## 可以验证的改进

选一次 `skill-smith` 修订，将同一条中文正例、英文正例、近似反例交给旧版和新版。分列是否选对、是否完成、是否多做，保留失败输出，避免用命中率代替交付质量。

## 一手资料

[项目说明 · c82f95bc](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/README.md) · [创作与评估](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) · [结果结构](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/references/schemas.md)
