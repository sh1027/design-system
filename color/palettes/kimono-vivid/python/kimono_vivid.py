"""Read exact Kimono Vivid colors without changing Matplotlib settings.

Keep this module in the package's ``python`` directory. The adjacent package
JSON is loaded on the first color request and cached for this Python process.
"""

from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
from typing import Any, Literal


__all__ = ["color", "series", "markers", "linestyles", "style_path"]


@lru_cache(maxsize=1)
def _palette() -> dict[str, Any]:
    path = Path(__file__).resolve().parents[1] / "kimono-vivid.json"
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if data["name"] != "kimono-vivid":
        raise ValueError(f"Expected a Kimono Vivid palette at {path}")
    return data


def color(token: str) -> str:
    """Return an exact sRGB HEX value, e.g. ``color("blue.500")``.

    Raises KeyError for an unknown token, so misspellings are not silently
    replaced by a different scientific color assignment.
    """
    return _palette()["tokens"][token]["hex"]


def series(kind: Literal["base", "lines_on_white"] = "base") -> tuple[str, ...]:
    """Return the six exact colors in canonical category order.

    ``base`` uses 500 tones for fills; ``lines_on_white`` uses 600 tones.
    Pair colors with the corresponding markers or line styles.
    """
    if kind not in ("base", "lines_on_white"):
        raise ValueError("kind must be 'base' or 'lines_on_white'")
    data = _palette()
    return tuple(data["tokens"][token]["hex"] for token in data["series"][kind])


def markers() -> tuple[str, ...]:
    """Return Matplotlib marker names in the same category order as series()."""
    return tuple(_palette()["series"]["markers"])


def linestyles() -> tuple[str, ...]:
    """Return Matplotlib line styles in the same category order as series()."""
    return tuple(_palette()["series"]["linestyles"])


def style_path() -> Path:
    """Return the style path for explicit use with ``plt.style.context``."""
    return Path(__file__).resolve().with_name("kimono-vivid.mplstyle")
