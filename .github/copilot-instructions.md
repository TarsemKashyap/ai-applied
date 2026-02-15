# Copilot instructions for this repository

Purpose
- Help AI coding agents get productive quickly in this repo by describing the current shape, developer flows, and where to look next.

Quick snapshot
- This repository currently contains only a minimal README at the project root. See [README.md](README.md) for the brief project title.

Immediate actions for an agent
- Read the project README first: [README.md](README.md).
- Run a workspace-wide search for top-level folders named `src`, `app`, `services`, `packages`, `backend`, or `frontend`. If none exist, prompt the human for the intended project files or scaffold location.
- Look for language/runtime indicators: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`. If none are present, ask the maintainer before making language-specific changes.

What to document here (only from discoverable evidence)
- Reference files that exist in the repo (don't assume frameworks). Currently: `README.md`.
- If you add new files or scaffolding (e.g., create `src/`), update this file with the new architecture summary and any commands you introduced.

Conventions & patterns (repository-specific guidance)
- Do not assume a package manager or build tool unless a manifest is present in the repo root.
- Prefer small, incremental changes to avoid introducing assumptions about project structure.

Integration points & checks before edits
- Before editing, check for any CI config (`.github/workflows/`), docker files, or manifest files to detect test/build steps. If none exist, notify the maintainer and propose a small reproducible change.

How to propose code & patches
- When creating new language-specific code, include a brief `README.md` or `docs/` entry describing how to run or test it.
- Show minimal runnable examples and the exact commands you expect the maintainer to run. Use OS-agnostic commands where possible.

When to ask the maintainer
- If the repository lacks language or build metadata, ask which language/runtime to use.
- If you need credentials, external API keys, or services, stop and request them — do not attempt to guess or embed secrets.

If you update this file
- Keep entries factual and limited to what is discoverable in the repo.
- Add examples of created files and commands (exact paths and commands).

Contact
- After making non-trivial changes, leave a short note in this file describing what you changed and why, and ask for human review.

-- End of instructions --
