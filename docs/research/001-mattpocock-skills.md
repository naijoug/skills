# 001 · mattpocock/skills — 按任务阶段选技能

[返回排名](README.md) · 个人技能库 · [GitHub](https://github.com/mattpocock/skills) · [★ 345,222](https://github.com/mattpocock/skills/stargazers) · 2026-12-12

用户需要记住每个技能的名字吗？Matt Pocock 用一个可提问的入口，把工程技能和个人效率工具串在一起。

[按项目查文档和源码](sources.html#1) · [固定版本目录](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da) · [跨产品设计参考](design.md)

## 纵向拆解

1. **选入口**。用户主动调用 `ask-matt` 描述处境。路由说明要求先读目标技能正文，再判断它能做什么、哪些步骤可跳过。
2. **分支处理**。在仓库里用 `grill-with-docs` 澄清术语并记录架构决策。需要验证交互时可先交接去做原型。跨会话任务可以生成规格、拆工单并标出阻塞关系，单次能完成的任务直接进入实现。
3. **交付**。`implement` 结合测试驱动开发与代码审查。用户可选自动更新的插件或可自行修改的副本，项目提醒同一宿主双装会重复出现技能。

### 两次变化

- [2026-10-06](https://github.com/mattpocock/skills/commit/954ee7fd7f1911b79bfa82589b4d35ab6c4b13b8) 要求在给出路由建议前先查阅目标技能正文。
- [2026-12-10](https://github.com/mattpocock/skills/commit/e8b5b03b815e17fd51f0f57119fecc01928f5c22) 修订导航说明，将汇入主流程的入口从两条更正为三条。

这说明导航本身也需要随包内容维护。技能名和一句摘要不足以判断一个步骤是否可以省略。

## 从需求到可并行的工单

[工程使用指南](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/engineering)和[个人效率指南](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/productivity)面向两种场景。前者把需求变成工程产物，后者处理提问、教学、文字改写和会话交接。只有需要在多个任务间选择时才值得多走一次导航。

| 用户手上有什么 | 推荐入口与可见结果 | 何时换路 |
| --- | --- | --- |
| 外部报来的问题 | `triage` 整理成可执行事项。顽固故障走 `diagnosing-bugs`，先得到可反复触发失败的命令 | 已由 `to-tickets` 拆好的事项跳过分诊 |
| 范围还说不清的大项目 | `wayfinder` 将未知项分成待决策工单，逐项收敛。范围清楚后用 `to-spec` 汇成规格 | 小需求直接澄清，避免为一次改动建整套工单 |
| 已有规格和依赖关系 | [整批执行指南](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/engineering/implement-spec.md)解释集成分支与并发条件 | 一张工单或不能并行时走 `implement`，交接时保留上下文指针 |

### 技术架构与状态

1. **分发和调用**　[插件清单](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/.claude-plugin/plugin.json)显式列出工程与效率包。仓库还有实验中的目录，遍历文件得到的集合更大。[路由正文](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/ask-matt/SKILL.md)关闭模型自行调用，依靠用户先点名，再由代理读候选正文。
2. **项目配置**　[设计决策](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md)区分必填配置与可选背景。缺术语表仍可写测试。缺跟踪器和标签定义时，拆票入口先提示配置。[工单格式](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/to-tickets/SKILL.md#L62)把同一依赖在本地写成编号文件和阻塞列表，在支持的远端系统写成原生关系。
3. **执行和收尾**　[执行指令](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/implement-spec/SKILL.md)要求每张就绪工单在单独工作树开发，合入集成分支后重新计算可启动集合，最后做整体验证。是否创建草稿 PR 取决于跟踪器和用户要求。调度由宿主代理按说明完成，插件清单只决定装入哪些包。

**可借鉴的交互**　例如“给搜索加导出”，A 定义导出格式，B 添加下载按钮，C 添加命令行入口。预览应显示 A 阻塞 B、C。验收时让 A 只完成本地提交，B、C 仍等待，A 合入后两者同时可做。这样能验证产品记录的是依赖满足条件，还是简单的任务排序。

## 横向对照

- **与本仓库**　双方都把用户意图作为选择依据。本地 `ng-plan-create` 已经能区分新建与审查计划，但[当前任务导航](../../README.md#choose-a-skill-by-outcome)也已覆盖多个入口，还可以补充可跳过步骤的条件。参见[本地依据](../../skills/manual/plan/create/SKILL.md)。
- **与 [002 obra/superpowers](002-obra-superpowers.md)**　两者都能从想法走到评审。Matt 根据任务条件推荐分支，Superpowers 更强调代理在阶段切换时主动接续。

## 可以验证的改进

在文档里试写三条问法，分别对应新建计划、审查现有计划、交接未完任务。让读者只看导航选入口，记录误选次数，尤其检查“审查计划”是否被理解成重写。

## 一手资料

[项目说明 · 26fa27ad](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/README.md) · [ask-matt 的流程分支](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/ask-matt/SKILL.md)
