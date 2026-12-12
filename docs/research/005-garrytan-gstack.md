# 005 · garrytan/gstack — 区分只报问题、修复和提交

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/garrytan/gstack) · [★ 143,681](https://github.com/garrytan/gstack/stargazers) · 2026-12-12

同一句“帮我测一下”，可能只要求复现，也可能包含修复。gstack 把这种权限差异体现在不同入口，适合对照本地发布审查。

## 纵向拆解

1. **选测试目标**。`qa-only` 可面向浏览器、API、CLI 和后台任务。先查当前会话的测试计划，读取项目状态时核对分支，避免把其他分支的结果套过来。
2. **控制改动范围**。`qa-only` 输出问题报告，`qa` 允许修复缺陷。两者在技能描述中相互指引。
3. **进入交付**。另一个入口 `gstack-ship` 涵盖同步基线、测试、审查差异、更新版本与变更日志、推送和创建 PR。这套流程涉及远端写入。

### 两次变化

- [2026-11-30](https://github.com/garrytan/gstack/commit/e0b6ca7b403d182634e00bb3d52ced828a3c61d5) QA 两个入口增加极端数据下的组件测试。
- [2026-12-12](https://github.com/garrytan/gstack/commit/91d52eb8a3be0c50c823f5b360239e6911cbfe06) 调整测试计划选择逻辑，让计划与当前分支匹配。

增加测试强度和确认测试对象是两件事。即使测试设计充分，分支不匹配仍会使报告失去依据。

## 横向对照

- **与本仓库**　本地也要求核对版本与环境，并把审查结论和发布授权分开。gstack 还提供了具体执行交付的命令。参见[本地依据](../../skills/manual/review/agent-release-gate/SKILL.md)。
- **与 [006 addyosmani/agent-skills](006-addyosmani-agent-skills.md)**　同样涉及发布，Addy 的命令止于决策和回滚计划。复用提示词之前要先核对这个终点。

## 可以验证的改进

在发布审查样例中放入两份同名测试报告，只有旧分支通过。预期输出应点出对象错配、列出尚缺验证，并保持远端不变。

## 一手资料

[项目说明 · c3657a5c](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/README.md) · [只报告](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/qa-only/SKILL.md) · [允许修复](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/qa/SKILL.md) · [提交 PR](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/ship/SKILL.md)
