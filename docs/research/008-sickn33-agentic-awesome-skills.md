# 008 · sickn33/agentic-awesome-skills — 记录为何选择这一组技能

[返回排名](README.md) · 综合技能库 · [GitHub](https://github.com/sickn33/agentic-awesome-skills) · [★ 51,372](https://github.com/sickn33/agentic-awesome-skills/stargazers) · 2026-12-12

Agentic Awesome Skills 将技能库和 AAS Core 放在一起。面对大量重名或相似的审查技能，它让选用理由也成为可回看的材料。

[按项目查文档和源码](sources.html#8) · [固定版本目录](https://github.com/sickn33/agentic-awesome-skills/tree/71a8c1ccd35076e8d63d72d3a2f87305d4d69517) · [跨产品设计参考](design.md)

## 纵向拆解

1. **搜索候选**。代理检索本地目录、读取候选内容。例如通用审查清单涵盖功能、性能和可维护性，未必适合替代具体的组件测试。
2. **选定组合**。Workbench 导入功能的 QA 案例记录了七个技能的分工、比较过的备选项以及未选原因。类型检查与运行时数据验证被分别处理。
3. **回查结果**。案例保存选择证据、组合文件、计划和实际检查的范围。项目将预览与执行分开，README 仍把应用和恢复标为实验功能。

### 两次变化

- [2026-09-05](https://github.com/sickn33/agentic-awesome-skills/commit/bc8bfa173c998672b7f311bedba334d79ae20b47) 发布可复查的评审工作流示例。
- [2026-12-10](https://github.com/sickn33/agentic-awesome-skills/commit/34277ac3932b0fde4b206c1de1e2e6fa8adbc23b) 撤下 AAS Core 的 npm 分发方式，保留本地配置路径。

保存选择依据有利于下次复查。分发方式也会变，复现旧流程时应一并记录目录版本与获取途径。

## 为什么选了这七个技能

[官方使用指南](https://aaskills.tech/docs/aas-core/)区分在对话里临时查技能、为某个宿主准备组合、复查现有组合。先在[目录](https://aaskills.tech/core/)获得候选，代理结合项目取舍。Core 负责精确记录和校验，判断是否合适仍由代理和人承担。

### 技术架构与状态

| 用户看到的步骤 | 实现与持久化对象 | 能核实到哪一步 |
| --- | --- | --- |
| 查找、展开 | [检索模块](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/search.js)检查分页、匹配参数和过滤条件。[MCP 服务](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/mcp/server.js)向宿主暴露工具 | 可以知道返回了哪些 ID、实际打开了哪些包。应防止在查询词里放入私有内容 |
| 保留选择 | [组合函数](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/selection.js)按提供的 ID 读取技能，将目标宿主和范围、项目约束、目录版本与摘要写进 `aas-stack.json` | 能复现同一选择。未被采纳的候选及理由需另看证据 |
| 检查依据 | [证据结构](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/evidence.js)把能力维度、项目指纹、清单摘要与会话操作关联。[证据说明](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/users/aas-core.md#L297)区分服务记录的调用与代理自述的覆盖范围 | 摘要可以发现内容变化，不能证明推荐最优或签发者身份 |
| 预览变更 | [计划代码](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/stack/plan.js#L53)校验版本、目录、目标及安装状态。[预览约定](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/users/aas-core.md#L340)只写指定计划文件，应用与恢复仍属实验能力 | 用户确认前可查看目标和操作，看到计划不能推断目标已安装 |

**可借鉴的交互**　沿用 [Workbench 案例](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/examples/workflows/workbench-qa/README.md)，给“导入 JSON 后页面崩溃”展示选用原因。类型定义约束编译期，外部文件还需运行时校验。若换了目录版本再导入原证据，应明确指出哪份清单需要重算，并保留原始选择供比较。

## 横向对照

- **与本仓库**　本地路由例子标明某个请求该选哪个包、该排除哪个包。AAS 案例还解释一次真实任务中多个候选如何取舍。参见[本地依据](../skill-authoring.md)。
- **与 [009 wshobson/agents](009-wshobson-agents.md)**　AAS 在任务发生时组合技能，wshobson 预先把角色、技能与命令编入主题插件。前者更灵活，后者便于团队复用相同组合。

## 可以验证的改进

在“审查计划”和“评估发布”容易混淆的样例旁加一条排除理由。换一位读者复选，检查对方能否说出为什么没有调用另一技能。

## 一手资料

[项目说明 · 71a8c1cc](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/README.md) · [Workbench 案例](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/examples/workflows/workbench-qa/README.md) · [审查清单](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/skills/code-review-checklist/SKILL.md)
