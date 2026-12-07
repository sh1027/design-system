#!/usr/bin/env python3
"""Install the shared visual-design Agent Skill without overwriting unrelated skills."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

from generate import expected_outputs, write_outputs

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/visual-design"
MARKER = ".design-system-managed.json"
OWNER = "design-system/visual-design"
START = "<!-- design-system:visual-design:start -->"
END = "<!-- design-system:visual-design:end -->"
INSTRUCTION_BLOCK = f"{START}\n## Visual design\n\nUse the installed `visual-design` skill for visual deliverables.\n{END}"


def locations(agent: str, home: Path, custom_home: bool) -> tuple[Path, Path]:
    if agent == "claude":
        config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude").expanduser() if not custom_home else home / ".claude"
        return config / "skills/visual-design", config / "CLAUDE.md"
    config = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser() if not custom_home else home / ".codex"
    instructions = config / "AGENTS.override.md"
    if not instructions.is_file():
        instructions = config / "AGENTS.md"
    return home / ".agents/skills/visual-design", instructions


def ensure_owned_or_missing(destination: Path) -> None:
    if destination.is_symlink():
        raise RuntimeError(f"Refusing to replace an existing symlink: {destination}")
    if not destination.exists():
        return
    marker = destination / MARKER
    try:
        owner = json.loads(marker.read_text(encoding="utf-8"))["managed_by"]
    except (OSError, ValueError, KeyError, TypeError):
        owner = None
    if owner != OWNER:
        raise RuntimeError(f"Refusing to overwrite an unrelated skill: {destination}")


def render_instructions(existing: str, snippet: str) -> str:
    """Preserve all text outside the managed block, including line endings."""
    newline = "\r\n" if "\r\n" in existing else "\n"
    block = snippet.strip().replace("\n", newline)
    starts, ends = existing.count(START), existing.count(END)
    if starts == ends == 0:
        if not existing:
            return block + newline
        separator = "" if existing.endswith(newline * 2) else newline if existing.endswith(newline) else newline * 2
        return existing + separator + block + newline
    if starts == ends == 1 and existing.index(START) < existing.index(END):
        return existing[:existing.index(START)] + block + existing[existing.index(END) + len(END):]
    raise RuntimeError("Malformed or duplicate visual-design instruction markers; resolve them manually.")


def install_skill(destination: Path, mode: str, reference_files: list[Path]) -> None:
    ensure_owned_or_missing(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".visual-design-stage-", dir=destination.parent) as temp:
        stage = Path(temp) / "new"
        refs = stage / "references"
        refs.mkdir(parents=True)
        shutil.copy2(SKILL / "SKILL.md", stage / "SKILL.md")
        if mode == "link":
            (refs / "design-system.json").symlink_to(ROOT / "design-system.json")
            (refs / "color").symlink_to(ROOT / "color", target_is_directory=True)
        else:
            for source in reference_files:
                target = refs / source.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
        (stage / MARKER).write_text(json.dumps({"managed_by": OWNER, "mode": mode}, indent=2) + "\n", encoding="utf-8")
        ensure_owned_or_missing(destination)
        old = Path(temp) / "old"
        if destination.exists():
            destination.rename(old)
        try:
            stage.rename(destination)
        except OSError:
            if old.exists():
                old.rename(destination)
            raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("both", "claude", "codex"), default="both")
    parser.add_argument("--mode", choices=("copy", "link"), default="copy")
    parser.add_argument("--instructions", action="store_true", help="opt into appending/updating the global instruction block")
    parser.add_argument("--home", type=Path, help="alternate home; ignore agent-specific config environment variables")
    args = parser.parse_args()
    home = (args.home or Path.home()).expanduser().resolve()
    agents = ("claude", "codex") if args.agent == "both" else (args.agent,)
    planned = []
    try:
        outputs = expected_outputs()
        # Check for collisions and malformed markers before modifying either agent.
        for agent in agents:
            destination, instructions = locations(agent, home, args.home is not None)
            ensure_owned_or_missing(destination)
            before = after = None
            if args.instructions:
                before = instructions.read_bytes().decode("utf-8") if instructions.exists() else ""
                after = render_instructions(before, INSTRUCTION_BLOCK)
            planned.append((agent, destination, instructions, before, after))
        write_outputs(outputs)
        references = sorted({*outputs, *(ROOT / "color").glob("*.md"),
                             *(ROOT / "color/palettes").glob("*/palette.json")})
        for agent, destination, instructions, before, after in planned:
            install_skill(destination, args.mode, references)
            print(f"{agent}: installed {destination} ({args.mode})")
            if after is not None:
                current = instructions.read_bytes().decode("utf-8") if instructions.exists() else ""
                if current != before:
                    raise RuntimeError(f"Instruction file changed during installation: {instructions}; retry after reviewing.")
                if before != after:
                    instructions.parent.mkdir(parents=True, exist_ok=True)
                    instructions.write_bytes(after.encode("utf-8"))
                print(f"{agent}: instruction block ready in {instructions}")
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Installation stopped: {error}\nReview any successful steps shown above before retrying.\n")
    print("Open new agent sessions and verify actual skill use. See skills/visual-design/INSTALL.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
