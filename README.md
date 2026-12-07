# design-system

Shared visual resources, guidance and tooling for research and technical communication across projects and agent environments.

## Contents

| Area | Contents |
|---|---|
| [Color](color/README.md) | Palettes, usage notes, previews and application adapters |
| [Agent skill](skills/visual-design/SKILL.md) | Instructions for visual tasks |
| [Installation](skills/visual-design/INSTALL.md) | Agent setup and updates |
| [Registry](design-system.json) | Resource paths and defaults |
| [Scripts](scripts/) | Generation, validation and installation |
| [Tests](tests/) | Test suite and testing approach |

Each area documents its resources and usage. Agents access them through the `visual-design` skill.

## Development

With Python 3.10+ in the repository root:

```sh
python3 scripts/generate.py --write
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

CI also checks that committed guides and previews match their sources.
