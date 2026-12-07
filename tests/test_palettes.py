"""Palette rules checked against small, independently specified expectations."""
from __future__ import annotations

from pathlib import Path
import sys
import types
import unittest
import xml.etree.ElementTree as ET

from support import ROOT, sample_definition

sys.path.insert(0, str(ROOT / "scripts"))
from generate import render_preview, render_python
from palettes import Palette


class PaletteTests(unittest.TestCase):
    def make_palette(self) -> Palette:
        return Palette(Path("sample/palette.json"), sample_definition())

    def test_default_theme_uses_text_and_background_roles_and_category_order(self) -> None:
        palette = self.make_palette()
        palette.validate()
        themes = palette.themes()
        self.assertEqual(themes["office"], {
            "dk1": "ink", "lt1": "paper", "dk2": "ink", "lt2": "paper",
            "accent1": "gold", "accent2": "blue", "accent3": "red",
            "accent4": "gold", "accent5": "blue", "accent6": "red",
            "hlink": "gold", "folHlink": "red",
        })
        self.assertEqual(themes["google_slides"], {
            "DARK1": "ink", "LIGHT1": "paper", "DARK2": "ink", "LIGHT2": "paper",
            "ACCENT1": "gold", "ACCENT2": "blue", "ACCENT3": "red",
            "ACCENT4": "gold", "ACCENT5": "blue", "ACCENT6": "red",
            "HYPERLINK": "gold", "FOLLOWED_HYPERLINK": "red",
        })

    def test_explicit_mappings_override_the_defaults_for_each_platform(self) -> None:
        palette = self.make_palette()
        palette.data["platform_themes"] = {
            "office": {"dk2": "red", "accent1": "blue"},
            "google_slides": {"ACCENT1": "gold"},
        }
        palette.validate()
        themes = palette.themes()
        self.assertEqual(themes["office"]["dk2"], "red")
        self.assertEqual(themes["office"]["accent1"], "blue")
        self.assertEqual(themes["google_slides"]["DARK2"], "red")
        self.assertEqual(themes["google_slides"]["ACCENT1"], "gold")

    def test_invalid_references_rgb_and_css_name_collisions_are_rejected(self) -> None:
        tokens = sample_definition()["tokens"]
        cases = [
            ("reference", "roles", {"background": "paper", "text": "missing"}),
            ("rgb", "tokens", {**tokens, "gold": {"hex": "#F8B400", "rgb": [0, 0, 0]}}),
            ("css_name", "tokens", {**tokens, "blue.alt": {"hex": "#2F7DC1"}, "blue_alt": {"hex": "#2F7DC1"}}),
        ]
        for invalid, key, value in cases:
            with self.subTest(invalid=invalid):
                palette = self.make_palette()
                palette.validate()
                palette.data[key] = value
                with self.assertRaises(ValueError):
                    palette.validate()

    def test_python_adapter_preserves_named_series_and_category_styles(self) -> None:
        palette = self.make_palette()
        palette.data["roles"]["gold"] = "gold"
        palette.data["series"] = {
            "base": ["gold", "blue", "red"], "lines_on_white": ["red", "gold", "blue"],
            "markers": ["s", "o", "^"], "linestyles": ["--", "-", ":"],
        }
        palette.validate()
        module = types.ModuleType("sample")
        exec(compile(render_python(palette), "sample.py", "exec"), module.__dict__)
        self.assertEqual(module.series(), ("#F8B400", "#2F7DC1", "#E2421F"))
        self.assertEqual(module.series(kind="lines_on_white"), ("#E2421F", "#F8B400", "#2F7DC1"))
        self.assertEqual(module.plot_style(1), {"color": "#2F7DC1", "marker": "o", "linestyle": "-"})
        with self.assertRaises(IndexError):
            module.plot_style(3)


class SwatchTests(unittest.TestCase):
    def make_palette(self) -> Palette:
        data = sample_definition()
        data["tokens"].update({
            "blue.pale": {"hex": "#CDE0F5"}, "blue.deep": {"hex": "#003A69"},
            "red.pale": {"hex": "#FDD1D3"}, "red.deep": {"hex": "#932A3C"},
        })
        data["groups"] = {"neutrals": [{"token": "paper"}, {"token": "ink"}]}
        data["families"] = {
            "blue": {"label": "Blue", "base": "blue", "tones": ["blue.pale", "blue", "blue.deep"]},
            "red": {"label": "Red", "base": "red", "tones": ["red.pale", "red", "red.deep"]},
        }
        data["family_order"] = ["red", "blue"]
        data["tone_levels"] = [100, 500, 900]
        palette = Palette(Path("sample/palette.json"), data)
        palette.validate()
        return palette

    def test_simple_swatch_contains_only_the_ordered_base_colors(self) -> None:
        svg = ET.fromstring(render_preview(self.make_palette()))
        colors = [(element.attrib["data-token"], element.attrib["fill"])
                  for element in svg.findall(".//{*}rect") if "data-token" in element.attrib]
        self.assertEqual(colors, [("gold", "#F8B400"), ("blue", "#2F7DC1"), ("red", "#E2421F")])

    def test_full_swatch_keeps_all_tokens_and_one_row_per_family(self) -> None:
        palette = self.make_palette()
        svg = ET.fromstring(render_preview(palette, full=True))
        family_rows = [group for group in svg.findall(".//{*}g") if "data-family" in group.attrib]
        self.assertEqual([group.attrib["data-family"] for group in family_rows], ["red", "blue"])
        expected = [
            [("red.pale", "#FDD1D3"), ("red", "#E2421F"), ("red.deep", "#932A3C")],
            [("blue.pale", "#CDE0F5"), ("blue", "#2F7DC1"), ("blue.deep", "#003A69")],
        ]
        for group, colors in zip(family_rows, expected):
            with self.subTest(family=group.attrib["data-family"]):
                rectangles = group.findall("{*}rect")
                self.assertEqual([(item.attrib["data-token"], item.attrib["fill"]) for item in rectangles], colors)
                self.assertEqual(len({item.attrib["y"] for item in rectangles}), 1)
        all_colors = [(item.attrib["data-token"], item.attrib["fill"])
                      for item in svg.findall(".//{*}rect") if "data-token" in item.attrib]
        self.assertEqual(len(all_colors), len(palette.tokens))
        self.assertEqual(dict(all_colors), palette.tokens)


if __name__ == "__main__":
    unittest.main()
