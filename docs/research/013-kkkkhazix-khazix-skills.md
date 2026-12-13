# 013 · KKKKhazix/khazix-skills — 将中文资讯查询与深度分析分开

[返回排名](README.md) · 个人技能库 · [GitHub](https://github.com/KKKKhazix/khazix-skills) · [★ 23,584](https://github.com/KKKKhazix/khazix-skills/stargazers) · 2026-12-12

卡兹克的个人集合同时覆盖资讯、研究、写作、存储整理和多模型协作。其中两个技能恰好对应“今天有什么新消息”和“这个产品为什么走到今天”。

[按项目查文档和源码](sources.html#13) · [固定版本目录](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96) · [跨产品设计参考](design.md)

## 纵向拆解

1. **即时查询**。`aihot` 把今日、近一周、指定主题和热点分到不同的 AIHOT 只读查询。数据来自该服务，技能说明要求在来源不可用时说明限制。
2. **专题调研**。`hv-analysis` 先看对象的历史变化，再选当下同类逐项比较，最后解释历史选择怎样影响今天的差异。用户可指定 Markdown 等交付形式。
3. **选择产物**。即时查询适合回答当下问题，专题报告需要额外的历史证据。二者是可以独立调用的包，没有要求先生成日报。

### 两次变化

- [2026-09-30](https://github.com/KKKKhazix/khazix-skills/commit/1e6adab5ecfbc36156071295a0d3e7757d50c53e) 同步 AIHOT 2.0.0 的技能说明。
- [2026-12-09](https://github.com/KKKKhazix/khazix-skills/commit/11684b4337f06d7c6a550dc8fdf8fe036f2f3cce) 新增多模型协作技能 agent-cast。

个人集合可以保留独立入口，同时扩展到协作任务。每个包对外部服务的依赖需要分别说明。

## 七个中文入口对应哪些工作

| 用户意图 | 应用入口与交付 | 前提或边界 |
| --- | --- | --- |
| 今天发生了什么 | [aihot](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/aihot/SKILL.md)按最新、时间窗、搜索、热点或日报取回内容。更多查询见[服务维护的说明](https://aihot.news/api/v1/agent) | 只读查询。限流按返回时间等待，超时或服务错误短暂重试一次，仍失败说明不可用 |
| 为什么走到今天，和谁比较 | [hv-analysis](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis/SKILL.md)整理关键节点和同类差异，[结构清单](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis/references/schema.json)帮助查漏，[转换脚本](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis/scripts/md_to_pdf.py)把 Markdown 生成网页或 PDF | 搜集证据依赖宿主，PDF 另有渲染依赖。排版成功不能证明论据充足 |
| 把素材写成文章 | [khazix-writer](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/khazix-writer/SKILL.md)判断选题、补齐需要作者提供的素材，再对照风格与质量清单 | 区分可检索事实与用户亲历 |
| 把想法交出去、找人复核 | [leader](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/leader/SKILL.md)输出可独立执行的任务书。[agent-cast](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/agent-cast/README.md)支持另出方案、检查计划、执行、审查或咨询 | 调用成员需要本机相应工具和登录状态，写好任务书不等于已经执行 |
| 整理项目知识或磁盘 | [neat-freak](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/neat-freak/SKILL.md)核对项目文档、规则和记忆。[storage-analyzer](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/storage-analyzer/SKILL.md)输出磁盘分析和清理选项 | 知识同步与磁盘操作需要不同的对象和授权 |

### 技术架构与状态

[协作调度脚本](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/agent-cast/cast.py)把场景文件和本机成员配置分开，记录会话、失败及冷却状态，退出状态能区分未初始化、未得到回答、执行后需核对等情况。磁盘功能又有自己的边界。[扫描器](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/storage-analyzer/scripts/scan.py)只产生统计 JSON，[报告生成器](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/storage-analyzer/scripts/build_report.py)负责展示，[本地服务](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/storage-analyzer/scripts/server.py#L57)再按扫描结果分别判断哪些路径能打开、移到废纸篓或直接删除。

**可借鉴的交互**　让用户从“了解情况”进入“采取动作”时看见对象和可逆性。拿“看看占空间最大的目录”验收，只展示扫描结果。若追加“处理这一项”，重新确认路径和允许的操作，不得把整份扫描报告当批量授权。

## 横向对照

- **与本仓库**　本地趋势日报能按需生成或定时运行，要求核实事件时间、去重并按日期保存。AIHOT 更适合单服务快速查询，服务中断时覆盖也会受限。参见[本地依据](../../skills/cron/daily-trending/SKILL.md)。
- **与 [003 affaan-m/ECC](003-affaan-m-ecc.md)**　两者都把新信息整理成可复用材料。AIHOT 按时间窗口查询外部事件，ECC 按项目保存会话中重复出现的行为。前者要核对时效，后者要核对经验适用范围。

## 可以验证的改进

用同一主题各做一次“最近一天的更新”和“过去半年的演变”。前者检查时间窗口和重复新闻，后者检查关键节点有没有来源，以及比较对象是否处于同一时间截面。

## 一手资料

[项目说明 · d7d6b2b2](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/README.md) · [AIHOT 查询](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/aihot/SKILL.md) · [横纵分析](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis/SKILL.md)
