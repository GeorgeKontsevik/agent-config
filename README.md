# agent-config

---

[![PyPi](https://badge.fury.io/py/agent-config.svg)](https://badge.fury.io/py/agent-config)
[![OSA-improved](https://img.shields.io/badge/improved%20by-OSA-yellow)](https://github.com/aimclub/OSA)

---

## Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Getting Started](#getting-started)
- [Architecture](#architecture)
- [API Reference](#api-reference)
- [Contributing](#contributing)
- [Citation](#citation)

---

## Overview

`agent-config` provides shared repository-standardization tooling and agent instructions for the dissertation project workspace. It is intended for developers and maintainers who need a consistent `AGENTS.md` policy and common support files across the root repository and its submodules. The repo includes scripts for installing the shared agent guide and for applying the standard template set to eligible repositories. For a runnable entry point and usage flow, see Getting Started.

---

## Installation

**Prerequisites:** requires Python >=3.11

Install agent-config using one of the following methods:

**Using PyPi:**

```sh
pip install agent-config
```

---

## Getting Started

## Prerequisites

- Python 3.11 or newer, as declared in `pyproject.toml`.
- Git, since the repository scripts resolve the workspace root and submodules with `git rev-parse` and `git submodule status --recursive`.

## Quick start

1. Clone the repository and change into the workspace root.
2. Make sure `agent-config/AGENTS.md` is present; the install script uses it as the shared source file.
3. Install the shared agent link into the root repo and any submodules:

```bash
python3 scripts/install_agent_config.py
```

4. If you want to standardize the workspace skeleton files, run the repository standardizer:

```bash
python3 scripts/apply_repo_standard.py
```

5. Use `--dry-run` with either script to preview changes without writing files.

The repository also includes a `Makefile` with `status` and `check` targets, but `check` only prints that no project-specific check target is configured.

---

## Architecture

This repository is a small tooling and policy hub for the dissertation workspace rather than an application itself. The main pieces are:

- `AGENTS.md`, which defines the shared working rules for the dissertation project family.
- `templates/`, which holds standard files used to bootstrap or normalize repositories, including `README.md`, `CONTRIBUTING.md`, `Makefile`, `.editorconfig`, and a shared `.gitignore` block.
- `scripts/install_agent_config.py`, which links each repository’s `AGENTS.md` back to the shared copy in `agent-config`.
- `scripts/apply_repo_standard.py`, which applies the shared repository standard across the root repo and its submodules by installing missing template files, updating `.gitignore`, and creating a minimal `pyproject.toml` when no dependency manifest is present.

The control flow is straightforward: both scripts discover the workspace root with Git, enumerate recursive submodules, and then apply shared files to each repository. The root `agent-config` copy is treated as the source of truth for the shared agent guide and templates.

---

## API Reference

This repository is script-oriented rather than a library. The confirmed public entry points are:

- `scripts/apply_repo_standard.py` — standardizes the workspace by syncing shared files into the root repo and each Git submodule.
- `scripts/install_agent_config.py` — installs or updates `AGENTS.md` links from the shared `agent-config` copy into the root repo and submodules.

Both scripts expose a `--dry-run` flag and are intended to be run as standalone Python entry points.

---

## Contributing

- **[Report Issues](https://github.com/GeorgeKontsevik/agent-config/issues)**: Submit bugs found or log feature requests for the project.

- **[Submit Pull Requests](https://github.com/GeorgeKontsevik/agent-config/tree/main/CONTRIBUTING.md)**: To learn more about making a contribution to agent-config.

---

## Citation

No publication; infrastructure repo for the dissertation workspace. No saved experiment result belongs in this repo.

---