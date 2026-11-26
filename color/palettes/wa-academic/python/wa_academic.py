"""Read wa-academic 1.0.0 from the adjacent canonical JSON.

Keep this module at ``python/wa_academic.py`` inside the complete palette folder.
Importing it changes no global plotting settings and requires only the Python
standard library. Colors are exact encoded sRGB HEX strings.
"""

from __future__ import annotations

import json
from pathlib import Path
from types import MappingProxyType
from typing import Any, Mapping


_DEFINITION_PATH = Path(__file__).resolve().parents[1] / "wa-academic.json"
_DEFINITION: dict[str, Any] = json.loads(_DEFINITION_PATH.read_text(encoding="utf-8"))
NAME: str = _DEFINITION["name"]
VERSION: str = _DEFINITION["version"]
if (NAME, VERSION) != ("wa-academic", "1.0.0"):
    raise ValueError("This adapter expects the canonical wa-academic 1.0.0 definition.")

TOKENS: Mapping[str, str] = MappingProxyType(
    {token: entry["hex"] for token, entry in _DEFINITION["tokens"].items()}
)
NEUTRALS: tuple[str, ...] = tuple(TOKENS[item["token"]] for item in _DEFINITION["groups"]["neutrals"])
NEAR_NEUTRALS: tuple[str, ...] = tuple(TOKENS[item["token"]] for item in _DEFINITION["groups"]["near_neutrals"])
ACCENT_1: str = TOKENS[_DEFINITION["groups"]["accent_1"]["token"]]
ACCENT_2: str = TOKENS[_DEFINITION["groups"]["accent_2"]["token"]]
EXTENDED: tuple[str, ...] = tuple(TOKENS[item["token"]] for item in _DEFINITION["groups"]["extended"])
_PRESET_NAMES = ("default", "recommended_three", "recommended_four_with_control")


def color(token: str) -> str:
    """Resolve one exact token, for example ``blue.500`` or ``neutral.900``.

    An unknown token raises KeyError; it never falls back to a similar color.
    """
    return TOKENS[token]


def series(preset: str = "default") -> tuple[str, ...]:
    """Return the ordered HEX tuple for a documented categorical preset.

    ``default`` has all eight chromatic bases. ``recommended_three`` has Blue,
    Red and Gold. ``recommended_four_with_control`` adds Ink to those three.
    These are color assignments, not a guarantee of visual discrimination.
    """
    if preset not in _PRESET_NAMES:
        raise ValueError(f"Unknown preset {preset!r}; choose from {_PRESET_NAMES}.")
    return tuple(TOKENS[token] for token in _DEFINITION["series"][preset])


def plot_style(index: int, preset: str = "default") -> dict[str, str]:
    """Return color, marker and line style for one Matplotlib series.

    The index is zero based. More series than the preset supports raise an
    error rather than silently reusing colors. Direct labeling is still useful.
    """
    values = series(preset)
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < len(values):
        raise IndexError(f"Series index must be an integer in [0, {len(values) - 1}].")
    return {
        "color": values[index],
        "marker": _DEFINITION["series"]["matplotlib_markers"][index],
        "linestyle": _DEFINITION["series"]["matplotlib_linestyles"][index],
    }


CATEGORICAL: tuple[str, ...] = series()
THREE: tuple[str, ...] = series("recommended_three")
FOUR_WITH_CONTROL: tuple[str, ...] = series("recommended_four_with_control")

__all__ = [
    "NAME", "VERSION", "TOKENS", "NEUTRALS", "NEAR_NEUTRALS", "ACCENT_1", "ACCENT_2",
    "EXTENDED", "CATEGORICAL", "THREE", "FOUR_WITH_CONTROL", "color", "series", "plot_style",
]
