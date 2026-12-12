# 003 · affaan-m/ECC — 把重复经验转成可复用规则

[返回排名](README.md) · 工程流程 · [GitHub](https://github.com/affaan-m/ECC) · [★ 321,490](https://github.com/affaan-m/ECC/stargazers) · 2026-12-12

ECC 同时维护技能、命令、代理和钩子。它与本地复盘工作流最接近的部分，是怎样处理反复出现的纠偏意见。

## 纵向拆解

1. **采集**。以 Claude Code 的 `continuous-learning-v2` 为例，配置观察钩子后，可从工具调用前后的事件中提取重复做法。
2. **归属**。将一条经验保存为带置信度的小规则，区分项目范围和全局范围，避免把某个仓库的偏好扩散到所有项目。
3. **再利用**。`evolve` 将相近规则归组，给出建议，或在指定生成选项时形成命令、技能或代理候选。需要额外维护观察进程和本地状态。

### 两次变化

- [2026-07-26](https://github.com/affaan-m/ECC/commit/5debb798c8941beedfef3d01c3318e04c700872a) 修复非 Git 目录下对项目目录设置的处理。
- [2026-08-12](https://github.com/affaan-m/ECC/commit/afa0b356495532923621856b4c42eb9a3b00369a) 为观察进程无法持续运行的情况增加告警。

这两个故障点都会影响复盘的可信度。先弄清观察的是哪个项目、观察是否发生，才能解释“本周没有发现重复问题”。

## 横向对照

- **与本仓库**　本地周复盘也会寻找重复模式，并提出下一周的实验。ECC 把采集前移到会话事件，本地从提交、评审或用户提供的记录开始。参见[本地依据](../../skills/cron/weekly-retro/SKILL.md)。
- **与 [004 anthropics/skills](004-anthropics-skills.md)**　ECC 侧重发现值得固化的经验，Anthropic 的创作工具更适合验证某次修改能否改善结果。

## 可以验证的改进

给复盘结论试加“适用仓库、证据、反例”三项。用两个开发习惯相反的仓库做纸面测试，检查项目特例是否被误写成通用规范，同时区分无数据与无问题。

## 一手资料

[项目说明 · 4adeee67](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/README.md) · [经验提取](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/skills/continuous-learning-v2/SKILL.md) · [演化命令](https://github.com/affaan-m/ECC/blob/4adeee6732a12d1540f49a4d50a38ce8c97f9a53/commands/evolve.md)
