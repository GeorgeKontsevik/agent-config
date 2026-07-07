#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path


def repo_root(start: Path) -> Path:
    out = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=start, text=True)
    return Path(out.strip())


def submodule_paths(root: Path) -> list[Path]:
    out = subprocess.check_output(["git", "submodule", "status", "--recursive"], cwd=root, text=True)
    paths: list[Path] = []
    for line in out.splitlines():
        parts = line.strip().split()
        if len(parts) >= 2 and not line.startswith("-"):
            paths.append(root / parts[1])
    return paths


def install_link(target: Path, source: Path, *, dry_run: bool) -> None:
    rel = os.path.relpath(source, target.parent)
    if target.is_symlink() and os.readlink(target) == rel:
        return
    if target.exists() or target.is_symlink():
        if not target.is_symlink():
            raise SystemExit(f"Refusing to replace non-symlink {target}")
        if not dry_run:
            target.unlink()
    print(f"{target} -> {rel}")
    if not dry_run:
        target.symlink_to(rel)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = repo_root(Path.cwd())
    source = root / "agent-config" / "AGENTS.md"
    if not source.exists():
        raise SystemExit(f"Missing shared agent guide: {source}")

    targets = [root, *submodule_paths(root)]
    for repo in targets:
        if repo.name == "agent-config":
            continue
        install_link(repo / "AGENTS.md", source, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
