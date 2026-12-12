# Skills 管理功能归 Loom

本仓库只维护 `skills/` 中的[活动技能](../README.md#choose-a-skill-by-outcome)和必要说明。安装与管理使用 Loom。
旧 Manager 应用、启动器、数据和根目录质量工具均不再保留。

## 管理入口

在 Loom 的 Settings → Skills 添加本地 `skills/` 目录，或使用已安装的 CLI：

```bash
"/Applications/Loom.app/Contents/MacOS/loom-skills" list --skills-root "$PWD/skills" --json
"/Applications/Loom.app/Contents/MacOS/loom-skills" tui --skills-root "$PWD/skills"
```

这只是入口说明，不表示本轮验证了 Loom 的全部功能或外部账号。
保留现有安装与凭据，不导入旧 Manager 数据，也不在本仓库重建应用或转发启动器。

## 历史与恢复

Manager 退役前源码可从 Git 提交 `0f864ee` 查看。2026-10-28 用户进一步选择
只保留技能内容和必要文档，移除根目录 `archive`、`scripts`、`tests`。
这些目录最后保存在 Git 提交 `1d23902`；旧迁移验证记录也可查看该版本。

当前内容验证方法见 [编写说明](skill-authoring.md)，不再调用已删除的根目录
检查脚本。技能包自身需要的脚本仍保留，按相应技能说明执行。
