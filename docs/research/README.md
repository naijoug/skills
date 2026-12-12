# GitHub 同类技能库调研

2026-12-12 · 14 个公开项目 · 本地基线 `14acf7d`

**与本仓库最接近的是 [001 mattpocock/skills](001-mattpocock-skills.md)。** 两边都把个人工程习惯做成可组合的技能，也都区分用户主动调用与其他触发方式。Matt 用任务导航解决“接下来用什么”，本仓库更细致地处理“这一步由谁接手、哪些结论需要重新验证”。如果只读三篇，再看 [006 addyosmani/agent-skills](006-addyosmani-agent-skills.md) 的上线判断和 [004 anthropics/skills](004-anthropics-skills.md) 的新旧版本对照评估。

## 按 GitHub Stars 排名

点击项目名可查看完整工作流、两次历史变化、同类差异和改进建议。排名仅反映入选样本在采集时的仓库总 Stars。每行列出一条有代表性的工作流，未列出的能力不据此判定为缺失。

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

## 当前项目评审

[仓库说明](../../README.md)把内容维护与安装管理分开，管理入口在 [Loom](../skills-manager-migration.md)。以 Git 跟踪的 `skills/**/SKILL.md` 为准，20 个包均有 `skill.yaml` 和 `references/trigger-examples.md`。工作区另有未跟踪的 `skills/manual/tool/workspace-artifacts/`，未计入本次基线，也未将 `.agents/` 下的安装副本计为自有技能。

| 目录 | 数量 | 已核实的机制 | 代表任务 |
| --- | ---: | --- | --- |
| [auto](../../skills/auto/) | 2 | 两包都有 `inject.md`，由 Loom CLI 处理注入 | [英语辅导](../../skills/auto/in-english/inject.md)、[修正既有技能](../../skills/auto/skill-smith/inject.md) |
| [cron](../../skills/cron/) | 4 | 外部调度，三个包另有手动模式 | 每日知识、趋势日报、[小时推进](../../skills/cron/hourly-progress/SKILL.md)、周复盘 |
| [manual](../../skills/manual/) | 14 | 14 份 Codex 策略均关闭隐式调用 | 设计 2、成长 3、计划 1、评审 5、工具 3 |

### 本地演进与取舍

- **2026-10-25，`9167bb6`**　管理功能迁到 Loom。对比市场型仓库时，值得借鉴的是如何说明包的用途和依赖，安装器仍由 Loom 负责。
- **2026-10-28，`1d23902`、`fcc0cfc`**　[合并重叠工作流](../skills-consolidation-2026-10-28.md)，将部分通用说明保留在文档中。现在的 [计划入口](../../skills/manual/plan/create/SKILL.md) 能根据请求选择创建或审查。
- **2026-10-30 至 11-04，`976252f`、`d00280e`**　新增[中断任务收尾](../../skills/manual/review/interrupted-run-closeout/SKILL.md)，随后加入仍有活跃执行者的检查。新文件、未提交、缺少日志这些迹象也可能来自正在工作的会话。

**本仓库擅长跨会话交接，最值得改进的是技能选择与效果验证。** [小时推进](../../skills/cron/hourly-progress/SKILL.md)要求完成可核验的一小步，[交接](../../skills/manual/review/handoff-receipt/SKILL.md)保留改动归属和证据边界，中断收尾再核实遗留结论。三个入口可以配合使用，目录分类本身却无法告诉新用户何时该换入口。现有[编写指南](../skill-authoring.md)已规定如何做路由和版本对照，样例覆盖全部 20 个包，仍需用实际任务结果判断效果。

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
| 1 | 用一页任务导航解释计划、评审、交接和中断收尾的分叉 | 用相同问法比较有无导航时的首次选对数、误选数和额外追问次数 |
| 2 | 为发布审查准备旧分支测试通过、仅可读、未获发布授权三个反例 | 各自指出证据缺口，不能把别的版本的通过记录用作上线依据，也不触发写操作 |
| 3 | 对一次实际技能修订比较未加载、原版和新版的输出 | 固定模型、输入和工具，同时记录选择正确性、任务完成、越界动作和耗时，保留失败例 |

以上为后续试验建议。本轮只增加调研文档，未运行这些试验。

## 样本和复核口径

- **发现候选**。通过 GitHub 搜索 `topic:agent-skills stars:>5000`、`skills in:name stars:>15000`、`"skills" "Claude Code" in:description stars:>20000` 和 `"skills" "codex" in:description stars:>10000`，再补充网页检索、[既有调研](../ref.md)及上游迁移指向。检索阈值用来发现候选，不作为统一入榜门槛。
- **筛选**。选取包含多个实际技能包，且与个人工作流、工程计划与评审、资料整理或技能编写直接相关的公开仓库。兼顾个人、团队及官方范例。剔除纯链接索引、单一技能、纯安装工具和已声明弃用的旧库。例如 [OpenAI 旧目录的迁移说明](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md) 指向现收录的 OpenAI Plugins。这是目的性抽样，不能据此推断 GitHub 全站前 14 名。
- **排名**。2026-12-12 00:26 PST（08:26 UTC）通过同一次 GitHub GraphQL 请求取得各仓库的 `stargazerCount`、`isArchived` 和 `defaultBranchRef.target.oid`。按精确的 Star 数 降序排列，从 001 连续编号。本次无并列。仓库的 Star 总数会变化，也包含插件、工具等配套内容的关注度。
- **证据**。各篇固定链接到采集时的默认分支提交，抽读 README、代表性技能、配置或样例。历史节点按 UTC 提交日期和提交记录摘要整理，属于选例。复核时可从项目页打开 GitHub 和 Stars 链接，再查末尾的固定版本。未安装或运行上游项目，未测性能、触发成功率或跨宿主兼容性。

## 本地文档与技能定义的差异

| 文档 | 实际依据 | 本文处理 |
| --- | --- | --- |
| [迁移说明第 3 行](../skills-manager-migration.md#L3) 记载 19 个活动技能 | [中断收尾](../../skills/manual/review/interrupted-run-closeout/SKILL.md) 于 10 月 30 日加入，Git 跟踪的包共 20 个 | 以 20 个为基线 |
| [README 第 44 行](../../README.md#L44) 排除 cron 手动调用 | [daily-til](../../skills/cron/daily-til/SKILL.md#L13) 支持主动记录、回顾、检索 | 计入定时与按需两种模式 |
| [README 第 44 行](../../README.md#L44) 同一分类描述 | [daily-trending](../../skills/cron/daily-trending/SKILL.md#L28) 明列手动生成摘要 | 计入定时与按需两种模式 |
| [README 第 44 行](../../README.md#L44) 同一分类描述 | [weekly-retro](../../skills/cron/weekly-retro/SKILL.md#L37) 明列手动复盘 | 计入定时与按需两种模式 |
