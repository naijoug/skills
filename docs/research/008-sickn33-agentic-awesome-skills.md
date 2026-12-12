# 008 · sickn33/agentic-awesome-skills — 记录为何选择这一组技能

[返回排名](README.md) · 综合技能库 · [GitHub](https://github.com/sickn33/agentic-awesome-skills) · [★ 51,372](https://github.com/sickn33/agentic-awesome-skills/stargazers) · 2026-12-12

Agentic Awesome Skills 将技能库和 AAS Core 放在一起。面对大量重名或相似的审查技能，它让选用理由也成为可回看的材料。

## 纵向拆解

1. **搜索候选**。代理检索本地目录、读取候选内容。例如通用审查清单涵盖功能、性能和可维护性，未必适合替代具体的组件测试。
2. **选定组合**。Workbench 导入功能的 QA 案例记录了七个技能的分工、比较过的备选项以及未选原因。类型检查与运行时数据验证被分别处理。
3. **回查结果**。案例保存选择证据、组合文件、计划和实际检查的范围。项目将预览与执行分开，README 仍把应用和恢复标为实验功能。

### 两次变化

- [2026-09-05](https://github.com/sickn33/agentic-awesome-skills/commit/bc8bfa173c998672b7f311bedba334d79ae20b47) 发布可复查的评审工作流示例。
- [2026-12-10](https://github.com/sickn33/agentic-awesome-skills/commit/34277ac3932b0fde4b206c1de1e2e6fa8adbc23b) 撤下 AAS Core 的 npm 分发方式，保留本地配置路径。

保存选择依据有利于下次复查。分发方式也会变，复现旧流程时应一并记录目录版本与获取途径。

## 横向对照

- **与本仓库**　本地路由例子标明某个请求该选哪个包、该排除哪个包。AAS 案例还解释一次真实任务中多个候选如何取舍。参见[本地依据](../skill-authoring.md)。
- **与 [009 wshobson/agents](009-wshobson-agents.md)**　AAS 在任务发生时组合技能，wshobson 预先把角色、技能与命令编入主题插件。前者更灵活，后者便于团队复用相同组合。

## 可以验证的改进

在“审查计划”和“评估发布”容易混淆的样例旁加一条排除理由。换一位读者复选，检查对方能否说出为什么没有调用另一技能。

## 一手资料

[项目说明 · 71a8c1cc](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/README.md) · [Workbench 案例](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/examples/workflows/workbench-qa/README.md) · [审查清单](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/skills/code-review-checklist/SKILL.md)
