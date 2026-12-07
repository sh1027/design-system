"""Generation and installation contracts exercised through the public CLI."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from support import create_repository, sample_definition


class GenerateTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = create_repository(self.root)

    def run_script(self, script: str, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(self.root / "scripts" / script), *args],
                              capture_output=True, text=True, cwd=self.root)

    def generate(self) -> None:
        result = self.run_script("generate.py", "--write")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_json_definition_produces_a_usable_catalog_guide_and_adapters(self) -> None:
        self.generate()
        registry = json.loads((self.root / "design-system.json").read_text())
        self.assertEqual(registry["default_palette"], "sample")
        self.assertEqual(set(registry["palettes"]), {"sample"})
        guide = (self.root / registry["palettes"]["sample"]["guidelines"]).read_text()
        self.assertIn("Ink pairs with the gold fill for small text.", guide)
        scheme = ET.parse(self.source.parent / "office/sample.xml")
        exported = {element.tag.rsplit("}", 1)[-1]: element[0].attrib["val"] for element in scheme.getroot()}
        self.assertEqual(exported["dk1"], "202020")
        self.assertEqual(exported["lt1"], "FFFFFF")
        self.assertEqual([exported[slot] for slot in ("accent1", "accent2", "accent3")],
                         ["F8B400", "2F7DC1", "E2421F"])
        result = self.run_script("validate.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_regeneration_is_deterministic_and_check_preserves_stale_output(self) -> None:
        self.generate()
        generated = [path for path in self.source.parent.rglob("*") if path.is_file()]
        before = {path: path.read_bytes() for path in generated}
        self.generate()
        self.assertEqual({path: path.read_bytes() for path in generated}, before)
        css = self.source.parent / "web/sample.css"
        css.write_text("stale", encoding="utf-8")
        result = self.run_script("generate.py", "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(css.read_text(), "stale")

    def test_new_definition_is_discovered_and_the_selected_default_is_preserved(self) -> None:
        self.generate()
        second = self.root / "color/palettes/second/palette.json"
        second.parent.mkdir()
        second.write_text(json.dumps({**sample_definition(), "name": "second"}), encoding="utf-8")
        result = self.run_script("generate.py", "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        registry = json.loads((self.root / "design-system.json").read_text())
        self.assertEqual(set(registry["palettes"]), {"sample", "second"})
        self.assertEqual(registry["default_palette"], "sample")
        result = self.run_script("generate.py", "--write", "--default", "second")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads((self.root / "design-system.json").read_text())["default_palette"], "second")

    def test_invalid_source_leaves_existing_assets_untouched(self) -> None:
        self.generate()
        paths = [self.root / "design-system.json", *self.source.parent.rglob("*")]
        before = {path: path.read_bytes() for path in paths if path.is_file() and path != self.source}
        definition = sample_definition()
        definition["roles"]["text"] = "missing"
        self.source.write_text(json.dumps(definition), encoding="utf-8")
        result = self.run_script("generate.py", "--write")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual({path: path.read_bytes() for path in before}, before)


if __name__ == "__main__":
    unittest.main()
