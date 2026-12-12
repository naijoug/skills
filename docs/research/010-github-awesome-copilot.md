# 010 · github/awesome-copilot — 分开只读审查与代码重构

[返回排名](README.md) · 插件集合 · [GitHub](https://github.com/github/awesome-copilot) · [★ 42,056](https://github.com/github/awesome-copilot/stargazers) · 2026-12-12

Awesome Copilot 展示了不同交付形式如何共存。以 PR 评审为例，阅读差异和按规范修改代码有两个完全不同的入口。

## 纵向拆解

1. **找资源**。目录把按文件匹配的指令、专用代理、技能、插件和示例配方分开。选择资源前先确定是想持续应用规则，还是只做一次任务。
2. **阅读差异**。`pr-review` 插件用路径和元数据聚合同一主题的文件，支持展开差异并对文件组、文件或局部改动提问。快照和回答留在当前会话。
3. **改动代码**。另一项 `review-and-refactor` 技能会读取项目约定并按需重构。只要求阅读 PR 时，应选择前一种能力。

### 两次变化

- [2026-10-09](https://github.com/github/awesome-copilot/commit/82701c24b99488536ca399ff4789a458b7a05db7) 加入只读 PR 审查画布。
- [2026-12-07](https://github.com/github/awesome-copilot/commit/b75025137c7fe456a39565ef317b7d0e63410cbd) 为目录里的画布扩展引入清单文件。

交互视图需要宿主能识别的扩展。单独拿走 Markdown 正文，并不会一并带走问答界面。

## 横向对照

- **与本仓库**　本地同样看重改动归属和证据范围，更强调留下下一位执行者可以接手的记录。上游的只读画布适合在当前会话快速理解改动。参见[本地依据](../../skills/manual/review/handoff-receipt/SKILL.md)。
- **与 [014 openai/plugins](014-openai-plugins.md)**　双方都按插件交付复合能力。Copilot 同时把文件指令列为独立类别，OpenAI 示例着重展示按应用组合的技能、连接与相关资源。

## 可以验证的改进

给本地导航增加“只读评审、生成文档、修改源码”三个可辨识的动作说明。用“仅判断当前计划是否完整”测试，预期只给结论，不重写原文件。

## 一手资料

[项目说明 · 661f6a79](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/README.md) · [只读 PR 插件](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/plugins/pr-review/README.md) · [插件清单](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/plugins/pr-review/plugin.json) · [评审与重构](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/skills/review-and-refactor/SKILL.md)
