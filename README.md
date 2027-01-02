## LeetCode solutions

The goal for 2027 is to solve 100 hard problems.
Solved: 0.

Set up the virtual environment and install dependencies:
```bash
uv sync --locked --no-cache
```
- `--locked` - fail if `uv.lock` is not up to date with `pyproject.toml`, instead of updating it;
- `--no-cache` - avoid reading from or writing to the cache, using a temporary directory for the duration of the operation.

Run Ruff:
```bash
uv run --locked --no-cache ruff check --no-cache path/to/file
```
- `--no-cache` (uv) - use a temporary cache directory instead of the persistent one;
- `--no-cache` (ruff) - do not create the `.ruff_cache` directory.

Fix violations automatically:
```bash
uv run --locked --no-cache ruff check --no-cache --fix --unsafe-fixes path/to/file
```
- `--unsafe-fixes` - include fixes that may not retain the original intent of the code (use with caution).

Run mypy:
```bash
uv run --locked --no-cache python -B -m mypy --no-incremental --cache-dir /dev/null path/to/file
```
- `-B` - don't write `.pyc` files;
- `--no-incremental` - disable incremental mode, so mypy does not reuse cached results;
- `--cache-dir /dev/null` - do not write the mypy cache (on Windows use `nul`).
