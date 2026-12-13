# GitHub 同类技能库调研

2026-12-12 · 14 个公开项目 · 排名基线 `14acf7d` · 本地复核 `f72f5fd`

**与本仓库最接近的是 [001 mattpocock/skills](001-mattpocock-skills.md)。** 两边都把个人工程习惯做成可组合的技能，也都区分用户主动调用与其他触发方式。Matt 用任务导航解决“接下来用什么”，本仓库更细致地处理“这一步由谁接手、哪些结论需要重新验证”。如果只读三篇，再看 [006 addyosmani/agent-skills](006-addyosmani-agent-skills.md) 的上线判断和 [004 anthropics/skills](004-anthropics-skills.md) 的新旧版本对照评估。

## 怎么用这份调研

- **准备做功能**　从[产品设计参考](design.md)按需求找入口，查看用户路径、组件分工、需要保存的数据和失败用例。
- **深入一个产品**　点下表项目名。每篇先讲使用流程，再对照官方文档与实现，最后给出可验证的设计建议。
- **查原始材料**　用[文档与源码索引](sources.html)按项目、资料类型和关键词检索。请在浏览器中打开本地 HTML，GitHub 文件预览不执行检索。也可直接用下方[上游资料导航](#上游资料导航)查原文。

## 按 GitHub Stars 排名

点击项目名可查看代表性工作流、两次历史变化、同类差异和改进建议。排名仅反映入选样本在采集时的仓库总 Stars。每行列出一条有代表性的工作流，未列出的能力不据此判定为缺失。

| 排名与项目 | Stars ↓ | 类型 | 怎么启动 | 代表性产物 | 值得比较的功能 |
| --- | ---: | --- | --- | --- | --- |
| [001 mattpocock/skills](001-mattpocock-skills.md) | 345,222 | 个人技能库 | 用户点名或模型选用 | 术语表、规格、工单和评审 | 按任务阶段选技能 |
| [002 obra/superpowers](002-obra-superpowers.md) | 336,577 | 工程流程 | 阶段自动触发 | 设计文档、任务计划和分支处置 | 把设计、执行和验证串起来 |
| [003 affaan-m/ECC](003-affaan-m-ecc.md) | 321,490 | 工程流程 | 会话钩子和显式命令 | 分项目的经验及规则候选 | 把重复经验转成可复用规则 |
| [004 anthropics/skills](004-anthropics-skills.md) | 207,200 | 官方示例 | 按描述发现或主动调用 | 样例输出、评分和反馈 | 对照评估技能修改 |
| [005 garrytan/gstack](005-garrytan-gstack.md) | 143,681 | 工程流程 | 显式选择 QA 或交付命令 | 缺陷报告、修复或 PR | 区分只报问题、修复和提交 |
| [006 addyosmani/agent-skills](006-addyosmani-agent-skills.md) | 124,265 | 工程流程 | 显式命令与按需技能 | 验收条件、阻塞项和回滚方案 | 汇总上线判断和回滚方案 |
| [007 ComposioHQ/awesome-claude-skills](007-composiohq-awesome-claude-skills.md) | 81,493 | 综合技能库 | 选独立技能或连接插件 | 更新说明或外部应用动作 | 从本地内容延伸到外部应用 |
| [008 sickn33/agentic-awesome-skills](008-sickn33-agentic-awesome-skills.md) | 51,372 | 综合技能库 | 本地检索、代理选包和预览 | 技能清单、选择依据和计划 | 记录为何选择这一组技能 |
| [009 wshobson/agents](009-wshobson-agents.md) | 43,478 | 插件集合 | 按主题装插件或单装技能 | 按问题去重的评审报告 | 跨宿主复用同一套审查方法 |
| [010 github/awesome-copilot](010-github-awesome-copilot.md) | 42,056 | 插件集合 | 文件规则、技能或插件 | 只读差异视图或代码改动 | 分开只读审查与代码重构 |
| [011 vercel-labs/agent-skills](011-vercel-labs-agent-skills.md) | 35,828 | 官方示例 | 按技术场景加载规则 | 性能问题、改法和依据 | 用正反代码说明一条规则 |
| [012 alirezarezvani/claude-skills](012-alirezarezvani-claude-skills.md) | 31,185 | 综合技能库 | 按岗位、任务和语言选用 | 风险、质量指标与合并意见 | 配对输入样例与预期结果 |
| [013 KKKKhazix/khazix-skills](013-kkkkhazix-khazix-skills.md) | 23,584 | 个人技能库 | 按中文意图选择独立包 | 即时资讯、专题报告或协作产物 | 将中文资讯查询与深度分析分开 |
| [014 openai/plugins](014-openai-plugins.md) | 8,640 | 官方示例 | Codex 插件与应用内技能 | 有来源的研究页面与验收案例 | 把连接、任务和验收放在一起 |

## 本地基线和后续变化

以下数量沿用原调研时的 `14acf7d`。[仓库说明](../../README.md)把内容维护与安装管理分开，管理入口在 [Loom](../skills-manager-migration.md)。以 Git 跟踪的 `skills/**/SKILL.md` 为准，20 个包均有 `skill.yaml` 和 `references/trigger-examples.md`。当时工作区另有未跟踪的 `skills/manual/tool/workspace-artifacts/`，未计入本次基线，也未将 `.agents/` 下的安装副本计为自有技能。

| 目录 | 数量 | 已核实的机制 | 代表任务 |
| --- | ---: | --- | --- |
| [auto](../../skills/auto/) | 2 | 两包都有 `inject.md`，由 Loom CLI 处理注入 | [英语辅导](../../skills/auto/in-english/inject.md)、[修正既有技能](../../skills/auto/skill-smith/inject.md) |
| [cron](../../skills/cron/) | 4 | 外部调度，三个包另有手动模式 | 每日知识、趋势日报、[小时推进](../../skills/cron/hourly-progress/SKILL.md)、周复盘 |
| [manual](../../skills/manual/) | 14 | 14 份 Codex 策略均关闭隐式调用 | 设计 2、成长 3、计划 1、评审 5、工具 3 |

**复核到 `f72f5fd`**　[工作区产物管理](../../skills/manual/tool/workspace-artifacts/SKILL.md)已纳入 Git，当前是 2 个 auto、4 个 cron、15 个 manual，共 21 个包，均有元数据和触发样例。15 个手动包的 Codex 策略均关闭隐式调用。[按结果选择入口](../../README.md#choose-a-skill-by-outcome)也已写入仓库文档。可以直接用这份导航做下文的误选测试。

### 本地演进与取舍

- **2026-10-25，`9167bb6`**　管理功能迁到 Loom。对比市场型仓库时，值得借鉴的是如何说明包的用途和依赖，安装器仍由 Loom 负责。
- **2026-10-28，`1d23902`、`fcc0cfc`**　[合并重叠工作流](../skills-consolidation-2026-10-28.md)，将部分通用说明保留在文档中。[计划入口](../../skills/manual/plan/create/SKILL.md) 能根据请求选择创建或审查。
- **2026-10-30 至 11-04，`976252f`、`d00280e`**　新增[中断任务收尾](../../skills/manual/review/interrupted-run-closeout/SKILL.md)，随后加入仍有活跃执行者的检查。新文件、未提交、缺少日志这些迹象也可能来自正在工作的会话。

**本仓库擅长跨会话交接，最值得改进的是技能选择与效果验证。** [小时推进](../../skills/cron/hourly-progress/SKILL.md)要求完成可核验的一小步，[交接](../../skills/manual/review/handoff-receipt/SKILL.md)保留改动归属和证据边界，中断收尾再核实遗留结论。三个入口可以配合使用，目录分类本身却无法告诉新用户何时该换入口。现有[编写指南](../skill-authoring.md)已规定如何做路由和版本对照，原基线的 20 个包均有样例，当前 21 个包也都已覆盖，仍需用实际任务结果判断效果。

## 横向比较

| 同一类需求 | 方案之间的差异 | 本仓库可以怎样用 |
| --- | --- | --- |
| 有一个想法，下一步做什么 | [001](001-mattpocock-skills.md) 先选路径，[002](002-obra-superpowers.md) 依设计、计划和验证阶段接续，[008](008-sickn33-agentic-awesome-skills.md) 记录为何选中某组技能 | 保留手动调用，给新建计划、审查计划、接手遗留工作各写一条入口提示 |
| 能否上线，谁来动手 | [005](005-garrytan-gstack.md) 区分报告、修复和发 PR，[006](006-addyosmani-agent-skills.md) 给出上线结论，[010](010-github-awesome-copilot.md) 区分只读视图与重构 | 在示例中写清最后一步，分别验收“给意见”和“执行变更” |
| 多种评审意见如何处理 | [009](009-wshobson-agents.md) 归并相同问题，[011](011-vercel-labs-agent-skills.md) 用正反代码解释影响，[012](012-alirezarezvani-claude-skills.md) 配套输入与预期结果 | 去重后回到证据。按[本地交叉审查约定](../../skills/manual/plan/create/references/cross-review.md)判断分歧，避免机械采纳最高严重级别 |
| 什么时候值得改技能 | [003](003-affaan-m-ecc.md) 从重复事件发现候选经验，[004](004-anthropics-skills.md) 用对照任务验证改动 | 周复盘先记录反例和适用项目，再交给 `skill-smith` 做针对性改进 |
| 研究或写作需要什么依赖 | [007](007-composiohq-awesome-claude-skills.md) 区分草稿与外部动作，[013](013-kkkkhazix-khazix-skills.md) 区分快讯与历史研究，[014](014-openai-plugins.md) 绑定服务连接与交付样例 | 分别说明来源、时间范围、本地文件和外部发布状态，尤其记录不可访问的来源 |

### 用同一项任务检查差异

假设用户说“看一下这个分支能否发布，先不要改代码”。下表根据各包说明推演，未实际执行。

| 入口 | 能回答的问题 | 交付边界 |
| --- | --- | --- |
| [本地发布审查](../../skills/manual/review/agent-release-gate/SKILL.md) | 目标版本、环境与受众的证据是否充足 | 给出判断及未验证项，发布授权单列 |
| [005 gstack](005-garrytan-gstack.md) 的 `qa-only` | 目标版本上能复现哪些问题 | 交付测试报告。若需要综合上线结论，还需结合其他证据 |
| [006 Addy](006-addyosmani-agent-skills.md) 的 `/ship` | 多个评审维度是否有阻塞项 | 给出 GO 或 NO-GO 和回滚方案 |
| [010 Copilot](010-github-awesome-copilot.md) 的 `pr-review` | 某组文件或某段差异改变了什么 | 支持只读追问。只看差异无法证明目标环境运行正常 |

这里最容易误选的是 gstack 的 `gstack-ship`。名称与 Addy 的命令接近，动作却延伸到推送和创建 PR。对这个请求，先明确用户允许的操作范围，比搜索命令名称更可靠。

## 建议优先验证的三件事

| 顺序 | 小范围试验 | 怎么判断有用 |
| --- | --- | --- |
| 1 | 用现有任务导航测试计划、评审、交接和中断收尾的分叉 | 用相同问法比较有无导航时的首次选对数、误选数和额外追问次数 |
| 2 | 为发布审查准备旧分支测试通过、仅可读、未获发布授权三个反例 | 各自指出证据缺口，不能把别的版本的通过记录用作上线依据，也不触发写操作 |
| 3 | 对一次实际技能修订比较未加载、原版和新版的输出 | 固定模型、输入和工具，同时记录选择正确性、任务完成、越界动作和耗时，保留失败例 |

以上为后续试验建议。本轮只增加调研文档，未运行这些试验。

## 样本和复核口径

- **发现候选**。通过 GitHub 搜索 `topic:agent-skills stars:>5000`、`skills in:name stars:>15000`、`"skills" "Claude Code" in:description stars:>20000` 和 `"skills" "codex" in:description stars:>10000`，再补充网页检索、[既有调研](../ref.md)及上游迁移指向。检索阈值用来发现候选，不作为统一入榜门槛。
- **筛选**。选取包含多个实际技能包，且与个人工作流、工程计划与评审、资料整理或技能编写直接相关的公开仓库。兼顾个人、团队及官方范例。剔除纯链接索引、单一技能、纯安装工具和已声明弃用的旧库。例如 [OpenAI 旧目录的迁移说明](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md) 指向现收录的 OpenAI Plugins。这是目的性抽样，不能据此推断 GitHub 全站前 14 名。
- **排名**。2026-12-12 00:26 PST（08:26 UTC）通过同一次 GitHub GraphQL 请求取得各仓库的 `stargazerCount`、`isArchived` 和 `defaultBranchRef.target.oid`。按精确的 Star 数降序排列，从 001 连续编号。本次无并列。仓库的 Star 总数会变化，也包含插件、工具等配套内容的关注度。
- **证据**。各篇固定链接到采集时的默认分支提交，抽读 README、代表性技能、配置或样例。历史节点按 UTC 提交日期和提交记录摘要整理，属于选例。复核时可从项目页打开 GitHub 和 Stars 链接，再查末尾的固定版本。未安装或运行上游项目，未测性能、触发成功率或跨宿主兼容性。

## 上游资料导航

项目资料按各自固定提交采集。Markdown 类计入 `.md`、`.mdc` 等文档路径，包含翻译、镜像、示例、测试夹具和历史材料。去重列按项目内文件内容的 SHA-256 统计，相同字节只计一次。全库 69,039 个路径中有 41,422 个 Markdown 类文件，跨项目去重后为 22,472 份。文件数量不代表可安装的技能数量，也不代表可用性。

| 项目与检索入口 | 上游指南 | 关键实现 | Markdown 类路径 | 项目内去重 |
| --- | --- | --- | ---: | ---: |
| [001 mattpocock/skills](sources.html#1) | [使用与依赖](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/engineering/implement-spec.md) | [任务图](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/implement-spec/SKILL.md) | 166 | 166 |
| [002 obra/superpowers](sources.html#2) | [接入宿主](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/porting-to-a-new-harness.md) | [进度隔离](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace) | 114 | 114 |
| [003 affaan-m/ECC](sources.html#3) | [持续学习](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md) | [规则演化](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/scripts/instinct-cli.py) | 2,929 | 2,674 |
| [004 anthropics/skills](sources.html#4) | [创作流程](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) | [分组评估](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/run_loop.py) | 158 | 158 |
| [005 garrytan/gstack](sources.html#5) | [文档总目](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/docs/README.md) | [浏览器客户端](https://github.com/garrytan/gstack/blob/c3657a5c5fa139b025b252c6fbfb20703e251175/browse/src/cli.ts) | 705 | 652 |
| [006 addyosmani/agent-skills](sources.html#6) | [团队使用](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/adoption-guide.md) | [评估程序](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/scripts/run-evals.js) | 167 | 144 |
| [007 ComposioHQ/awesome-claude-skills](sources.html#7) | [项目目录](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/README.md) | [连接流程](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/connect-apps-plugin/commands/setup.md) | 892 | 892 |
| [008 sickn33/agentic-awesome-skills](sources.html#8) | [文档总目](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/docs/README.md) | [组合计划](https://github.com/sickn33/agentic-awesome-skills/blob/71a8c1ccd35076e8d63d72d3a2f87305d4d69517/tools/lib/aas-v1/stack/plan.js) | 26,889 | 8,957 |
| [009 wshobson/agents](sources.html#9) | [架构](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/docs/architecture.md) | [宿主能力](https://github.com/wshobson/agents/blob/5f9deaac0f4162d47171d2ba67981ef7ddac9252/tools/adapters/capabilities.py) | 804 | 791 |
| [010 github/awesome-copilot](sources.html#10) | [插件目录](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/docs/README.plugins.md) | [审查快照](https://github.com/github/awesome-copilot/blob/661f6a79af554bc8dde726805b757a35b3a6224a/extensions/pr-review/review.mjs) | 2,431 | 2,414 |
| [011 vercel-labs/agent-skills](sources.html#11) | [优化指南](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/vercel-optimize/README.md) | [发现索引](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/scripts/build-discovery-index.mjs) | 211 | 209 |
| [012 alirezarezvani/claude-skills](sources.html#12) | [协作指南](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/docs/orchestration.md) | [审查报告](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/code-reviewer/scripts/review_report_generator.py) | 2,423 | 2,209 |
| [013 KKKKhazix/khazix-skills](sources.html#13) | [中文目录](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/README.md) | [多模型调度](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/agent-cast/cast.py) | 83 | 79 |
| [014 openai/plugins](sources.html#14) | [插件总览](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/README.md) | [应用与技能装配](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/.codex-plugin/plugin.json) | 3,450 | 3,284 |

**复核范围**　逐个比对原调研提交与 Git 目录，读取源码包并补齐导出遗漏的文档，批量扫描路径、一级标题和内容摘要。索引还保留其他格式的路径，选择“全部路径”可查脚本、清单、样例及图片。正文重点核读每项产品的使用说明、核心流程和对应实现。只提供指令的包按宿主应执行的流程解读，有脚本的包另查状态变化和失败分支。未逐字评审全部文件，未穷尽仓库外的动态站点、第三方服务文档或私有实现。外部文档站会更新，复查版本行为优先使用固定链接。

**通用机制**　[Agent Skills 规范](https://agentskills.io/specification)描述文件结构。具体触发方式和插件装配另看 [Claude Code](https://code.claude.com/docs/en/skills)、[Codex 技能](https://learn.chatgpt.com/docs/build-skills)、[Codex 插件](https://learn.chatgpt.com/docs/plugins)和 [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) 的宿主说明。项目 README、技能正文和脚本的证据强度不同，跨宿主行为仍需实测。

## 上游文档与实现的差异

| 项目 | 说明或配套文件 | 实现依据 | 观察与处理 |
| --- | --- | --- | --- |
| [002](002-obra-superpowers.md) | [测试说明](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/testing.md#L27) | [根目录](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | 文档提及本地 `evals/`，固定目录未包含该路径。只把 `tests/` 算入随包测试，外部评估另列。 |
| [007](007-composiohq-awesome-claude-skills.md) | [连接指南](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/connect-apps/SKILL.md#L15) | [插件清单](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/connect-apps-plugin/.claude-plugin/plugin.json#L2) | 指南使用 `composio-toolrouter`，随库清单声明 `connect-apps`。按清单定位，不假定等价。 |
| [011](011-vercel-labs-agent-skills.md) | [规则 README](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/README.md#L11) | [构建配置](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/packages/react-best-practices-build/src/config.ts#L34) | 文档列出 `src/`，实际位于 `packages/react-best-practices-build/src/`。链接到实际构建包。 |
| [014](014-openai-plugins.md) | [案例说明](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/README.md#L19) | [案例输入](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/basic-research.json#L4) | 说明写季度路线图，JSON 要研究 API 认证。按 JSON 分析。 |
| [014](014-openai-plugins.md) | [案例标识](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/evaluations/basic-research.json#L3) | [技能定义](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/skills/notion-research-documentation/SKILL.md#L2) | 样例用 `research-documentation`，入口名多了 `notion-` 前缀。按正文定位，不推断别名有效。 |
| [014](014-openai-plugins.md) | [打包锁文件](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/plugin.lock.json#L4) | [插件清单](https://github.com/openai/plugins/blob/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96/plugins/notion/.codex-plugin/plugin.json#L52) | 打包记录为 `0.1.0`，清单为 `0.1.7`。以 Git 提交固定调研对象，插件版本按清单读取。 |

## 原基线的文档差异

下表链接固定在 `14acf7d`。当前[迁移说明](../skills-manager-migration.md)已改为链接活动清单，[分类说明](../../README.md#skill-categories)也已注明部分定时技能支持按需运行。

| 文档 | 实际依据 | 本文处理 |
| --- | --- | --- |
| [迁移说明第 3 行](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/docs/skills-manager-migration.md#L3) 记载 19 个活动技能 | [中断收尾](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/skills/manual/review/interrupted-run-closeout/SKILL.md) 于 10 月 30 日加入，Git 跟踪的包共 20 个 | 以 20 个为基线 |
| [README 第 44 行](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/README.md#L44) 排除 cron 手动调用 | [daily-til](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/skills/cron/daily-til/SKILL.md#L13) 支持主动记录、回顾、检索 | 计入定时与按需两种模式 |
| [README 第 44 行](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/README.md#L44) 同一分类描述 | [daily-trending](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/skills/cron/daily-trending/SKILL.md#L28) 明列手动生成摘要 | 计入定时与按需两种模式 |
| [README 第 44 行](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/README.md#L44) 同一分类描述 | [weekly-retro](https://github.com/naijoug/skills/blob/14acf7d71894bda5b2723f0a14c46204674581ff/skills/cron/weekly-retro/SKILL.md#L37) 明列手动复盘 | 计入定时与按需两种模式 |
