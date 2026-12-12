# 006 · addyosmani/agent-skills — 汇总上线判断和回滚方案

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/addyosmani/agent-skills) · [★ 124,265](https://github.com/addyosmani/agent-skills/stargazers) · 2026-12-12

Addy Osmani 按定义、计划、构建、验证、审查和发布组织工程技能。它把“能不能上线”拆成多个有独立依据的判断。

## 纵向拆解

1. **拆任务**。`planning-and-task-breakdown` 将需求拆为可独立验证的步骤，并明确每步的验收条件。用户可单独安装相关技能。
2. **做评审**。Claude Code 的 `/ship` 由用户触发，组织代码审查、安全审计和测试工程三个角色分别评估。缺少并行能力时，说明允许依次运行。
3. **做决定**。主会话合并重复发现，补看可访问性、基础设施和文档，输出 GO 或 NO-GO，区分阻塞、建议和接受的风险。给出 GO 前需要回滚计划。

### 两次变化

- [2026-04-19](https://github.com/addyosmani/agent-skills/commit/9b1393ac4c9c6de4edad95bf6289e70e5c53f70e) 将发布命令重构为并行收集多个角色的判断。
- [2026-10-19](https://github.com/addyosmani/agent-skills/commit/0929438df717e836b5f1933fc8364011d52e4a25) 把生命周期命令调整为只由用户主动调用。

复杂评审可以放在命令内部，用户仍能掌握启动时机。技能可按上下文选用，整组命令则可以采用更严格的触发条件。

## 横向对照

- **与本仓库**　本地同样区分审查与实际发布，强调版本证据和现有授权。Addy 给出了更细的意见合并和回滚输出结构。参见[本地依据](../../skills/manual/review/agent-release-gate/SKILL.md)。
- **与 [005 garrytan/gstack](005-garrytan-gstack.md)**　gstack 的交付命令会推进到 PR。这里的产物是一份可供执行者判断的决策记录。

## 可以验证的改进

在本地发布评审里用一份测试全绿、回滚方式未知的样例，检查报告是否明确指出缺失信息及其影响，同时避免将技术结论写成已获发布许可。

## 一手资料

[项目说明 · 57d90c8b](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md) · [任务拆解](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/planning-and-task-breakdown/SKILL.md) · [Claude Code 发布命令](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/ship.md)
