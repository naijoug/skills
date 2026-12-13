# 003 · affaan-m/ECC — 把重复经验转成可复用规则

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/affaan-m/ECC) · [★ 321,490](https://github.com/affaan-m/ECC/stargazers) · 2026-12-12

ECC 同时维护技能、命令、代理和钩子。它与本地复盘工作流最接近的部分，是怎样处理反复出现的纠偏意见。

[按项目查文档和源码](sources.html#3) · [固定版本目录](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) · [跨产品设计参考](design.md)

## 纵向拆解

1. **采集**。以 Claude Code 的 `continuous-learning-v2` 为例，配置观察钩子后，可从工具调用前后的事件中提取重复做法。
2. **归属**。将一条经验保存为带置信度的小规则，区分项目范围和全局范围，避免把某个仓库的偏好扩散到所有项目。
3. **再利用**。`evolve` 将相近规则归组，给出建议，或在指定生成选项时形成命令、技能或代理候选。需要额外维护观察进程和本地状态。

### 两次变化

- [2026-07-26](https://github.com/affaan-m/ECC/commit/5debb798c8941beedfef3d01c3318e04c700872a) 修复非 Git 目录下对项目目录设置的处理。
- [2026-08-12](https://github.com/affaan-m/ECC/commit/afa0b356495532923621856b4c42eb9a3b00369a) 为观察进程无法持续运行的情况增加告警。

这两个故障点都会影响复盘的可信度。先弄清观察的是哪个项目、观察是否发生，才能解释“本周没有发现重复问题”。

## 把一次操作变成可审阅的经验

ECC 提供[命令与角色对应表](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/COMMAND-AGENT-MAP.md)、[按需安装设计](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/SELECTIVE-INSTALL-ARCHITECTURE.md)和[跨宿主适配说明](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/docs/MANUAL-ADAPTATION-GUIDE.md)。前两者分别回答“交给谁”和“装哪些内容”。安装设计包含拟议改造，下文只沿持续学习包中可定位的代码说明运行过程。

### 技术架构与状态

| 阶段 | 输入与处理 | 用户可以检查什么 |
| --- | --- | --- |
| 归属 | [项目识别脚本](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/scripts/detect-project.sh)优先利用 Git 远端标识，缺远端时可按路径区分，找不到项目时回到全局 | 当前目录是否被正确识别。同一路径移动、换远端和未初始化仓库值得分别检查 |
| 采集 | [观察钩子](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/hooks/observe.sh#L415)把事件写到项目的 `observations.jsonl`，包含工具、项目等字段，有脱敏与归档处理 | 事件文件包含工作上下文，部署前仍需确认采集范围和保留期限 |
| 归纳 | [观察循环](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/agents/observer-loop.sh#L198)检查数量，截取近期样本，调用模型寻找重复行为。分析失败或缺少完成记录时保留材料以便重试 | 已采集、已分析、已形成候选是三个进度。观察循环未工作时不能显示已学会 |
| 审阅和生成 | [命令实现](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/scripts/instinct-cli.py#L1331)读入规则并分析组合，显式生成才写出[技能、命令或角色文件](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/scripts/instinct-cli.py#L1981)。[提升作用域](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/scripts/instinct-cli.py#L1617)另有入口 | 规则可查触发条件、动作、置信度和范围。生成文件后还要决定是否采纳 |

**技术取舍**　事件日志、模型判断、规则文件和宿主加载是四处不同的状态。把置信度当成建议排序有用，用它直接改变所有项目容易放大错误。项目识别失败时的全局回退尤其需要在界面显眼处提示。

**可借鉴的交互**　周复盘出现“改接口后刷新类型”时，展示来源项目、支持样本和一个不适用项目，先预览候选。模拟分析中断后重试，用户仍能看到原始依据。同一候选再次出现时合并证据，未采纳前不修改其他项目的规则。

## 横向对照

- **与本仓库**　本地周复盘也会寻找重复模式，并提出下一周的实验。ECC 把采集前移到会话事件，本地从提交、评审或用户提供的记录开始。参见[本地依据](../../skills/cron/weekly-retro/SKILL.md)。
- **与 [004 anthropics/skills](004-anthropics-skills.md)**　ECC 侧重发现值得固化的经验，Anthropic 的创作工具更适合验证某次修改能否改善结果。

## 可以验证的改进

给复盘结论试加“适用仓库、证据、反例”三项。用两个开发习惯相反的仓库做纸面测试，检查项目特例是否被误写成通用规范，同时区分无数据与无问题。

## 一手资料

[项目说明 · 4adeee67](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/README.md) · [经验提取](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md) · [演化命令](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/commands/evolve.md)
