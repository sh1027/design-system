# Installation

With Python 3.10+ in the repository root:

```sh
python3 scripts/install.py --agent both --instructions
```

The installer generates adapters and installs the skill and references. Rerun after source updates, then open a new agent session. On Windows, use `py -3` for Python.

| Option | Effect |
|---|---|
| `--agent both\|claude\|codex` | Select agents; default: `both` |
| `--instructions` | Update the managed section in global instructions, preserving surrounding text |
| `--mode copy` | Install a portable snapshot; default |
| `--mode link` | Link references to a stable checkout; regenerate after palette edits and reinstall after skill edits |
| `--home <path>` | Use an alternate home for isolated setups |

## Locations

| Agent | Skill | Global instructions |
|---|---|---|
| Claude Code | `~/.claude/skills/visual-design/` | `~/.claude/CLAUDE.md` |
| Codex | `~/.agents/skills/visual-design/` | `~/.codex/AGENTS.md` |

`CLAUDE_CONFIG_DIR` and `CODEX_HOME` override configuration directories; the Codex skill path stays in `~/.agents/skills/`. An existing `AGENTS.override.md` takes precedence over `AGENTS.md`. `--home` resolves paths independently of those environment variables.

A remote worker needs its own installation or the selected palette JSON.

Verify installation in a new session by requesting a visual and checking its palette against the registry.
