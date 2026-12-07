"""Small source fixtures shared by the CLI integration tests."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def sample_definition() -> dict[str, Any]:
    return {
        "name": "sample", "version": "1.0.0",
        "tokens": {
            "paper": {"hex": "#FFFFFF"}, "ink": {"hex": "#202020"},
            "gold": {"hex": "#F8B400"}, "blue": {"hex": "#2F7DC1"},
            "red": {"hex": "#E2421F"},
        },
        "roles": {"background": "paper", "text": "ink"},
        "series": {"default": ["gold", "blue", "red"]},
        "usage_notes": ["Ink pairs with the gold fill for small text."],
        "text_on_base_fill": {"gold": {"text_token": "ink"}},
    }


def create_repository(root: Path) -> Path:
    """Create source files and settings for a repository with no generated assets."""
    for directory in ("scripts", "skills"):
        shutil.copytree(ROOT / directory, root / directory,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    source = root / "color/palettes/sample/palette.json"
    source.parent.mkdir(parents=True)
    shutil.copy2(ROOT / "color/ADAPTERS.md", root / "color/ADAPTERS.md")
    source.write_text(json.dumps(sample_definition()), encoding="utf-8")
    settings = {"schema_version": 1, "name": "design-system", "default_palette": "sample", "palettes": {}}
    (root / "design-system.json").write_text(json.dumps(settings), encoding="utf-8")
    return source
