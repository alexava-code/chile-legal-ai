# Lab 01 — Local environment diagnostics

**Duration:** 45–60 minutes. **Status:** pending learner execution.

## Objective
Distinguish the host macOS shell from a Linux container and inventory development tools.

```bash
uname -m
uname -s
pwd
python3 --version
git --version
brew --version
docker --version
ollama --version
df -h /
```

- `uname -m`: CPU architecture; Apple Silicon normally reports `arm64`.
- `uname -s`: OS; macOS reports `Darwin`, a Linux container normally reports `Linux`.
- `pwd`: current directory. `ls -la` lists files and permissions; do not publish raw output containing personal paths.
- Version commands check executable availability, not whether background services are running.
- `df -h /`: filesystem capacity and available space.

## Exercise
Run each command in macOS Terminal. Record sanitized versions, OS, architecture, free disk and any missing tools. Do not install anything yet. Explain host vs container, shell vs Python interpreter, and Git vs GitHub in your own words.

## Acceptance criteria
- [ ] Confirm host OS and architecture.
- [ ] Inventory installed tools and missing commands.
- [ ] Explain each command and its output.
- [ ] Save sanitized notes using the learning-log template.

## Alternatives
Use Terminal or VS Code integrated terminal; both run shells. Local development avoids cloud spend; cloud environments are useful for reproducibility and availability later.

## Common errors
`command not found` may mean a missing installation or PATH configuration. A Linux hostname or container ID does not identify your Mac hardware.
