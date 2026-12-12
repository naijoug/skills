# 013 · KKKKhazix/khazix-skills — 将中文资讯查询与深度分析分开

[返回排名](README.md) · 个人技能库 · [GitHub](https://github.com/KKKKhazix/khazix-skills) · [★ 23,584](https://github.com/KKKKhazix/khazix-skills/stargazers) · 2026-12-12

卡兹克的个人集合同时覆盖资讯、研究、写作、存储整理和多模型协作。其中两个技能恰好对应“今天有什么新消息”和“这个产品为什么走到今天”。

## 纵向拆解

1. **即时查询**。`aihot` 把今日、近一周、指定主题和热点分到不同的 AIHOT 只读查询。数据来自该服务，技能说明要求在来源不可用时说明限制。
2. **专题调研**。`hv-analysis` 先看对象的历史变化，再选当下同类逐项比较，最后解释历史选择怎样影响今天的差异。用户可指定 Markdown 等交付形式。
3. **选择产物**。即时查询适合回答当下问题，专题报告需要额外的历史证据。二者是可以独立调用的包，没有要求先生成日报。

### 两次变化

- [2026-09-30](https://github.com/KKKKhazix/khazix-skills/commit/1e6adab5ecfbc36156071295a0d3e7757d50c53e) 同步 AIHOT 2.0.0 的技能说明。
- [2026-12-09](https://github.com/KKKKhazix/khazix-skills/commit/11684b4337f06d7c6a550dc8fdf8fe036f2f3cce) 新增多模型协作技能 agent-cast。

个人集合可以保留独立入口，同时扩展到协作任务。每个包对外部服务的依赖需要分别说明。

## 横向对照

- **与本仓库**　本地趋势日报能按需生成或定时运行，要求核实事件时间、去重并按日期保存。AIHOT 更适合单服务快速查询，服务中断时覆盖也会受限。参见[本地依据](../../skills/cron/daily-trending/SKILL.md)。
- **与 [003 affaan-m/ECC](003-affaan-m-ecc.md)**　两者都把新信息整理成可复用材料。AIHOT 按时间窗口查询外部事件，ECC 按项目保存会话中重复出现的行为。前者要核对时效，后者要核对经验适用范围。

## 可以验证的改进

用同一主题各做一次“最近一天的更新”和“过去半年的演变”。前者检查时间窗口和重复新闻，后者检查关键节点有没有来源，以及比较对象是否处于同一时间截面。

## 一手资料

[项目说明 · d7d6b2b2](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/README.md) · [AIHOT 查询](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/aihot/SKILL.md) · [横纵分析](https://github.com/KKKKhazix/khazix-skills/blob/d7d6b2b20e6372e9be012d57897b7113d49b4f96/hv-analysis/SKILL.md)
