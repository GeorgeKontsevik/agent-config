# agent-config

Shared agent rules and repo-standard templates. This is the single source for `AGENTS.md`, cookie-cutter support files, and install/sync scripts used by the dissertation submodules.

## System Map

```mermaid
flowchart LR
    RULES[AGENTS.md] --> INSTALL[scripts/install_agent_config.py]
    TPL[templates/] --> STANDARD[scripts/apply_repo_standard.py]
    INSTALL --> REPOS[project repos]
    STANDARD --> REPOS
    REPOS --> SAME[consistent agent behavior]
```

## Main Image

![Shared agent-file distribution](docs/readme_project_map.svg)

## Run

Entrypoint: `scripts/apply_repo_standard.py`

Human:

```bash
uv run python scripts/apply_repo_standard.py /path/to/repo
```

Agent: change shared rules here first, then reinstall/sync into target repos instead of editing duplicated agent files.

## Publication

No publication; infrastructure repo for the dissertation workspace.

## Next Steps / Heuristics

Heuristic: one canonical agent rule set, many installed links/copies. Keep templates boring and avoid project-specific policy here unless it applies everywhere.
