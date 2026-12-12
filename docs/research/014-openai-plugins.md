# 014 · openai/plugins — 把连接、任务和验收放在一起

[返回排名](README.md) · 官方示例 · [GitHub](https://github.com/openai/plugins) · [★ 8,640](https://github.com/openai/plugins/stargazers) · 2026-12-12

OpenAI Plugins 展示了 Codex 如何按应用交付能力。Notion 研究包能帮助区分一份研究说明、执行它需要的服务，以及如何判断结果合格。

## 纵向拆解

1. **声明依赖**。插件以 `.codex-plugin/plugin.json` 为入口，可配技能、应用连接和 MCP 配置。默认目录和 API 密钥登录用户的目录分开维护。
2. **组织研究**。Notion 示例先查找与读取相关页面，再按研究目的组织摘要、对比或报告。工具不可用时，说明要求停止重复尝试并提示连接问题。
3. **检查产物**。配套评估样例给出研究请求、预期动作和成功条件，核对是否综合多个来源、保留页面引用并把结果写到合适位置。

### 两次变化

- [2026-06-04](https://github.com/openai/plugins/commit/19c79e10f605c8b00bde302e283bb220c49ede4f) 调整 Box 和 Notion 指引，避免反复调用不可用工具。
- [2026-06-16](https://github.com/openai/plugins/commit/3e1ccdb3e06f39c97d2b2d05d045e085b16cb854) 为技能型插件增加单独的 API 用户目录。

工具是否可用和用户能看到哪些插件，是两层不同的条件。文档需要说明缺哪一层会影响交付的哪一步。

## 横向对照

- **与本仓库**　本地 `ng-tool-ref` 也把参考资料转化为可复查的决策依据，目标是仓库里的笔记与参考源码。Notion 工作流依赖已连接的工作区并以在线页面为交付物。参见[本地依据](../../skills/manual/tool/ref/SKILL.md)。
- **与 [004 anthropics/skills](004-anthropics-skills.md)**　两者都把说明和评估素材放进技能包。OpenAI 示例聚焦特定应用动作，Anthropic 的创作工具更强调跨版本比较。

## 可以验证的改进

给研究类技能设计一个来源可读但目标不可写的案例。检查结果能否区分已整理的引用、已落地的文件和未完成的发布，避免把草稿说成线上页面。

## 一手资料

[项目说明 · 31d70cc1](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/README.md) · [Notion 研究技能](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/SKILL.md) · [验收案例](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/basic-research.json)
