# Global installation

The shared `SKILL.md` is authored once here. `scripts/install.py` installs it with a complete reference tree under the target skill directory. It does not run agents, send data, or modify a remote repository.

## Common commands

```sh
python3 scripts/install.py --agent both --instructions
python3 scripts/install.py --agent claude --mode link --instructions
python3 scripts/install.py --agent codex --instructions
python3 scripts/install.py --help
```

For PowerShell, use `py -3` in place of `python3`. Install inside WSL separately from native Windows if both run agents. Install on a remote worker separately or provide it with the selected palette references.

- Default `--mode copy`: safe, portable snapshot of the color folder and registry; rerun after each `git pull`. The checkout remains the source of truth. Do not hand-edit installed copies.
- `--mode link`: link the registry and color directory to the checkout. Requires OS symlink support/permissions and a stable checkout path. Reinstall after edits to the SKILL.md itself. If the checkout moves, reinstall.
- `--instructions`: append or update only the delimited visual-design block in the active global instruction file. This is opt-in. Existing unrelated instructions are kept. Inspect conflicts manually. If you use a nonstandard global instruction or already import a common instructions file, omit the flag and manually add the [short instruction](GLOBAL-INSTRUCTIONS.md) to that file.

Default locations:

| Agent | Installed skill | Global instructions (with flag) |
|---|---|---|
| Claude Code | `~/.claude/skills/visual-design/` | `~/.claude/CLAUDE.md` |
| Codex | `~/.agents/skills/visual-design/` | `~/.codex/AGENTS.md` |

The installer honors `CLAUDE_CONFIG_DIR` and `CODEX_HOME` for their respective config directories. The Codex skill remains in `~/.agents/skills/`. An existing global `AGENTS.override.md` is selected in preference to `AGENTS.md`. `--home` overrides the home directory and ignores config-directory environment variables; useful for testing or explicit alternate homes. Review any custom client settings and project-level overrides.

## Conductor and worker handoff

In Conductor's existing configuration, keep a short instruction such as:

> When delegating a report, chart, diagram, research figure, or slide task, require the worker to use the `visual-design` skill and the registry's selected palette. Pass the palette version and accessible reference paths, and tell the worker to verify them. If a worker cannot access the installed references, supply the exact JSON and usage specification. Preserve scientific colormaps and explicit project/publisher requirements.

Do not duplicate color definitions in Conductor, Reporter, or Codex instructions. Use the same design system across research projects; project-specific overrides should only choose another palette or define local semantic mappings.

## Verify after install

1. Restart/open a new Claude Code and Codex session. Check the skill is visible (`/visual-design` in Claude Code or `$visual-design` in Codex, where supported).
2. In each, without mentioning the palette, request a three-method comparison plot. Confirm Blue, Red, Gold, correct HEX values, and different markers/line styles.
3. Request an HTML progress report; confirm neutral surfaces, readable text, purposeful accents and status labels. Inspect the rendered artifacts.
4. Delegate an example through Conductor to a worker, and check the worker's own read of the selected references and actual output. Do not assume discovery, global instructions, or delegation guarantees compliance.

Official references: [OpenAI CLI skill locations](https://developers.openai.com/api/reference/cli), [Codex AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md), [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude Code memory](https://code.claude.com/docs/en/memory).
