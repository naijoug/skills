# 001 · mattpocock/skills — 按任务阶段选技能

[返回排名](README.md) · 个人技能库 · [GitHub](https://github.com/mattpocock/skills) · [★ 345,222](https://github.com/mattpocock/skills/stargazers) · 2026-12-12

如果已有 20 个技能，用户还得记住 20 个名字吗？Matt Pocock 用一个可提问的入口，把工程技能和个人效率工具串在一起。

## 纵向拆解

1. **选入口**。用户主动调用 `ask-matt` 描述处境。路由说明要求先读目标技能正文，再判断它能做什么、哪些步骤可跳过。
2. **分支处理**。在仓库里用 `grill-with-docs` 澄清术语并记录架构决策。需要验证交互时可先交接去做原型。跨会话任务可以生成规格、拆工单并标出阻塞关系，单次能完成的任务直接进入实现。
3. **交付**。`implement` 结合测试驱动开发与代码审查。用户可选自动更新的插件或可自行修改的副本，项目提醒同一宿主双装会重复出现技能。

### 两次变化

- [2026-10-06](https://github.com/mattpocock/skills/commit/954ee7fd7f1911b79bfa82589b4d35ab6c4b13b8) 要求在给出路由建议前先查阅目标技能正文。
- [2026-12-10](https://github.com/mattpocock/skills/commit/e8b5b03b815e17fd51f0f57119fecc01928f5c22) 修订导航说明，将汇入主流程的入口从两条更正为三条。

这说明导航本身也需要随包内容维护。技能名和一句摘要不足以判断一个步骤是否可以省略。

## 横向对照

- **与本仓库**　双方都把用户意图作为选择依据。本地 `ng-plan-create` 已经能区分新建与审查计划，但跨技能的分叉主要散在各包说明里。参见[本地依据](../../skills/manual/plan/create/SKILL.md)。
- **与 [002 obra/superpowers](002-obra-superpowers.md)**　两者都能从想法走到评审。Matt 根据任务条件推荐分支，Superpowers 更强调代理在阶段切换时主动接续。

## 可以验证的改进

在文档里试写三条问法，分别对应新建计划、审查现有计划、交接未完任务。让读者只看导航选入口，记录误选次数，尤其检查“审查计划”是否被理解成重写。

## 一手资料

[项目说明 · 26fa27ad](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/README.md) · [ask-matt 的流程分支](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/ask-matt/SKILL.md)
