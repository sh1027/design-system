# wa-academic 1.0.0 — Using the palette with AI tools

`wa-academic.json` is the canonical color definition for `wa-academic` and `WA-ACADEMIC.md` is the usage specification. Short AI instructions reference these two files instead of duplicating color lists elsewhere.

For repository-wide global installation, see the shared `skills/visual-design/INSTALL.md` (in the design-system repository). The following instructions apply to a standalone project-local setup.

## Recommended placement

Place the full palette package in the project's `design/wa-academic/` directory. It contains `wa-academic.json`, `WA-ACADEMIC.md`, `ai/`, and platform adapters. If you choose another location, update both paths in the instruction snippet.

## Codex

Append `ai/AGENTS.snippet.md` to the project's root `AGENTS.md`, preserving existing instructions. Codex reads project `AGENTS.md` instructions at startup; start a new session after updating them. If `AGENTS.override.md` exists at the same level, it takes precedence, so update the instruction file that is actually loaded. [1]

## Claude Code

Append `ai/CLAUDE.snippet.md` to the project's root `CLAUDE.md`, preserving existing instructions. Only the short reference instruction is loaded routinely; the Markdown and JSON are read for visual work. [2]

Support for directly reading `AGENTS.md` and its loading conditions may depend on the Claude Code version and existing `CLAUDE.md`. If Claude Code already reads a shared `AGENTS.md`, do not duplicate the palette instruction. [2]

To explicitly import the entire shared `AGENTS.md`, add this line to `CLAUDE.md` at the same level: [2]

```markdown
@AGENTS.md
```

In the actual `CLAUDE.md`, write the line outside a code block. Choose either this shared-import approach or the palette-specific `CLAUDE.snippet.md` approach.

## Initial verification

In a new session, ask:

> Read `design/wa-academic/WA-ACADEMIC.md` and `wa-academic.json`. Confirm the palette name, version, Accent 1/2, and Extended order from the files, then create an academic figure using this palette.

In Claude Code, use `/context all` and inspect Memory files to confirm that instruction files are loaded. Use the request above to verify that the actual palette is read. [2]

## Use in ordinary chats

If the AI cannot read project files directly, provide both `WA-ACADEMIC.md` and `wa-academic.json` in the conversation and explicitly request `wa-academic 1.0.0`. Saving this package does not automatically register it across services, projects, or future chats.

## Maintenance

Preserve the canonical HEX values, Extended order, and stable category colors. For an intentional palette revision, update the version, canonical definition, and adapters together. Before delivery, compare the actual values and their appearance on the intended backgrounds against the canonical definition.

## Official references

Reference date: 2026-11-26. Consult the current documentation when product behavior changes.

1. OpenAI, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
2. Anthropic, [How Claude remembers your project](https://code.claude.com/docs/en/memory)
