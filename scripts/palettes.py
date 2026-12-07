"""Load palette JSON and resolve application adapter settings."""
from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CUE_KEYS = {"markers", "linestyles", "matplotlib_markers", "matplotlib_linestyles"}
OFFICE_SLOTS = ("dk1", "lt1", "dk2", "lt2", *(f"accent{i}" for i in range(1, 7)), "hlink", "folHlink")
SLIDES_SLOTS = ("DARK1", "LIGHT1", "DARK2", "LIGHT2", *(f"ACCENT{i}" for i in range(1, 7)), "HYPERLINK", "FOLLOWED_HYPERLINK")


def identifier(value: str) -> str:
    """Convert a token or role name to its CSS identifier."""
    return value.replace(".", "-").replace("_", "-")


@dataclass(frozen=True)
class Palette:
    """One canonical definition; colors remain exact encoded 8-bit sRGB HEX."""

    source: Path
    data: dict[str, Any]

    @classmethod
    def load(cls, source: Path) -> Palette:
        data = json.loads(source.read_text(encoding="utf-8"))
        palette = cls(source, data)
        palette.validate()
        return palette

    @property
    def name(self) -> str:
        return self.data["name"]

    @property
    def tokens(self) -> dict[str, str]:
        return {key: entry["hex"] for key, entry in self.data["tokens"].items()}

    @property
    def presets(self) -> dict[str, list[str]]:
        presets = {key: value for key, value in self.data["series"].items()
                   if isinstance(value, list) and key not in CUE_KEYS}
        if "default" not in presets:
            presets = {"default": presets["base"], **presets}
        return presets

    @property
    def roles(self) -> dict[str, str]:
        roles = self.data["roles"]
        return {"plot_background": roles["background"], "axes": roles["text"], **roles}

    @property
    def aliases(self) -> dict[str, str]:
        aliases = dict(self.roles)
        groups = self.data.get("groups", {})
        for key in ("accent_1", "accent_2"):
            if key in groups:
                aliases[key] = groups[key]["token"]
        aliases.update({f"extended-{item['order']:02}": item["token"] for item in groups.get("extended", [])})
        aliases.update({f"series-{i:02}": token for i, token in enumerate(self.presets["default"], 1)})
        return {alias: token for alias, token in aliases.items() if identifier(alias) != identifier(token)}

    def cues(self, kind: str) -> list[str]:
        """Return marker or line-style assignments in category order."""
        series = self.data["series"]
        count = len(self.presets["default"])
        return series.get(kind, series.get(f"matplotlib_{kind}", ["o" if kind == "markers" else "-"] * count))

    def themes(self) -> dict[str, dict[str, str]]:
        """Resolve Office/Slides slots; explicit JSON mappings override defaults."""
        roles, series = self.roles, self.presets["default"]
        office = {
            "dk1": roles["text"], "lt1": roles["background"],
            "dk2": roles.get("secondary_text", roles["text"]),
            "lt2": roles.get("warm_background", roles.get("panel", roles["background"])),
            **{f"accent{i + 1}": series[i % len(series)] for i in range(6)},
            "hlink": roles.get("link", series[0]),
            "folHlink": roles.get("visited_link", series[-1]),
        }
        platforms = self.data.get("platform_themes", {})
        office.update(platforms.get("office", {}))
        slides = dict(zip(SLIDES_SLOTS, (office[slot] for slot in OFFICE_SLOTS)))
        slides.update(platforms.get("google_slides", {}))
        return {"office": office, "google_slides": slides}

    def validate(self) -> None:
        """Check input references and adapter-compatible formats."""
        data = self.data
        if not isinstance(data, dict):
            raise ValueError(f"Expected a palette object: {self.source}")
        if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", data.get("name", "")):
            raise ValueError(f"Invalid palette name: {self.source}")
        if self.source.name != "palette.json" or self.source.parent.name != self.name:
            raise ValueError(f"Expected palettes/{self.name}/palette.json")
        if not isinstance(data.get("version"), str) or not data["version"].strip():
            raise ValueError(f"Missing version: {self.name}")
        if data.get("color_space", "sRGB") != "sRGB" or data.get("channel_depth", 8) != 8:
            raise ValueError(f"Expected 8-bit sRGB: {self.name}")
        if not isinstance(data.get("tokens"), dict) or not data["tokens"]:
            raise ValueError(f"Missing tokens: {self.name}")
        for token, entry in data["tokens"].items():
            if not re.fullmatch(r"[a-z][a-z0-9]*(?:[._-][a-z0-9]+)*", token):
                raise ValueError(f"Invalid token: {token}")
            if not isinstance(entry, dict) or not re.fullmatch(r"#[0-9A-F]{6}", entry.get("hex", "")):
                raise ValueError(f"Expected uppercase #RRGGBB: {token}")
            rgb = [int(entry["hex"][i:i + 2], 16) for i in (1, 3, 5)]
            if "rgb" in entry and entry["rgb"] != rgb:
                raise ValueError(f"HEX/RGB mismatch: {token}")
        roles, series = data.get("roles", {}), data.get("series", {})
        if not all(key in roles for key in ("background", "text")):
            raise ValueError(f"roles.background and roles.text are required: {self.name}")
        if not isinstance(series, dict) or not ("default" in series or "base" in series):
            raise ValueError(f"series.default (or legacy series.base) is required: {self.name}")
        if not isinstance(series.get("default", series.get("base")), list):
            raise ValueError(f"Expected an ordered series list: {self.name}")
        references = list(roles.values())
        for preset, values in self.presets.items():
            if not values or not all(isinstance(value, str) for value in values):
                raise ValueError(f"Invalid series: {preset}")
            references.extend(values)
        for key in CUE_KEYS:
            if key in series and (not isinstance(series[key], list)
                                  or len(series[key]) < max(map(len, self.presets.values()))
                                  or not all(isinstance(value, str) for value in series[key])):
                raise ValueError(f"Invalid or too few series cues: {key}")
        groups = data.get("groups", {})
        for group in groups.values():
            items = group if isinstance(group, list) else [group]
            references.extend(item["token"] for item in items)
        for family in data.get("families", {}).values():
            references.extend([family["base"], *family["tones"]])
        for theme, slots in zip(("office", "google_slides"), (OFFICE_SLOTS, SLIDES_SLOTS)):
            mapping = data.get("platform_themes", {}).get(theme, {})
            if set(mapping) - set(slots):
                raise ValueError(f"Unknown {theme} slot: {self.name}")
            references.extend(mapping.values())
        for fill, note in data.get("text_on_base_fill", {}).items():
            references.extend([fill, note["text_token"]])
        for pair in data.get("design_intent", {}).get("decorative_pairs", []):
            references.extend(pair)
        for token in references:
            if token not in self.tokens:
                raise ValueError(f"Unknown token reference: {token}")
        prefix = data.get("css_prefix", self.name)
        if not re.fullmatch(r"[a-z][a-z0-9-]*", prefix):
            raise ValueError(f"Invalid CSS prefix: {prefix}")
        identifiers: dict[str, str] = {}
        for key in (*self.tokens, *self.aliases):
            css_key = identifier(key)
            if css_key in identifiers:
                raise ValueError(f"Colliding CSS names: {identifiers[css_key]}, {key}")
            identifiers[css_key] = key
        for key in ("usage_rules", "usage_notes"):
            if key in data and (not isinstance(data[key], list)
                                or not all(isinstance(note, str) for note in data[key])):
                raise ValueError(f"Expected a list of notes: {key}")


def discover_palettes(root: Path = ROOT) -> list[Palette]:
    """Discover canonical definitions at palettes/<name>/palette.json."""
    sources = sorted((root / "color/palettes").glob("*/palette.json"))
    if not sources:
        raise ValueError("No canonical palette JSON found")
    for source in sources:
        if not source.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"Palette source escapes the repository: {source}")
    return [Palette.load(source) for source in sources]
