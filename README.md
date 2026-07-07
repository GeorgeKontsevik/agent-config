# agent-config

Single shared source for agent instructions and repository cookie-cutter files.

## Scheme

```mermaid
flowchart LR
    A[Inputs] --> B[Run: scripts/apply_repo_standard.py]
    B --> C[Checked outputs]
    C --> D[Paper / thesis use]
```

## Main Result

![Main result](docs/readme_result.svg)

## Run

Entrypoint: `scripts/apply_repo_standard.py`

Human:

```bash
python3 scripts/apply_repo_standard.py --dry-run
```

Agent:

Edit templates once, apply from the super-project root, then verify dry-run is empty.

## Publication

Not applicable.

## Next Steps / Heuristics

Keep AGENTS.md shared; avoid per-repo instruction forks unless promoted back here.
