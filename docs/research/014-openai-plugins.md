# 014 · openai/plugins — 把连接、任务和验收放在一起

[返回排名](README.md) · 官方示例 · [GitHub](https://github.com/openai/plugins) · [★ 8,640](https://github.com/openai/plugins/stargazers) · 2026-12-12

OpenAI Plugins 展示了 Codex 如何按应用交付能力。Notion 研究包能帮助区分一份研究说明、执行它需要的服务，以及如何判断结果合格。

[按项目查文档和源码](sources.html#14) · [固定版本目录](https://github.com/openai/plugins/tree/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96) · [跨产品设计参考](design.md)

## 纵向拆解

1. **声明依赖**。插件以 `.codex-plugin/plugin.json` 为入口，可配技能、应用连接和 MCP 配置。默认目录和 API 密钥登录用户的目录分开维护。
2. **组织研究**。Notion 示例先查找与读取相关页面，再按研究目的组织摘要、对比或报告。工具不可用时，说明要求停止重复尝试并提示连接问题。
3. **检查产物**。配套评估样例给出研究请求、预期动作和成功条件，核对是否综合多个来源、保留页面引用并把结果写到合适位置。

### 两次变化

- [2026-06-04](https://github.com/openai/plugins/commit/19c79e10f605c8b00bde302e283bb220c49ede4f) 调整 Box 和 Notion 指引，避免反复调用不可用工具。
- [2026-06-16](https://github.com/openai/plugins/commit/3e1ccdb3e06f39c97d2b2d05d045e085b16cb854) 为技能型插件增加单独的 API 用户目录。

工具是否可用和用户能看到哪些插件，是两层不同的条件。文档需要说明缺哪一层会影响交付的哪一步。

## 从插件可见到研究页面可用

[官方插件说明](https://learn.chatgpt.com/docs/plugins)介绍宿主侧的插件能力。仓库同时提供面向应用的 Notion、Figma，以及面向开发场景的 iOS、macOS、Web 等包。以 [Notion 使用说明](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/README.md)为例，一份连接可支撑规格拆解、资料研究、会议准备和知识沉淀，用户只需选择当前任务。

### 技术架构与状态

1. **目录决定展示范围**　[默认市场](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/.agents/plugins/marketplace.json)和 [API 登录市场](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/.agents/plugins/api_marketplace.json)分别组织可选项。目录项包含来源和策略。排查“找不到插件”时先核对登录方式与目录，再看连接。
2. **清单绑定组件**　[Notion 清单](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/.codex-plugin/plugin.json)指定展示信息、技能目录、[应用身份](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/.app.json)与 [MCP 服务](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/.mcp.json)。清单写有读写能力，实际可用工具与具体页面权限仍由当前工作区决定。此处看到的是接入配置，服务端授权逻辑不在该仓库。
3. **技能处理材料**　[研究入口](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/SKILL.md#L13)先检索，再取有效的 Notion 对象，按简报、摘要、比较或综合报告组织。新建要有父级，更新前先读旧页。外部搜索结果不能直接作为 Notion 页面去取。工具缺失时停止重复调用。
4. **本地状态是另一种实现**　同仓库的 [Product Design 使用说明](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/product-design/skills/user-context/SKILL.md)允许保存设计来源。[预检脚本](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/product-design/skills/user-context/scripts/user_context_preflight.py)解析本地状态目录并读取上下文，返回结构化结果。无法持久化时只能在当前对话使用。

**可借鉴的交互**　将“已连接、可读、草稿就绪、可写、已发布”分开显示。用[认证方案研究案例](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/basic-research.json)验收时检查多页引用、结构与落点，再模拟来源可读而父页不可写。应保留带引用的草稿，明确哪一步未完成，成功后才展示目标页链接。

**复核提示**　[案例目录说明](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/README.md)把该文件举例为季度路线图，实际 JSON 问的是 API 认证。案例里的短名 `research-documentation` 与入口 `notion-research-documentation` 也不同。本文按 JSON 解释任务，按技能正文定位入口，未假设工具会自动映射短名。另见[打包锁文件](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/plugin.lock.json)，其中版本为 `0.1.0`，插件清单为 `0.1.7`。定位本次材料以仓库提交为准。

## 横向对照

- **与本仓库**　本地 `ng-tool-ref` 也把参考资料转化为可复查的决策依据，目标是仓库里的笔记与参考源码。Notion 工作流依赖已连接的工作区并以在线页面为交付物。参见[本地依据](../../skills/manual/tool/ref/SKILL.md)。
- **与 [004 anthropics/skills](004-anthropics-skills.md)**　两者都把说明和评估素材放进技能包。OpenAI 示例聚焦特定应用动作，Anthropic 的创作工具更强调跨版本比较。

## 可以验证的改进

给研究类技能设计一个来源可读但目标不可写的案例。检查结果能否区分已整理的引用、已落地的文件和未完成的发布，避免把草稿说成线上页面。

## 一手资料

[项目说明 · 31d70cc1](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/README.md) · [Notion 研究技能](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/SKILL.md) · [验收案例](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/basic-research.json)
