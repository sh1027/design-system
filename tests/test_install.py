"""Instruction updates and installation through the public CLI."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from support import ROOT, create_repository

sys.path.insert(0, str(ROOT / "scripts"))
from install import render_instructions

START = "<!-- design-system:visual-design:start -->"
END = "<!-- design-system:visual-design:end -->"
SNIPPET = f"{START}\nNew guidance\n{END}"


class InstructionTests(unittest.TestCase):
    def test_existing_block_is_updated_and_surrounding_text_is_preserved(self) -> None:
        for newline in ("\n", "\r\n"):
            with self.subTest(newline=repr(newline)):
                before = newline.join(["# Before", START, "Old guidance", END, "# After", "Keep this.", ""])
                expected = newline.join(["# Before", START, "New guidance", END, "# After", "Keep this.", ""])
                updated = render_instructions(before, SNIPPET)
                self.assertEqual(updated, expected)
                self.assertEqual(render_instructions(updated, SNIPPET), expected)

    def test_new_block_is_appended_to_existing_text(self) -> None:
        cases = [
            ("", SNIPPET + "\n"),
            ("# Existing\n", "# Existing\n\n" + SNIPPET + "\n"),
            ("# Existing\r\n", "# Existing\r\n\r\n" + SNIPPET.replace("\n", "\r\n") + "\r\n"),
        ]
        for existing, expected in cases:
            with self.subTest(existing=repr(existing)):
                self.assertEqual(render_instructions(existing, SNIPPET), expected)

    def test_incomplete_reversed_and_duplicate_blocks_are_rejected(self) -> None:
        for existing in (START, END + "\n" + START, SNIPPET + "\n" + SNIPPET):
            with self.subTest(existing=existing):
                with self.assertRaises(RuntimeError):
                    render_instructions(existing, SNIPPET)


class InstallTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.source = create_repository(self.root)
        self.home = Path(temp.name) / "home"

    def run_install(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(self.root / "scripts/install.py"),
                               "--home", str(self.home), *args], capture_output=True, text=True)

    def test_source_only_checkout_installs_both_agents_and_reinstall_is_stable(self) -> None:
        instructions = self.home / ".codex/AGENTS.override.md"
        instructions.parent.mkdir(parents=True)
        instructions.write_bytes(b"# Existing\r\nKeep this.\r\n")
        args = ("--agent", "both", "--instructions")
        result = self.run_install(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        first = instructions.read_bytes()
        self.assertTrue(first.startswith(b"# Existing\r\nKeep this.\r\n"))
        self.assertIn(b"Use the installed `visual-design` skill for visual deliverables.", first)
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())
        for skill in (self.home / ".claude/skills/visual-design", self.home / ".agents/skills/visual-design"):
            self.assertEqual((skill / "SKILL.md").read_bytes(), (self.root / "skills/visual-design/SKILL.md").read_bytes())
            refs = skill / "references"
            registry = json.loads((refs / "design-system.json").read_text())
            self.assertEqual(registry["default_palette"], "sample")
            entry = registry["palettes"]["sample"]
            for key in ("definition", "guidelines", "preview", "preview_full"):
                self.assertEqual((refs / entry[key]).read_bytes(), (self.root / entry[key]).read_bytes())
            self.assertTrue((refs / "color/palettes/sample/web/sample.css").is_file())
            self.assertTrue((refs / "color/ADAPTERS.md").is_file())
        result = self.run_install(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(instructions.read_bytes(), first)

    def test_unrelated_skill_is_preserved_and_neither_agent_is_updated(self) -> None:
        skill = self.home / ".agents/skills/visual-design"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("Existing unrelated skill", encoding="utf-8")
        result = self.run_install("--instructions")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unrelated skill", result.stderr)
        self.assertEqual((skill / "SKILL.md").read_text(), "Existing unrelated skill")
        self.assertFalse((self.home / ".claude").exists())

    @unittest.skipIf(os.name == "nt", "Symlink privileges vary on native Windows")
    def test_link_installation_can_be_replaced_with_a_portable_copy(self) -> None:
        result = self.run_install("--agent", "claude", "--mode", "link")
        self.assertEqual(result.returncode, 0, result.stderr)
        refs = self.home / ".claude/skills/visual-design/references"
        self.assertEqual((refs / "color").resolve(), (self.root / "color").resolve())
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())
        result = self.run_install("--agent", "claude", "--mode", "copy")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((refs / "color").is_symlink())
        self.assertEqual((refs / "color/palettes/sample/palette.json").read_bytes(), self.source.read_bytes())


if __name__ == "__main__":
    unittest.main()
