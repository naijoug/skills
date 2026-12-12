#!/usr/bin/env python3
"""Initialize docs/ref.md and .ref/ for a target project."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def confined_path(project_root: Path, value: str) -> Path:
    """Reject escaping paths (including existing symlinks) before any mutation."""
    relative = Path(value)
    if relative.is_absolute() or not value.strip() or "\n" in value or "\r" in value:
        raise ValueError(f"Expected a project-relative path: {value!r}")
    target = (project_root / relative).resolve()
    if target == project_root or not target.is_relative_to(project_root):
        raise ValueError(f"Path escapes the project or names its root: {value!r}")
    parts = target.relative_to(project_root).parts
    if any(part.lower() == ".git" or "\n" in part or "\r" in part for part in parts):
        raise ValueError("Project outputs cannot use Git metadata directories or line breaks")
    return target


def ensure_gitignore_entry(path: Path, relative_dir: Path) -> None:
    # Root the literal path so another directory with the same name stays visible.
    name = relative_dir.as_posix()
    literal = "".join("\\" + c if c in "\\*?[]" else c for c in name)
    entry = f"/{literal}/".encode()
    existing = path.read_bytes() if path.exists() else b""
    lines = existing.splitlines()
    if entry in lines or (not name.startswith(("#", "!")) and entry[1:] in lines):
        return
    newline = b"\r\n" if b"\r\n" in existing else b"\n"
    with path.open("ab") as stream:
        if existing and not existing.endswith(b"\n"):
            stream.write(newline)
        stream.write(entry + newline)


def render_ref_template(topic: str, repos_path: str) -> str:
    return (
        "# Reference Pack\n\n"
        f"- Topic: `{topic}`\n"
        f"- Generated: `{now_iso()}`\n"
        "- Scope: `initialized`\n\n"
        "## Search Queries\n\n"
        "## Official Docs\n\n"
        "| Title | Link | Why It Matters |\n"
        "| --- | --- | --- |\n"
        "|  |  |  |\n\n"
        "## Open Source Projects\n\n"
        "| Project | Link | Local Path | Why Selected |\n"
        "| --- | --- | --- | --- |\n"
        f"|  |  | `{repos_path}/` |  |\n\n"
        "## Repo Notes\n\n"
        "### <repo-name>\n\n"
        "- Local path:\n"
        "- Coverage:\n"
        "- Key files/modules:\n"
        "- Mechanisms worth borrowing:\n"
        "- Caveats:\n\n"
        "## Cross-Project Patterns\n\n"
        "## Recommended Directions\n\n"
        "## Open Questions\n"
    )


def initialize_ref_doc(path: Path, topic: str, repos_path: str, overwrite: bool) -> str:
    existed = path.exists()
    if existed and not overwrite:
        return "exists"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_ref_template(topic, repos_path), encoding="utf-8")
    return "overwritten" if existed else "created"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Prepare docs/ref.md and .ref workspace.")
    parser.add_argument("--project-root", default=".", help="Target project root")
    parser.add_argument("--topic", default="TBD", help="Reference topic shown in docs/ref.md")
    parser.add_argument("--docs-path", default="docs/ref.md", help="Path relative to project root")
    parser.add_argument("--ref-dir", default=".ref", help="Reference directory relative to project root")
    parser.add_argument("--overwrite", action="store_true", help="Replace the selected memo if it exists")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    project_root = Path(args.project_root).expanduser().resolve()
    try:
        docs_path = confined_path(project_root, args.docs_path)
        ref_dir = confined_path(project_root, args.ref_dir)
        repos_dir = confined_path(project_root, str(Path(args.ref_dir) / "repos"))
        gitignore_path = confined_path(project_root, ".gitignore")
        if gitignore_path != project_root / ".gitignore" or repos_dir != ref_dir / "repos":
            raise ValueError("The ignore file and repos directory must not be redirected")
        if docs_path == gitignore_path:
            raise ValueError("The reference memo cannot replace .gitignore")
        if docs_path.is_relative_to(ref_dir):
            raise ValueError("Keep the reference memo outside the ignored checkout directory")
        directories = (repos_dir, docs_path.parent)
        for directory in directories:
            ancestor = directory
            while not ancestor.exists():
                ancestor = ancestor.parent
            if not ancestor.is_dir():
                raise ValueError(f"Expected a directory: {ancestor}")
        for output in (docs_path, gitignore_path):
            if output.exists() and not output.is_file():
                raise ValueError(f"Expected a file: {output}")
            if any(directory.is_relative_to(output) for directory in directories):
                raise ValueError(f"Conflicting file and directory paths: {output}")
    except ValueError as error:
        parser.error(str(error))

    repos_dir.mkdir(parents=True, exist_ok=True)
    ensure_gitignore_entry(gitignore_path, ref_dir.relative_to(project_root))
    doc_status = initialize_ref_doc(docs_path, args.topic.strip() or "TBD",
                                    repos_dir.relative_to(project_root).as_posix(), args.overwrite)

    result = {
        "project_root": str(project_root),
        "docs_path": str(docs_path),
        "doc_status": doc_status,
        "ref_dir": str(ref_dir),
        "repos_dir": str(repos_dir),
        "gitignore_path": str(gitignore_path),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
