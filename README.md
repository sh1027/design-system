# design-system

A shared visual design system for research, technical communication, and presentation materials. It defines reusable design assets independently of individual projects, applications, and AI agents.

## Contents

| Area | Description |
|---|---|
| [Color](color/README.md) | Color palettes, usage guidelines, and application adapters. |
| [Agent skills](skills/visual-design/SKILL.md) | Shared instructions for AI-assisted visual work. |

Only established design standards are included. Additional areas can be added as their requirements become clear.

## Structure

```text
design-system/
├── color/                 # Color definitions and usage guides
├── skills/                # Shared agent skills
├── scripts/               # Installation, generation, validation
├── tests/                 # Automated tests
└── design-system.json     # Design asset registry
```

## Use with AI agents

The `visual-design` skill is shared by Claude Code and Codex. It resolves design assets through the registry and applies them to appropriate visual tasks.

From a local checkout, with Python 3.10 or later:

```sh
python3 scripts/install.py --agent both --instructions
```

On Windows, use `py -3` instead of `python3` if needed. The `--instructions` flag adds a managed instruction block to the global agent configuration without replacing unrelated content. Omit the flag to install only the skill.

See [installation and verification](skills/visual-design/INSTALL.md) for supported environments, configuration paths, updates, and delegation.

## Validate

```sh
python3 scripts/validate.py
python3 scripts/generate.py --check
python3 -m unittest discover -s tests
```

The same checks run in GitHub Actions.
