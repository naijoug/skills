#!/usr/bin/env python3
"""Local workspace cache launcher, read-only inventory and single-run finalizer."""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import time

WORKSPACE = Path.cwd().resolve()
MANAGED = Path(".tmp/workspace-artifacts")
STATE = "run.json"
OUTPUTS = {"build.log", "test.log", "typecheck.log", "checks.test", "build.tsbuildinfo"}
SCOPES = {".qa", ".tmp", ".local", ".backup"}
PRUNE = {".git", "node_modules", "vendor", ".venv", "venv", "dist", "build", "__pycache__"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(repo, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", repo, *args])


def physical(path):
    require(path.is_relative_to(WORKSPACE) and path.resolve() == path,
            f"Refusing a path outside the workspace or through a link: {path}")
    return path


def repository(name):
    require(name == "." or (Path(name).parts and not Path(name).is_absolute()
            and all(not part.startswith(".") for part in Path(name).parts)),
            f"Expected a workspace-relative repository name: {name}")
    repo = physical(WORKSPACE / name)
    require((repo / ".git").exists() and Path(os.fsdecode(git(repo, "rev-parse", "--show-toplevel")).strip()) == repo,
            f"Not a repository root: {repo}")
    return repo


def fail_walk(error):
    raise error


def usage(path):
    """Count allocated bytes and newest file mtime, without following links."""
    total = 0
    newest = path.lstat().st_mtime
    for base, dirs, files in os.walk(path, onerror=fail_walk):
        dirs[:] = [d for d in dirs if not (Path(base) / d).is_symlink()]
        for name in files:
            try:
                st = (Path(base) / name).lstat()
            except FileNotFoundError:  # a live build may have rotated a file
                continue
            if stat.S_ISREG(st.st_mode):
                total += st.st_blocks * 512
                newest = max(newest, st.st_mtime)
    return total, newest


def check(repos, limit):
    rows = []
    for repo in repos:
        for base, dirs, _ in os.walk(repo, onerror=fail_walk):
            for name in dirs.copy():
                path = Path(base) / name
                if path.is_symlink() or name in PRUNE or (path / ".git").exists():
                    dirs.remove(name)
                elif name in SCOPES:
                    dirs.remove(name)
                    for entry in path.iterdir():
                        if entry.is_symlink():
                            continue
                        if entry.is_dir():
                            size, newest = usage(entry)
                        else:
                            st = entry.stat()
                            size, newest = st.st_blocks * 512, st.st_mtime
                        rows.append((size, newest, entry.relative_to(WORKSPACE)))
        runs = physical(repo / MANAGED / "runs")
        if runs.is_dir():
            for run in sorted(runs.iterdir()):
                try:
                    _, _, reason = review(run)
                except (ValueError, OSError) as error:
                    reason = f"held: {error}"
                print(f"{run.relative_to(WORKSPACE)}  {reason}")
    print(f"{sum(row[0] for row in rows) / 1e6:.1f} MB across inspected scopes; largest entries:")
    for size, newest, path in sorted(rows, reverse=True)[:limit]:
        print(f"{size / 1e6:10.1f} MB  {dt.date.fromtimestamp(newest)}  {path}")


def fingerprint(path):
    st = path.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1, f"Non-regular or linked file: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, digest.hexdigest()]


def initialize(repo):
    base = physical(repo / MANAGED)
    require(not git(repo, "ls-files", "--", str(MANAGED)), "Managed directory contains tracked files")
    require(not base.exists() or not any(base.iterdir()) or (base / ".gitignore").is_file(),
            "Existing unmanaged directory; inspect it before initialization")
    require(not repo.name.lower().startswith("backup"), "Backup checkout is report-only")
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    ignore = physical(base / ".gitignore")
    try:
        with ignore.open("x") as f:
            f.write("*\n")
    except FileExistsError:
        require(ignore.read_text() == "*\n", "Unexpected managed .gitignore")
    for name in ["cache/go-build", "cache/go-mod", "cache/go-tmp", "cache/npm", "cache/pnpm-store", "cache/pip", "runs"]:
        physical(base / name).mkdir(mode=0o700, parents=True, exist_ok=True)
    return base


def run_command(repo, outputs, command):
    require(command, "Pass the local command after --")
    base = initialize(repo)
    env = os.environ.copy()
    mapping = {"GOCACHE": "go-build", "GOMODCACHE": "go-mod", "npm_config_cache": "npm",
               "npm_config_store_dir": "pnpm-store", "PIP_CACHE_DIR": "pip"}
    env.update({key: str(base / "cache" / folder) for key, folder in mapping.items()})
    env.pop("ARTIFACT_DIR", None)
    env["GOTMPDIR"] = str(base / "cache/go-tmp")
    if outputs:
        run = Path(tempfile.mkdtemp(prefix="run-", dir=base / "runs"))
        (run / "go-tmp").mkdir(mode=0o700)
        env.update(GOTMPDIR=str(run / "go-tmp"), ARTIFACT_DIR=str(run))
        print(f"Artifact run: {repo.relative_to(WORKSPACE)} {run.name}", flush=True)
    cwd = Path.cwd().resolve()
    code = subprocess.run(command, env=env, cwd=cwd if cwd.is_relative_to(repo) else repo).returncode
    if not outputs:
        return code if code >= 0 else 128 - code
    # Absence of completed metadata (e.g. on interruption) holds the entire run.
    records = {name: fingerprint(physical(run / name)) for name in outputs
               if (run / name).exists()}
    with physical(run / STATE).open("x") as f:
        json.dump({"version": 1, "id": run.name, "finished": time.time(),
                   "exit_code": code, "outputs": records}, f)
    print(f"{run.name}: exit {code}, {len(records)} declared outputs; review with finish", flush=True)
    return code if code >= 0 else 128 - code


def review(run, resolved=False):
    physical(run)
    require(re.fullmatch(r"run-[a-z0-9_]{8}", run.name), "Invalid run ID")
    state_path = physical(run / STATE)
    st = state_path.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size < 16384,
            "Invalid run metadata")
    data = json.loads(state_path.read_text())
    require(isinstance(data, dict) and data.get("version") == 1 and data.get("id") == run.name
            and isinstance(data.get("outputs"), dict) and data["outputs"].keys() <= OUTPUTS
            and type(data.get("exit_code")) is int and isinstance(data.get("finished"), (int, float))
            and 0 < data["finished"] <= time.time(), "Invalid or incomplete run metadata")
    expected = data["outputs"]
    unknown = {p.name for p in run.iterdir()} - {STATE, "go-tmp", *expected}
    require(not unknown, f"Pinned or unregistered contents: {sorted(unknown)}")
    scratch = physical(run / "go-tmp")
    require(not scratch.exists() or (scratch.is_dir() and not any(scratch.iterdir())),
            "Go temporary directory contains unreviewed files")
    files = []
    for name, recorded in expected.items():
        path = physical(run / name)
        if path.exists():  # safe retry after an interrupted finalization
            require(fingerprint(path) == recorded, f"Recorded output changed: {name}")
            files.append(path)
    days = 7 if data["exit_code"] == 0 else 30
    age = (time.time() - max([data["finished"], *[p.stat().st_mtime for p in files]])) / 86400
    # A failure may leave only run.json if the command never opened its log.
    if (files or data["exit_code"] != 0) and age < days:
        reason = f"retained ({age:.1f} of {days} days)"
    elif data["exit_code"] and not resolved:
        reason = "failed run; requires confirmed resolution"
    else:
        reason = "ready for final use check"
    return data, files, reason


def ensure_idle(run):
    # Require host process visibility. An empty/partial lsof in a sandbox is not clearance.
    process_table = subprocess.check_output(["ps", "-axo", "pid=,ppid=,command="])
    parents = {}
    arguments = {}
    for row in process_table.splitlines():
        fields = row.split(None, 2)
        if len(fields) == 3:
            parents[int(fields[0])] = int(fields[1])
            arguments[int(fields[0])] = fields[2]
    require(1 in parents and os.getpid() in parents, "Process inventory unavailable; retained")
    ancestors = set()
    pid = os.getpid()
    while pid in parents and pid not in ancestors:
        ancestors.add(pid)
        pid = parents[pid]
    require(not any(os.fsencode(run.name) in args for pid, args in arguments.items()
                    if pid not in ancestors), "Another process references this run; retained")
    # Include same-user child environments, even when a worker has closed its files.
    environments = subprocess.check_output(["ps", "eww", "-U", str(os.getuid()), "-o", "pid=,command="])
    for row in environments.splitlines():
        fields = row.split(None, 1)
        if len(fields) == 2 and int(fields[0]) not in ancestors:
            require(os.fsencode(run.name) not in fields[1], "A process references the run; retained")
    inventory = subprocess.run(["lsof", "-nP", "-Fpn"], capture_output=True)
    require(inventory.returncode == 0 and not inventory.stderr and
            b"p" + str(os.getpid()).encode() in inventory.stdout.splitlines(),
            "Open-file inventory unavailable; retained")
    prefix = os.fsencode(run)
    for line in inventory.stdout.splitlines():
        if line.startswith(b"n"):
            require(line[1:] != prefix and not line[1:].startswith(prefix + b"/"),
                    "A process has the run open; retained")


def finish(repo, run_id, apply, resolved):
    require(re.fullmatch(r"run-[a-z0-9_]{8}", run_id), "Invalid run ID")
    run = physical(repo / MANAGED / "runs" / run_id)
    data, files, reason = review(run, resolved)
    print(f"{run_id}: {reason}; {len(files)} outputs ({sum(p.stat().st_size for p in files)} bytes)")
    for path in files:
        print(f"  {path.relative_to(WORKSPACE)}  {path.stat().st_size} bytes")
    if not apply:
        return
    require(reason == "ready for final use check", reason)
    require(not git(repo, "ls-files", "--", str(run.relative_to(repo))), "Run contains tracked files")
    # The lock is on the parent directory, outside the target of the lsof check.
    parent_fd = os.open(physical(run.parent), os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(parent_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        ensure_idle(run)
        data, files, reason = review(run, resolved)
        require(reason == "ready for final use check", reason)
        for path in files:
            physical(path).unlink()
        scratch = physical(run / "go-tmp")
        if scratch.exists():
            scratch.rmdir()
        physical(run / STATE).unlink()
        physical(run).rmdir()
        print(f"Finalized {run_id}")
    finally:
        os.close(parent_fd)


def main(argv):
    global WORKSPACE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, default=Path.cwd(), help="authorized checkout or workspace root")
    sub = parser.add_subparsers(dest="action")
    scan = sub.add_parser("check", help="read-only disk and run inventory")
    scan.add_argument("project", nargs="?")
    scan.add_argument("--top", type=int, default=15)
    launch = sub.add_parser("run", help="execute with persistent per-repo caches")
    launch.add_argument("project")
    launch.add_argument("--output", action="append", choices=sorted(OUTPUTS), default=[])
    close = sub.add_parser("finish", help="preview one run; --apply requires confirmed disuse")
    close.add_argument("project")
    close.add_argument("run_id")
    close.add_argument("--apply", action="store_true")
    close.add_argument("--resolved", action="store_true", help="operator has resolved this failed run")
    command = []
    if "--" in argv:
        cut = argv.index("--")
        argv, command = argv[:cut], argv[cut + 1:]
    args = parser.parse_args(argv)
    WORKSPACE = args.workspace.absolute()
    require(WORKSPACE.is_dir() and WORKSPACE.resolve() == WORKSPACE
            and WORKSPACE not in (Path("/"), Path.home()), "Use a physical repository or workspace path")
    if args.action is None:
        args.action, args.project, args.top = "check", None, 15
    require(not command or args.action == "run", "Only run accepts a command after --")
    if args.action == "check":
        require(args.top > 0, "--top must be positive")
        if args.project:
            repos = [repository(args.project)]
        else:
            if (WORKSPACE / ".git").exists():
                repos = [repository(".")]
            else:
                repos = []
                for child in sorted(WORKSPACE.iterdir()):
                    if child.name.startswith(".") or child.is_symlink() or not child.is_dir():
                        continue
                    if (child / ".git").exists():
                        repos.append(repository(child.name))
                    else:
                        repos.extend(repository(str(g.parent.relative_to(WORKSPACE)))
                                     for g in sorted(child.glob("*/.git"))
                                     if not g.parent.name.startswith(".") and not g.parent.is_symlink())
                require(repos, "No Git repositories discovered; specify a checkout")
        check(repos, args.top)
    elif args.action == "run":
        return run_command(repository(args.project), args.output, command)
    else:
        finish(repository(args.project), args.run_id, args.apply, args.resolved)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        sys.exit(f"workspace-artifacts: {exc}")
