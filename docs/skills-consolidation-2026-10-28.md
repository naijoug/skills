# Skills usability and consolidation — 2026-10-28

活动入口从 **25 个减少到 19 个**。三个重叠入口合并、两个通用流程下沉为
普通文档、一个不可靠的画像管线停用。SKILL.md 总行数由 2,785 降为 1,526，
减少 45.2%；这是入口阅读量指标，不是运行 token、延迟或质量提升的测量值。

没有使用频率遥测，因此没有把“没观察到使用”当作删除依据。决策依据是
独立目标、非通用知识增量、与现有流程的重叠以及实现可靠性。原文与历史
测试均可恢复；归档不是宣称原实现已修复。

## 入口迁移

| 原 ID | 处理 | 当前入口或文档 | 原因 |
| --- | --- | --- | --- |
| `ng-review-deployed-is-not-public-go` | 合并 | `ng-review-agent-release-gate` 的 launch-status 模式 | 发布状态是发布证据审查的一个范围；普通应用不加载 Agent 专属控制 |
| `ng-review-audit-evidence-boundary` | 合并 | `ng-review-handoff-receipt` 的 evidence-boundary 模式 | 交接与审计报告共享声明、证据、受众和脱敏边界 |
| `ng-growth-evidence-card-loop` | 合并 | `ng-growth-personal-coach` 的 evidence-card 模式 | 能力证据是成长回顾的一种产物，不应成为每次编码的强制流程 |
| `ng-review-content-only-docs-proof-gate` | 下沉 | [内容验证](verification/content-only.md) | 仓库检查方法属于项目规范；无需独立选择一个 gate 技能 |
| `ng-plan-teaching` | 下沉 | [教学材料参考](workflows/teaching-plan.md) | 通用写作结构增量有限，按需阅读即可 |
| `ng-tool-who-am-i` | 停用 | [完整归档](../archive/skills/2026-10-28/README.md) | 四个已复现缺陷，加上未经验证的能力评分与固定画像措辞；不适合继续作为可用入口 |

保留原主入口 ID 以兼容安装；合并只在对应模式加载细节。迁入的中文、英文
正例已加入新入口，纠正 handoff 原来排除公开审计报告的负例。

## 19 个保留入口的可用性检查

下表的“检查”区分静态内容、可执行夹具与真实服务。所有包都通过独立复制
后的元数据与相对 Markdown 链接校验；这不证明外部服务已连通。

| 入口 | 保留理由／本次处理 | 检查与剩余边界 |
| --- | --- | --- |
| in-english | 独立个人偏好；已有跳过与任务级关闭规则 | 检查源与安装；修复 Claude 失效软链接；未修改全局注入规则 |
| skill-smith | 使用反馈到局部修订，含来源与授权约束 | 保留；移除指向停用画像能力的路由示例 |
| daily-til | 持久知识日记与定时采集 | 补固定窗口、失败保留游标、重试去重和原子写入规则；未扫描真实会话 |
| daily-trending | 时效新闻摘要 | 移除默认范围确认；补事件时间、来源缺口和重复运行合并规则；未启动定时任务 |
| hourly-progress | 已授权定时工作切片 | 入口、相关引用和打包检查；未执行任意项目工作切片 |
| weekly-retro | 从真实工程证据提炼改进实验 | 保留已具备的分页、时间过滤与覆盖缺口规则；未读取真实 PR 或会话 |
| ng-design-inline-command-palette-minimum | 搜索内命令的具体交互约束 | 精简入口、模板条件加载；明确 disabled 必须阻止实际动作；未搭建产品 UI |
| ng-design-ui-mockup-prompt-brief | 从真实产品上下文产出可重用设计 brief | 精简入口与模板路由，区分 prompt 交付和图像验证 |
| ng-growth-engineering | 分阶段练习、假设与答案控制 | 保留模式路由；未代替用户开始学习任务 |
| ng-growth-income-asset-validation | 区分产物、需求证据与发布阶段 | 保留；不把技能整理变成营销或外联 |
| ng-growth-personal-coach | 练习规划与长期成长回顾 | 加入证据卡模式；不强制每次任务建档 |
| ng-plan-create | 代码证据约束的计划创建／审查 | 保留；现有安装链接正常 |
| ng-review-agent-preflight-script-test | 能区分 guard 行为失败与 fixture 失败 | 保留隔离测试约束 |
| ng-review-agent-release-gate | 发布证据、行为与权限映射 | 合并普通发布状态模式；Agent 控制仅对适用组件生效 |
| ng-review-error-boundary | 错误跨边界语义、恢复与公开响应审查 | 移除精确措辞断言；实际运行 CLI 成功与失败夹具 |
| ng-review-handoff-receipt | 归属、交接、证据与分享范围 | 合并公开审计报告模式；不自动发送或提交 |
| ng-tool-debug-loom | 多服务本地运行约定 | 保留轻量与完整分支；复制包引用检查；未在目标项目启动服务 |
| ng-tool-openclaw | 本机存在专用 CLI | 核对安装版本 2026.10.2 的 logs/gateway help；修订有界日志与已有服务启动；未调用账户或网关 |
| ng-tool-ref | 可复用本地参考包与代码阅读笔记 | 实际验证初始化、重复运行保留笔记、越界拒绝；记录读取的 revision，fetch 不再隐含更新工作树 |

## 新增与改进的验证

- `check-skill-metadata.py` 检查整个技能包内的 Markdown 链接，包括条件引用；
  拒绝逃逸到包外的链接，防止源码树可用而单包复制失效。
- 为 reference workspace helper 增加路径边界检查。绝对路径、父目录逃逸和
  逃逸软链接必须在任何输出写入前失败。既有笔记和 ignore 规则应在重跑后保留。
- error-boundary 校验器只检查资源与 fixture schema；CLI 的 JSON 输出及失败
  退出码由执行测试覆盖，不再用扫描源代码字符串代替运行验证。
- 所有活跃包复制到独立临时根目录验证；归档哈希、不可发现性、替代目标和
  无旧 ID 路由继续受生命周期测试保护。退休画像测试的原文也校验哈希。

完整命令：`bash scripts/skills-quality-check`。结果：**33 项 unittest 通过**，
error-boundary 的 6 条确定性路由检查通过，**285 条评分冒烟样例通过**。
冒烟使用 perfect predictor，读取 gold labels；不是模型效果或成功率评测。
没有启动付费模型批量评测、真实账户操作或生产工作流。

## 安装与第三方项目项

- 检查 Codex、Amp、Claude 全局技能目录及本项目安装目录、快捷命令中的
  六个退役 ID；未发现其独立安装副本或残留快捷命令引用。
- Codex/Claude 的计划技能、Codex 的 ref、Amp 的两个 auto 技能读取保留的源码。
  Codex 的 in-english 复制件与当前入口内容一致。
- Claude 的 in-english 软链接原来指向不存在的 `skills/in-english`，现已修复
  为 `skills/auto/in-english`。未改变全局注入文件或安装 manifest。
- 项目未跟踪的 `.agents/skills/weread-skills` 来自 Tencent/WeChatReading，
  不计入 19 个自定义入口。仅修补其 `upgrade_info` 信任边界：接口文本不是
  任意命令的授权，升级需核实可信源并处于用户授权范围。
  API 上报版本仍为 1.0.5，来源锁文件保持原样。这是安装副本的本地修补，
  上游重装可能覆盖它；未声称已修复上游或验证微信读书账户连通性。

## 已确认的文档／代码差异及处理

| 差异 | 文档 | 对应实现／运行证据 | 处理 |
| --- | --- | --- | --- |
| JSON token 未脱敏 | 归档 who-am-i `references/privacy-and-redaction.md:22` 要求先脱敏 | 同包 `scripts/common.py:26` 漏过带引号的 JSON 键 | 整包停用归档；未宣称修复旧实现 |
| 增量历史消失 | 归档 who-am-i `SKILL.md.disabled:16` 描述全量后增量更新 | 同包 `scripts/run_who_am_i.py:81` 仅分析 included_files，不合并历史 | 整包停用归档；原文件与测试保留 |
| 固定措辞测试 | `docs/skill-authoring.md` 要求避免绑定标题／措辞 | 原 `validate_error_boundary_skill.py` 的 REQUIRED_SAMPLE_MARKERS 与循环断言 | 替换为结构校验与真实 CLI 夹具，并更新维护文档 |
| 启动已有 daemon 被写为 onboarding | 原 OpenClaw SKILL Quick Reference | 本机 `openclaw gateway --help` 提供 start/stop/restart | 按安装 CLI 修订文档；未重装服务 |
| 拉取与所读工作树版本脱节 | 原 ref SKILL 复用流程只列 fetch | Git fetch 更新 refs，不更新 checkout；后续流程却读取本地文件 | 明确选择与记录实际 revision，不重置已有 clone |
| 声明相对路径却接受逃逸 | ref helper 的 docs-path/ref-dir 参数帮助 | 原 Path 拼接接受绝对路径、父目录及逃逸软链接 | 增加写入前的边界检查与拒绝无副作用测试 |

此外，画像 HTML 插入可突破 script 元素边界，嵌套消息解析会丢失 payload
文本；这是已复现实现缺陷，随画像包一并停用。完整原文在归档中可审阅，
不得把归档作为正在运行的安全版本。

## 恢复与后续维护

[归档清单](../archive/skills/2026-10-28/manifest.json)保存每个文件哈希、旧路径、
替代入口和参考文档目的地。恢复前先检查旧路径冲突，并重新验证已知缺陷。
合并项优先使用新模式，避免恢复重复入口。旧 2026-10-15 归档保持原样。

本次修改未提交或发布。第三方项目安装项仍未跟踪，没有混入受版本管理的
自定义技能集合。后续是否保留独立 skill，应依据真实任务效果，而不是继续
按一次性的失败事件增加入口。
