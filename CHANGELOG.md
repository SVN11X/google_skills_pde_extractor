# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/2.0.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `labs capture` and `labs build` in `src/cli.py` and `src/lab_guides.py`: save the instructions of every lab listed in an export without starting it, and build `lab_guide.json` per lab plus `labs/index.json` (format in `docs/specs/lab-guide.md`, tested in `tests/test_lab_guides.py`).
- `lab_guide/`, a Rust desktop app (egui) that guides the owner through a Google Skills lab done by hand: variable form, timer, checkpoints, practice questions and local progress. It reads the guides defined in `docs/specs/lab-guide.md`. Decision record 0002 and a Rust CI workflow come with it.
- Lab guides keep settings tables as `table` blocks with a header row and cell rows, instead of skipping them.
- Hierarchical `by_path/path_<ID>/<module>/<submodule>.md` export layout, `INDEX.md`, `hierarchy.json`, and module/submodule chunk metadata in `src/build_ai_corpus.py` (tested in `tests/test_ai_hierarchy.py`).
- Unified CLI entry point (`src/cli.py`) covering `setup`, `crawl`, `recover`, `deep-rise`, `transcribe`, `audit`, `build-ai`, `package`, `multi-path`, and end-to-end `all`.
- Single Windows bootstrapper (`scripts/run_windows.bat`) replacing 24 fragmented `.bat` launchers.
- Standard `SVN11X/standards` `software` profile scaffolding (`.standard.yml`, `AGENTS.md`, `docs/how-it-works.md`, `docs/goals.md`, `docs/glossary.md`).
- CLI unit tests (`tests/test_cli.py`) and unified `unittest` compatibility across all test modules in `tests/`.
- Certification registry (`config/certifications.json`, `src/skills_paths.py`) with `--cert`, `list-certs` and `add-cert` in `src/cli.py`. Each certification exports to its own folder.
- Professional Cloud Developer Certification (`pcd`, `https://partner.skills.google/paths/82`) registered next to Professional Data Engineer (`pde`).
- Support for `partner.skills.google` learning paths in the crawler, recovery, Rise capture, watchdog and AI corpus builder.
- `ai_library/README.md`, a study guide that introduces each module in order, included in the study pack and at the root of the complete archive.
- Every certification crawl saves the cloud.google.com documentation that its courses link to (`--follow-public-articles` on by default, and any cloud.google.com path with `/docs/` is accepted).
- The complete archive now carries the organized `ai_library/` next to pages, images and documents.

### Fixed
- Lab guides keep table cells written as paragraphs, values to copy inside cells, nested tables and `aside` notes, so all 101 tables of the 67 captured labs come out complete.
- `labs build` no longer reads a header chip like `Updated 12 hours ago` as the lab duration.
- Resumed crawls no longer re-queue links found on documentation pages, so the crawl stays one hop away from the course pages.
- `python src/cli.py all` keeps running after a stage with partial coverage (exit code 3, for example videos without HQ) and returns 3 at the end.
- Paths without a seed catalog get `initial_catalog.json` from their crawled path page, so `audit` can check each activity.
- Video transcripts embedded in a lab land in their course module instead of `98_unmapped_path_items`.

### Changed
- Every export now lives under `certifications/` (`certifications/pde_path_16`, `certifications/pcd_path_82`, `certifications/<slug>_path_<N>`) instead of `export_pde/` and `export_paths/`. Only `certifications/README.md` is tracked. See `docs/decisions/0001-certification-exports-folder.md`.
- Reorganized all 18 core pipeline Python modules into `src/` while preserving `export_pde/` and `.google_skills_browser/` untouched.
- Moved `paths.txt` and `seed_catalog.json` into `config/` and updated module defaults accordingly.
- Untracked `.tools/deno/deno.exe` from Git (downloaded locally at runtime by `src/bootstrap_deno.py`).

### Removed
- 24 intermediate Windows `.bat` wrappers, 16 one-off hotfix `.md`/`.txt` notes, obsolete `manifest.json`, and 3 ad-hoc diagnostic/patch scripts (`youtube_probe.py`, `preparar_20_rise_sin_interacciones.py`, `reparar_svg_rise_path16.py`).

## [1.1.0] - 2026-11-04

### Added
- Resumable Google Skills Path 16 crawler, Articulate Rise deep evidence capture, isolated CPU Whisper HQ transcription, offline integrity audits, and cited AI corpus builder.
