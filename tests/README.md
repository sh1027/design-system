# Tests

The suite uses Python's standard-library `unittest` runner:

```sh
python3 -m unittest discover -s tests -v
```

| Scope | Tests | Observable behavior |
|---|---|---|
| Instruction updates | `InstructionTests` in `test_install.py` | Replacing the managed block, preserving surrounding text and line endings, handling malformed blocks |
| Palette rules | `test_palettes.py` | Theme mappings, category order, input validation, the Python API and simple/full swatches |
| CLI workflows | `test_generate.py` and `InstallTests` in `test_install.py` | Generating assets, selecting palettes, protecting files on failure, and copy/link installation |

Rule tests use small inputs and explicit expected values. CLI tests create temporary source repositories and agent homes through `support.py`; generated adapters are created during each workflow. Palette content in the working checkout is independent of these fixtures.

Assertions cover color values, mappings, public API results and file preservation. Guide checks cover usage notes. Deterministic generation and exact copying are checked by comparing file bytes.
