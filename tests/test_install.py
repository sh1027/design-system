"""Installer tests use isolated homes; no real agent config is touched."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/install.py"


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name) / "home"
        self.home.mkdir()

    def run_install(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), "--home", str(self.home), *args], capture_output=True, text=True)

    def test_copy_both_and_idempotence(self):
        instructions = self.home / ".codex/AGENTS.override.md"
        instructions.parent.mkdir()
        instructions.write_bytes(b"# Existing\r\nKeep this.\r\n")
        args = ("--agent", "both", "--instructions")
        result = self.run_install(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        first = instructions.read_bytes()
        self.assertTrue(first.startswith(b"# Existing\r\nKeep this.\r\n"))
        self.assertEqual(first.count(b"design-system:visual-design:start"), 1)
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())
        for skill in (self.home / ".claude/skills/visual-design", self.home / ".agents/skills/visual-design"):
            self.assertTrue((skill / "SKILL.md").is_file())
            registry = json.loads((skill / "references/design-system.json").read_text())
            self.assertEqual(registry, json.loads((ROOT / "design-system.json").read_text()))
            for entry in registry["palettes"].values():
                for key in ("definition", "guidelines", "preview"):
                    installed = skill / "references" / entry[key]
                    self.assertEqual(installed.read_bytes(), (ROOT / entry[key]).read_bytes())
        result = self.run_install(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(instructions.read_bytes(), first)

    def test_refuse_unrelated_skill_before_writes(self):
        skill = self.home / ".agents/skills/visual-design"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("Existing unrelated skill")
        result = self.run_install("--instructions")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((skill / "SKILL.md").read_text(), "Existing unrelated skill")
        self.assertFalse((self.home / ".claude").exists())

    def test_malformed_instructions_stop(self):
        path = self.home / ".claude/CLAUDE.md"
        path.parent.mkdir()
        path.write_text("<!-- design-system:visual-design:start -->")
        result = self.run_install("--instructions")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.home / ".claude/skills").exists())

    @unittest.skipIf(os.name == "nt", "Symlink privileges vary on native Windows")
    def test_link_and_reinstall_copy(self):
        result = self.run_install("--agent", "claude", "--mode", "link")
        self.assertEqual(result.returncode, 0, result.stderr)
        refs = self.home / ".claude/skills/visual-design/references"
        self.assertEqual((refs / "color").resolve(), (ROOT / "color").resolve())
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())
        result = self.run_install("--agent", "claude", "--mode", "copy")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((refs / "color").is_symlink())
        self.assertTrue((ROOT / "color/palettes/wa-academic/wa-academic.json").is_file())


if __name__ == "__main__":
    unittest.main()
