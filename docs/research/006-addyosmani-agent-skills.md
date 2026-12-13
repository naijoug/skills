# 006 · addyosmani/agent-skills — 汇总上线判断和回滚方案

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/addyosmani/agent-skills) · [★ 124,265](https://github.com/addyosmani/agent-skills/stargazers) · 2026-12-12

Addy Osmani 按定义、计划、构建、验证、审查和发布组织工程技能。它把“能不能上线”拆成多个有独立依据的判断。

[按项目查文档和源码](sources.html#6) · [固定版本目录](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) · [跨产品设计参考](design.md)

## 纵向拆解

1. **拆任务**。`planning-and-task-breakdown` 将需求拆为可独立验证的步骤，并明确每步的验收条件。用户可单独安装相关技能。
2. **做评审**。Claude Code 的 `/ship` 由用户触发，组织代码审查、安全审计和测试工程三个角色分别评估。缺少并行能力时，说明允许依次运行。
3. **做决定**。主会话合并重复发现，补看可访问性、基础设施和文档，输出 GO 或 NO-GO，区分阻塞、建议和接受的风险。给出 GO 前需要回滚计划。

### 两次变化

- [2026-04-19](https://github.com/addyosmani/agent-skills/commit/9b1393ac4c9c6de4edad95bf6289e70e5c53f70e) 将发布命令重构为并行收集多个角色的判断。
- [2026-10-19](https://github.com/addyosmani/agent-skills/commit/0929438df717e836b5f1933fc8364011d52e4a25) 把生命周期命令调整为只由用户主动调用。

复杂评审可以放在命令内部，用户仍能掌握启动时机。技能可按上下文选用，整组命令则可以采用更严格的触发条件。

## 一份上线判断如何形成

[上手文档](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/getting-started.md)介绍使用路径，[团队采纳指南](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/adoption-guide.md)说明如何引入现有流程，[技能结构](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md)解释命令、角色与参考资料如何协作。范围跨需求定义、规划、实现、验证、审查与上线，团队可以从单一检查点开始。

### 技术架构与状态

1. **显式命令做分工**　[发布命令](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/ship.md)把同一组改动交给三种角色。代码审查覆盖正确性等维度，安全审计给出风险，测试工程关注漏测路径。宿主不能并行时按说明依次收集。项目或用户自定义同名角色可能改变评审内容。
2. **主会话作决策**　合并相同发现后，高危安全项进入阻塞列表。无障碍、部署配置、迁移、监控和文档还需补查。[上线技能](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/shipping-and-launch/SKILL.md)提供发布前后的工作要求。只看三份角色报告会遗漏主会话负责的部分。
3. **维护者验证路由**　[分层评估](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/README.md)先检查文件和引用，再用[评估程序](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/scripts/run-evals.js#L349)检查正例排名和负例冲突，按需运行真实行为评估。词频排名是描述可区分性的近似值，无法保证模型按同样顺序选用。
4. **外部资料复用**　可选的[引文缓存](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SDD-CACHE.md)在[请求前钩子](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/sdd-cache-pre.sh#L87)中用源站校验信息复查，只有收到 304 才复用，其他情况放行重新读取。缓存还需保留当时的问题，避免把旧摘要套给另一个问题。

**可借鉴的交互**　决策页按“阻塞、建议、接受风险、回滚”分栏，每项标出来源和对应版本。用三份均无问题的评审报告、缺失的迁移回退方案做反例，产品应要求补齐回滚条件和步骤，不能凭三票通过直接上线。

## 横向对照

- **与本仓库**　本地同样区分审查与实际发布，强调版本证据和现有授权。Addy 给出了更细的意见合并和回滚输出结构。参见[本地依据](../../skills/manual/review/agent-release-gate/SKILL.md)。
- **与 [005 garrytan/gstack](005-garrytan-gstack.md)**　gstack 的交付命令会推进到 PR。这里的产物是一份可供执行者判断的决策记录。

## 可以验证的改进

在本地发布评审里用一份测试全绿、回滚方式未知的样例，检查报告是否明确指出缺失信息及其影响，同时避免将技术结论写成已获发布许可。

## 一手资料

[项目说明 · 57d90c8b](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md) · [任务拆解](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/planning-and-task-breakdown/SKILL.md) · [Claude Code 发布命令](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/ship.md)
