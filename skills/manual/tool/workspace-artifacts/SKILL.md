---
name: ng-tool-workspace-artifacts
description: 盘点 Git 工作区临时产物和磁盘占用，复用项目缓存，预览并安全收尾已结束的本地运行。适用于显式请求检查或清理 QA、构建缓存和任务残留。
---

# Workspace artifacts

先从当前任务确定授权的物理工作区，读取适用的 AGENTS.md。命令中的 `ARTIFACTS` 指向本 skill 自带的 [scripts/artifacts.py](scripts/artifacts.py)。使用 Python 3.9+，写操作和进程检查在 macOS/Linux 上运行。从工作区根目录执行以下示例。单仓库用 `.` 作为 REPO，多仓库用工作区相对路径。

```sh
python3 "$ARTIFACTS" check
python3 "$ARTIFACTS" check "$REPO" --top 10
```

无参数也只读。盘点 Git 仓库中各层的 `.qa`、`.tmp`、`.local`、`.backup`。输出目录大小和最近修改日期，托管运行另列保留状态。它报告此刻的用量；若有上次盘点结果，可比较同路径的增长量。大小、时间、Git 忽略状态仅用于排序，均不能证明可以删除。

## 创建可收尾的运行

```sh
python3 "$ARTIFACTS" run "$REPO" -- go test ./...
python3 "$ARTIFACTS" run "$REPO" --output test.log -- sh -c 'go test ./... > "$ARTIFACT_DIR/test.log" 2>&1'
```

在子模块目录执行时，把 `--workspace "$WORKSPACE_ROOT"` 放在子命令前。启动器保留仓库内调用者的 cwd；从仓库外调用时在目标仓库根执行。它继承本地依赖、网络和身份策略，仅为子进程设置项目缓存及 Go 临时目录。声明输出时创建唯一 run ID。仅复用缓存时免建任务目录。子命令退出码传回调用者。后台服务应使用项目的服务启动入口。

公共缓存固定在各仓库 `.tmp/workspace-artifacts/cache/` 下。一次性工作写入 `$ARTIFACT_DIR`。只把已知可重建的 build.log、test.log、typecheck.log、checks.test 或 build.tsbuildinfo 用 `--output` 明确登记。原始输入、备份、数据库、私有模块、Git 历史、迁移/回滚记录和仍被引用的证据放在项目约定的位置，不登记为临时输出。有待办、外部引用或原因不明时，在 run 目录放置 `KEEP` 并注明保留原因。

## 预览与执行收尾

```sh
python3 "$ARTIFACTS" finish "$REPO" "$RUN_ID"
python3 "$ARTIFACTS" finish "$REPO" "$RUN_ID" --apply
```

默认只预览。执行前核对用户的清理范围与保留要求，确认任务结束且待删输出没有保留引用。成功输出保留至少 7 天；失败现场至少 30 天，确认问题已解决后显式加 `--resolved`。空的成功运行可立即收尾。申请 `--apply` 时使用已有的明确删除授权；仅要求盘点时停在清单。

执行端逐文件核验登记指纹、Git 跟踪、路径以及宿主机进程和打开文件。出现 KEEP、额外文件、非空 Go 临时目录、已修改输出、链接、占用或检查权限不足时整次保留。普通收尾仅处理指定 ID。对中断且缺少完成记录的现场先人工核对。交付时报告回收量、剩余文件、保留原因及到期时间。

## 既有缓存与历史文件

脚本对历史目录提供盘点。需要清理历史文件时另列具体候选和大小，逐项核验来源、重建方式、保留引用、Git 与占用，再按用户明确授权的清单操作。媒体用原件哈希及生成配方区分衍生文件；Go 模块区分公共下载、私有模块和 VCS 缓存。一直保留来源不明、仍使用或受保护的数据。禁止将整个历史目录塞进托管运行以绕过核验。定期盘点可按项目政策每周运行，只在用户要求时设置调度。
