# Agent Config

Shared agent instructions for the dissertation project repositories.

Use `scripts/install_agent_config.py` from the super-project root to install
`AGENTS.md` into the root repository and each initialized submodule as a symlink
to this repository's canonical `AGENTS.md`.

Project-specific notes should live in normal project documentation unless they
must apply to every agent invocation. If a project needs temporary local notes,
keep them outside `AGENTS.md` and link them from the shared guide only after they
are stable across projects.
