#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path


STANDARD_MARKER = "# --- dissertation cookie-cutter ---"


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


def write_if_missing(path: Path, content: str, *, dry_run: bool = False) -> bool:
    if path.exists() or path.is_symlink():
        return False
    if not dry_run:
        path.write_text(content)
    return True


def ensure_gitignore(repo: Path, block: str, *, dry_run: bool = False) -> bool:
    path = repo / ".gitignore"
    if path.exists():
        text = path.read_text(errors="ignore")
        if STANDARD_MARKER in text:
            return False
        sep = "" if text.endswith("\n") or not text else "\n"
        if not dry_run:
            path.write_text(f"{text}{sep}\n{block}\n")
        return True
    if not dry_run:
        path.write_text(f"{block}\n")
    return True


def ensure_agent_link(repo: Path, source: Path, *, dry_run: bool = False) -> bool:
    if repo.name == "agent-config":
        return False
    target = repo / "AGENTS.md"
    rel = os.path.relpath(source, target.parent)
    if target.is_symlink() and os.readlink(target) == rel:
        return False
    if target.exists() or target.is_symlink():
        if not target.is_symlink():
            raise SystemExit(f"Refusing to replace non-symlink {target}")
        if not dry_run:
            target.unlink()
    if not dry_run:
        target.symlink_to(rel)
    return True


def has_dependency_manifest(repo: Path) -> bool:
    patterns = ["pyproject.toml", "uv.lock", "requirements.txt", "setup.py", "setup.cfg"]
    return any((repo / pattern).exists() for pattern in patterns)


def standardize_repo(repo: Path, root: Path, templates: Path, *, dry_run: bool = False) -> list[str]:
    changed: list[str] = []
    project_name = repo.name if repo != root else root.name
    agent_source = root / "agent-config" / "AGENTS.md"

    editorconfig = (templates / "editorconfig").read_text()
    contributing = (templates / "CONTRIBUTING.md").read_text()
    makefile = (templates / "Makefile").read_text()
    readme = (templates / "README.md").read_text().replace("{{PROJECT_NAME}}", project_name)
    gitignore_block = (templates / "gitignore-block.txt").read_text()

    if ensure_agent_link(repo, agent_source, dry_run=dry_run):
        changed.append("AGENTS.md")
    if ensure_gitignore(repo, gitignore_block, dry_run=dry_run):
        changed.append(".gitignore")
    if write_if_missing(repo / ".editorconfig", editorconfig, dry_run=dry_run):
        changed.append(".editorconfig")
    if write_if_missing(repo / "CONTRIBUTING.md", contributing, dry_run=dry_run):
        changed.append("CONTRIBUTING.md")
    if write_if_missing(repo / "Makefile", makefile, dry_run=dry_run):
        changed.append("Makefile")
    if write_if_missing(repo / "README.md", readme, dry_run=dry_run):
        changed.append("README.md")
    if not has_dependency_manifest(repo):
        pyproject = (
            "[project]\n"
            f"name = \"{project_name.replace('_', '-')}\"\n"
            "version = \"0.1.0\"\n"
            "requires-python = \">=3.11\"\n"
            "dependencies = []\n\n"
            "[tool.uv]\n"
            "package = false\n"
        )
        if write_if_missing(repo / "pyproject.toml", pyproject, dry_run=dry_run):
            changed.append("pyproject.toml")
    return changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = repo_root(Path.cwd())
    templates = root / "agent-config" / "templates"
    repos = [root, *submodule_paths(root)]

    for repo in repos:
        changed = standardize_repo(repo, root, templates, dry_run=args.dry_run)
        if changed:
            print(f"{repo}: {', '.join(changed)}")


if __name__ == "__main__":
    main()
