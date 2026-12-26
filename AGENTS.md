# reprokit

Use `uv sync --locked`, `uv run pytest`, and `uv run ruff check`.

Python: use this repository's own `.venv`, never the system Python (it lacks `copier` and `ruff`, and its package versions are not the locked ones).
`uv` may not be on the PATH in agent sessions; then call `.venv\Scripts\python.exe -m pytest` and
`.venv\Scripts\ruff.exe check` directly. Run targeted tests while iterating (the template tests render the project
many times and take a few minutes); CI runs the full suite on Linux and Windows.

Schemas are versioned. Change a schema only with a version bump and a test.

## Git and releases

- Work on a `claude/<task>` (or similar) branch and open a pull request with `gh`; wait for CI on both platforms.
- Pushing a task branch for a pull request is fine. Merging, tagging, publishing and pushing `main` need the owner's
  explicit approval in the conversation; one approval covers the one action it names.
- Stage explicit paths, never `git add -A` or `git add .`.
- A release is a commit that bumps `pyproject.toml`, `src/reprokit/__init__.py`, `uv.lock`, the template's default
  `reprokit_requirement` in `copier.yml` and the CHANGELOG, then an annotated `vX.Y.Z` tag on the merge commit after
  the pull request merges. The template's study baseline (`tests/fixtures/study_baseline.json`) changes whenever a
  rendered file does.