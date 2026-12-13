# 010 · github/awesome-copilot — 分开只读审查与代码重构

[返回排名](README.md) · 插件集合 · [GitHub](https://github.com/github/awesome-copilot) · [★ 42,056](https://github.com/github/awesome-copilot/stargazers) · 2026-12-12

Awesome Copilot 展示了不同交付形式如何共存。以 PR 评审为例，阅读差异和按规范修改代码有两个完全不同的入口。

[按项目查文档和源码](sources.html#10) · [固定版本目录](https://github.com/github/awesome-copilot/tree/661f6a79af554bc8dde726805b757a35b3a6224a) · [跨产品设计参考](design.md)

## 纵向拆解

1. **找资源**。目录把按文件匹配的指令、专用代理、技能、插件和示例配方分开。选择资源前先确定是想持续应用规则，还是只做一次任务。
2. **阅读差异**。`pr-review` 插件用路径和元数据聚合同一主题的文件，支持展开差异并对文件组、文件或局部改动提问。快照和回答留在当前会话。
3. **改动代码**。另一项 `review-and-refactor` 技能会读取项目约定并按需重构。只要求阅读 PR 时，应选择前一种能力。

### 两次变化

- [2026-10-09](https://github.com/github/awesome-copilot/commit/82701c24b99488536ca399ff4789a458b7a05db7) 加入只读 PR 审查画布。
- [2026-12-07](https://github.com/github/awesome-copilot/commit/b75025137c7fe456a39565ef317b7d0e63410cbd) 为目录里的画布扩展引入清单文件。

交互视图需要宿主能识别的扩展。单独拿走 Markdown 正文，并不会一并带走问答界面。

## 从资源目录到可追问的 PR 画布

[项目网站](https://awesome-copilot.github.com/)可按资源类型浏览。团队约定优先看[文件指令](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/docs/README.instructions.md)，一次任务看[技能](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/docs/README.skills.md)，专职协作者看[代理](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/docs/README.agents.md)，需要整组能力再看[插件](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/docs/README.plugins.md)。[目录生成器](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/.github/scripts/catalog/generate-marketplace.mjs)将插件元数据汇入市场，PR 插件的界面和运行逻辑留在独立的扩展目录。

### 技术架构与状态

| 画布操作 | 后台如何处理 | 出错时应看哪里 |
| --- | --- | --- |
| 粘贴 PR 链接并加载 | [GitHub 客户端](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/github.mjs#L207)分页读变动文件，另取完整差异，映射到文件并核对数量、重复项和应有的文本补丁 | 文件列表与报告数量不一致、应有补丁缺失或差异过大时会中止。二进制文件不能当空白改动 |
| 等待分组 | [本地服务](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/server.mjs#L65)暂存数据并发出分组请求，完成前再取版本。[快照提交逻辑](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/review.mjs#L183)核对两端提交，每个文件只能属于一个主组 | 分析中有新提交、分组遗漏或重复，都不能发布该快照 |
| 展开和追问 | [选区逻辑](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/review.mjs#L210)从快照取组、文件、差异块或行范围。问题关联请求 ID 和提交标识 | [画布说明](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/README.md)区分同一会话重载和新会话。再次打开前应辨认所看的版本 |

**可借鉴的交互**　评审首页展示基线、目标提交、已覆盖文件数和未读分组。用[扩展测试](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/review.test.mjs)里的过期回答情形做验收。载入新版后，旧版回答即使晚到，也不得覆盖新版问题。要从提问转入重构，应单独确认改动范围。

## 横向对照

- **与本仓库**　本地同样看重改动归属和证据范围，更强调留下下一位执行者可以接手的记录。上游的只读画布适合在当前会话快速理解改动。参见[本地依据](../../skills/manual/review/handoff-receipt/SKILL.md)。
- **与 [014 openai/plugins](014-openai-plugins.md)**　双方都按插件交付复合能力。Copilot 同时把文件指令列为独立类别，OpenAI 示例着重展示按应用组合的技能、连接与相关资源。

## 可以验证的改进

给本地导航增加“只读评审、生成文档、修改源码”三个可辨识的动作说明。用“仅判断当前计划是否完整”测试，预期只给结论，不重写原文件。

## 一手资料

[项目说明 · 661f6a79](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/README.md) · [只读 PR 插件](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/plugins/pr-review/README.md) · [插件清单](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/plugins/pr-review/plugin.json) · [评审与重构](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/skills/review-and-refactor/SKILL.md)
