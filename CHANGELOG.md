# Changelog

All notable changes to this project are documented here. Format follows Keep a Changelog; versions follow SemVer.

## [Unreleased]

## [0.5.1] - 2026-12-26

- Fix: the generated `secrets` job checked out one commit, so on a pull request gitleaks could not find the PR
  commit's parent ("unknown revision") and the job failed; push runs passed. The job now checks out the full
  history (`fetch-depth: 0`, as the `checks` job already did). Found in the first pull-request runs of generated
  repos on the v0.5.0 workflow; confirmed fixed on one of them.
- The template's default `reprokit_requirement` pins the v0.5.1 tag.

## [0.5.0] - 2026-12-25

- Fix: an unclosed code fence in `synthesis.md` made `validate` skip every citation after it and still pass. It is
  now a problem naming the line where the fence opens.
- Fix: a problem with no location printed `path: : message`; it now prints `path: message`.
- New: `reprokit --version`.
- Template: the generated `AGENTS.md` has a "Git and approvals" section (task branch, explicit-path staging, push,
  merge, tag and publish only with the owner's approval; no pull request required for every change), `protocol.md`
  has an "Agent git rules" slot to override it, and the project gets `CLAUDE.md` and `GEMINI.md` pointing at
  `AGENTS.md`.
- Template: the repository root is now the Copier source (`copier.yml` moved there with `_subdirectory: template`)
  and projects record `.copier-answers.yml`, so `copier update` works for projects made from this release on.
  Use `copier copy gh:AaronScherf/reprokit <dir>` (or `--vcs-ref HEAD .` from a local clone); the old
  `copier copy template <dir>` no longer asks any questions.
- Template: `copyright_year` is a required four-digit answer instead of a hard-coded "2026" default.
- Docs: AI costs are recorded in each extraction record's `cost.usd` (the generated rules wrongly pointed to
  `compute.yaml`, which describes the machine); README lists every command.
- CI (template and this repository): `actions/checkout` v7.0.1 and `astral-sh/setup-uv` v10.4.2, both Node 24
  (the earlier pins ran on Node 20, which GitHub is removing), still pinned to full commit SHAs. checkout v7 only
  changes `pull_request_target` and `workflow_run` runs, which this CI does not use.
- The template's default `reprokit_requirement` pins the v0.5.0 tag.

- CI hardening: the template's generated `ci.yml` and this repository's own `ci.yml` pin every action to a full
  commit SHA (with the tag as a comment) and set `permissions: contents: read` (the generated secret-scan job
  also gets `pull-requests: read`, which the scan uses to list a pull request's commits), so a moved or hijacked
  tag cannot run in generated projects. Pinned: `actions/checkout` v4, `astral-sh/setup-uv` v5 (template) and v6 (this
  repository), `gitleaks/gitleaks-action` v3 (Node 24 runtime; v2 runs on Node 20, which GitHub is retiring, and has
  the same inputs and behaviour). Projects generated earlier keep their old workflow until re-rendered.

## [0.4.0] - 2026-11-07

- The template's default `reprokit_requirement` now pins the v0.4.0 tag (needed by generated evidence repos).
- New `evidence` project kind: a source manifest (`evidence/manifest.yaml`), `[@id]` citation markers in `synthesis.md`
  checked against it, and an optional `screening_pipeline` tier with an extraction schema, per-source extraction
  records and `compute.yaml`/`agents.yaml`. See `docs/evidence-kind.md`.
- `reprokit validate` for evidence repos: manifest and type rules, `descriptor` and `extraction` pointer checks,
  claim citations (malformed markers reported; code spans and fences ignored), extraction records (text caps, no
  records for unknown sources, no non-`.yaml` files), stale-record warnings (source hash, or the schema's optional
  `extractor` / `prompt_version`), and blocks on committed source documents (PDF, EPUB, DOC/DOCX, RTF, ODT, DjVu,
  MOBI, AZW3, PS, XPS), an un-ignored `cache/` and `.gitignore` negations that could re-include it.
- `reprokit evidence-run` combines extraction records (`--only`/`--exclude` with a sensitivity delta, empty values
  rejected; results rounded to 6 places; LF output; never calls AI).
- `reprokit verify-sources` checks DOIs and OpenAlex ids online (only doi.org and api.openalex.org). Invalid OpenAlex
  ids are reported without a request, failures name every identifier tried, an unresolved primary id behind a
  resolved `also` id is a warning, and each run that loads the manifest ends with `checked N sources (S skipped: <schemes>)`.
- `reprokit migrate-review` converts a `literature_review.md` into a manifest, dropping abstracts. Entries start as
  `candidate` (a review lists search hits, not screening decisions); `--status included` opts in for a screened list.
  Only real paper blocks are read, quoted and `<autolink>` URLs are cleaned, and ids are ASCII surnames
  (`Sørensen` gives `sorensen`; `et al.`, `Jr.` and the like are skipped).
- `evidence-run` and `verify-sources` print warnings on stderr. The evidence quick check also runs verify-sources
  offline with a stand-in lookup, and its PASS line describes the fixture run (`verify_smoke_result(..., kind=)`).
- Public evidence repos reject `confidential` manifest entries, warn on `restricted` ones, and accept a
  `project_package` only as a pointer with no extraction. A custom `evidence.manifest` path must stay inside the repo.
- Not included: fetching/transcribing source adapters, OpenAlex search, Zotero sync, the `library` kind, 3ie taxonomy hooks.

## [0.3.2] - 2026-11-06

- Add `reprokit.env.load_project_env(root)` for simple project `.env` files. Existing environment variables win;
  missing files are allowed, a UTF-8 BOM is accepted, unsupported `export` lines are skipped, and values are never logged.
- Explain account setup and multi-source fetch behavior in generated project guidance, including manual downloads and
  how to handle failures without stopping public sources.
- `reprokit validate` warns when an account-required or request-required descriptor lacks README acquisition guidance.
  The warning does not change a passing project's exit status.

## [0.3.1] - 2026-11-05

- New projects keep data files and test examples byte-for-byte across computers, so Git on Windows cannot change their checksums just by checking them out.
- When a run file's checksum differs only because its line endings changed, the summary names the file, explains the likely Windows Git cause, and tells you how to restore it. Other mismatches still stop with the original warning.

## [0.3.0] - 2026-11-05

A new project can check its setup with one quick command and read a short summary of a real run. The quick check uses invented data, so a PASS confirms the software setup works; it does not confirm the research results. Source checks now catch licence placeholders and missing explanations before a source is treated as checked.

### For researchers

- `reprokit quick-check` runs the project's made-up-data check and explains PASS or FAIL in plain language, including what to do next. The generated project's `quick_check.py` is a working placeholder that says it must be replaced before its PASS is used as project evidence.
- A project can generate `RUN_SUMMARY.md` with `write_run_summary`. It explains the study dates, final row count, output checksums, and measured time and memory without hand-entered figures.
- `reprokit validate` flags blank or placeholder licence terms and unverified access text when a source is marked `source-verified` or higher. Descriptor schema `0.2.0` also checks whether source coverage spans the configured period, unless a gap is explained, and whether a verification note exists and names the status. The note check confirms the text is present; it does not prove the claim is true.

### Technical changes

- Charter schema `0.2.0` requires a one-line `quick_check: <command>` when any deliverable lists a build. Validation also checks that `quick_check.py` exists when that line is set.
- The run summary renderer reads the internal `run_metrics.json` contract version `0.1.0`: per-step elapsed time, peak RSS and its process/tree basis, measurement date (including carried-forward measurements for skipped steps), and output SHA-256 values. It fails when required measurements are missing.
- The template includes a rewritten README, `quick_check.py`, a starter unit test, and Windows/Linux CI in this order: `uv sync --locked`, quick-check (60-second limit), validate, pytest.
- New generated projects pin the reprokit `v0.3.0` Git tag.

### Upgrading existing projects

- Descriptor and charter documents on schema `0.1.0` still validate. Checked `0.1.0` descriptors get one notice that coverage and verification-note checks were skipped; `0.1.0` charters get one notice that the quick-check requirement was skipped. The licence and access-text checks still apply to checked descriptors on either schema version.
- To adopt descriptor schema `0.2.0`, change `schema_version`, add `coverage_period: {start, end}`, add `coverage_gap_note` if the source does not cover the configured period, and point `verification_note` to a project file that names the exact verification status. To adopt charter schema `0.2.0`, change `schema_version` and add a one-line `quick_check` command when a deliverable has a build; add `quick_check.py` for that command. Update the project's reprokit dependency and lockfile to pin the `v0.3.0` tag.

## [0.2.0] - 2026-10-31

### Added
- `validate` walks `instances/*/` (config, descriptors, harmonization records).
- `reprokit gate` command: harmonization records required against a baseline config.

### Changed
- The template's default `reprokit_requirement` pins `v0.2.0`.

## [0.1.0] - 2026-10-31

### Added
- Schemas and validators for the project charter, data descriptor, run config, harmonization record, run
  manifest, compute profile and agent profile.
- Cross-field rules for charters (audiences, confidentiality, publication) and configs (period order).
- Harmonization gate: provider changes and added or removed roles require a record.
- Run manifest with per-role input hashes and installed package versions.
- Backend choice from a compute profile; spend check (ok, confirm above the warn threshold, refuse above the ceiling).
- `reprokit validate` and `reprokit manifest` commands.
- Copier template: folder layout, `AGENTS.md` with derivative rules and the restricted-data AI rule, locked
  environment setup, CI with secret scanning.
- Descriptor provenance fields (`accessed`, `applied_filters`, `manipulation`) required for gated sources.
- `restricted_data_to_external_ai` flag in the agent profile.

### Fixed
- YAML dates stay strings; duplicate keys and impossible dates are rejected.
- Negative or NaN spend estimates are rejected.
- `validate` fails on a missing directory.
