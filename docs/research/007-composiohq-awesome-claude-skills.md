# 007 · ComposioHQ/awesome-claude-skills — 从本地内容延伸到外部应用

[返回排名](README.md) · 综合技能库 · [GitHub](https://github.com/ComposioHQ/awesome-claude-skills) · [★ 81,493](https://github.com/ComposioHQ/awesome-claude-skills/stargazers) · 2026-12-12

Composio 的 Awesome Claude Skills 同时有外部推荐、本仓库可读的技能包和应用连接插件。区分三者，才能判断一项能力需要安装什么。

## 纵向拆解

1. **内容生成**。以 `changelog-generator` 为例，用户给出版本区间或时间范围，技能从提交记录提取变化，按类型归类。
2. **面向读者改写**。把技术提交翻译成用户能理解的收益，省去不影响用户的内部细节，得到可审阅的更新说明。
3. **外部操作**。需要在其他应用中创建事项或发送内容时，项目另有 `connect-apps` 插件和连接配置。生成说明本身没有完成发送。

### 两次变化

- [2025-10-17](https://github.com/ComposioHQ/awesome-claude-skills/commit/044d48b594f060c164f3b20fac9ea01374721bca) 初始技能提交包含从提交历史生成更新说明的工作流。
- [2026-05-22](https://github.com/ComposioHQ/awesome-claude-skills/commit/449dec0f96d4b5be5f6de7fbc9cd5b4ff6e46a43) 目录新增撰写博客的技能条目。

目录的覆盖面随收录增加而扩大。评估某项能力时仍要追到实际技能文件，才能知道它交付草稿还是能操作第三方应用。

## 横向对照

- **与本仓库**　双方都把工程证据加工给下一位读者。本地交接侧重所有权、已核实内容和披露范围，变更日志侧重用户能感知的变化。参见[本地依据](../../skills/manual/review/handoff-receipt/SKILL.md)。
- **与 [014 openai/plugins](014-openai-plugins.md)**　Composio 用独立连接入口覆盖多种应用。OpenAI 示例按单个产品把服务连接、技能和配套资源归到同一插件目录。

## 可以验证的改进

给定一组虚构提交，分别要求内部交接和公开更新说明。前者应保留未验证项，后者应删除内部标识，两个任务都不应触发发送。

## 一手资料

[项目说明 · be2a4069](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/README.md) · [变更日志生成器](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/changelog-generator/SKILL.md)
