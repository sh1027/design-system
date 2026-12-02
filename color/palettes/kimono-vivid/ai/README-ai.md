# Kimono Vivid 1.0.0 - Using the palette with AI tools

[kimono-vivid.json](../kimono-vivid.json) is the canonical color definition and
[KIMONO-VIVID.md](../KIMONO-VIVID.md) is the usage specification. The instruction
snippets reference these files so the palette values remain in one place.

For the shared design-system installation, see
[the visual-design installation guide](../../../../skills/visual-design/INSTALL.md).
Select this palette by requesting **kimono-vivid** for the task. The following
setup is an **optional project-local choice** when a project should use Kimono
Vivid as its default for original visuals.

## Recommended placement

Copy the full package to the project's `design/kimono-vivid/` directory,
preserving the JSON, usage specification and adapter subdirectories. Update
both source paths in the snippets if you choose another location.

## Codex

Append [AGENTS.snippet.md](AGENTS.snippet.md) to the project's root `AGENTS.md`,
preserving existing instructions. If an `AGENTS.override.md` is present at that
level, edit the instruction file that Codex actually loads. Start a new session
after changing project guidance. [1]

## Claude Code

Append [CLAUDE.snippet.md](CLAUDE.snippet.md) to the project's root `CLAUDE.md`,
preserving existing instructions. The two supplied snippets are identical.
If the project already shares its palette instruction through an `AGENTS.md`
that Claude loads, keep one shared instruction instead of adding a duplicate. [2]

For a project that explicitly imports its shared instructions, place this line
in `CLAUDE.md` alongside `AGENTS.md`: [2]

```markdown
@AGENTS.md
```

Write the import outside a code block in the actual instruction file. Choose
either the shared import or the palette-specific snippet. If another palette
block already defines the project's default, revise that block to reflect the
chosen palette rather than keeping conflicting defaults.

## Initial verification

In a new session, ask:

> Read `design/kimono-vivid/KIMONO-VIVID.md` and `design/kimono-vivid/kimono-vivid.json`. Confirm the palette name, version, Accent 1/2 and Extended order from those files, then use Kimono Vivid for this figure.

The response should identify Blue and Red as the main accents, followed by
Yellow green, Gold, Purple and Coral. Verify that the AI resolves exact HEX
values from the JSON and follows the documented tone and non-color cue rules.

## Use in ordinary chats

If the AI cannot access project files, provide both the usage specification and
the JSON in the conversation, and explicitly request **kimono-vivid 1.0.0**.
The package becomes available to a tool through those files or the shared
installation; merely saving it does not register it across services or chats.

## Official references

References reviewed on 2026-12-02.

1. OpenAI, [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
2. Anthropic, [How Claude remembers your project](https://code.claude.com/docs/en/memory).
