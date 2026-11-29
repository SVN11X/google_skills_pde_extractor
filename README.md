# Google Skills PDE Extractor

Local, resumable extraction and verification pipeline that turns authorized Google Skills learning paths on `www.skills.google` and `partner.skills.google` into a source-grounded, timestamped corpus ready for AI consumption. Each certification is registered in `config/certifications.json` and exported to its own folder.

## End-to-End Pipeline

```mermaid
flowchart LR
    S0["0. Setup<br/>src/bootstrap_deno.py"] --> S1["1. Base Crawl & Media<br/>src/extractor.py / watchdog_runner.py"]
    S1 --> S2["2. Deep Recovery (Docs, Rise, Quizzes)<br/>src/recover_path_resources.py / deep_capture_path16.py"]
    S2 --> S3["3. Local Whisper HQ<br/>src/complete_hq.py / upgrade_transcripts.py"]
    S3 --> S4["4. Offline Audits<br/>src/audit_complete_path.py / auditar_rise_deep.py"]
    S4 --> S5["5. AI Corpus & ZIP Pack<br/>src/build_ai_corpus.py / package_full_export.py"]
```

## Quickstart

Run any stage or the full pipeline through the single CLI (`src/cli.py`), or on Windows via `scripts/run_windows.bat`:

```powershell
# Windows one-step launcher (creates .venv, installs dependencies and Chromium)
scripts\run_windows.bat all

# Or invoke Python directly from an active environment
python src/cli.py --help
python src/cli.py all --cert pde
```

Individual stages:

```powershell
python src/cli.py setup
python src/cli.py crawl --all --retry-failed --watchdog
python src/cli.py recover --cert pde
python src/cli.py deep-rise --cert pde --kind rise
python src/cli.py transcribe --mode complete-hq --cert pde --model large-v3
python src/cli.py audit --cert pde
python src/cli.py build-ai --cert pde
python src/cli.py package --cert pde
```

Certifications (registered in `config/certifications.json`, one output folder each):

```powershell
python src/cli.py list-certs
python src/cli.py crawl --cert pcd --login-only
python src/cli.py all --cert pcd
python src/cli.py add-cert --slug pca --name "Professional Cloud Architect Certification" --path-url https://partner.skills.google/paths/NUMBER
```

`--cert` sets both the path URL and the output folder. It works with every stage, for example `python src/cli.py build-ai --cert pcd`. Without `--cert` the stages use Path 16 and `certifications/pde_path_16`.

Multi-path sequential extraction (configured in `config/paths.txt`):

```powershell
python src/cli.py multi-path --paths-file config/paths.txt
```

## Repository Structure

| Path | Purpose |
|------|---------|
| `src/` | Core 5-stage pipeline modules and unified CLI (`src/cli.py`). |
| `scripts/` | Single Windows bootstrap and CLI wrapper (`scripts/run_windows.bat`). |
| `config/` | Pipeline inputs: `config/certifications.json`, `config/paths.txt` and `config/seed_catalog.json`. |
| `certifications/` | Local exports, one subfolder per certification. Only its README is tracked by Git. |
| `tests/` | Offline unit tests (`python -m unittest discover -s tests`). |
| `docs/` | Architecture (`docs/how-it-works.md`), goals, glossary, and decision records. |
| `output_example/` | Sanitized reference output illustrating the layout of one certification folder. |

## Output Layout for AI Consumption

Every export lives under `certifications/`: `certifications/pde_path_16/`, `certifications/pcd_path_82/`, and `certifications/path_<ID>/` for paths that are not registered. Stage 5 produces `ai_library/` and `ai_library/study_pack_path_<ID>.zip` with:

- `README.md`: study guide in Spanish that walks through the modules one at a time, in curriculum order, with the lessons of each module and how to study them alone or with an AI.

- Hierarchical curriculum tree under `ai_library/by_path/path_<ID>/<NN_module>/<NN_submodule>.md`, indexed by `INDEX.md` and `hierarchy.json` in curriculum order.
- Flat enriched `study_corpus.jsonl` and `study_corpus.md` sorted by `module_order` and `submodule_order`, with `module_id`, `submodule_id`, `submodule_kind`, and `hierarchy_file` on every chunk.
- Page markdown, deep Articulate Rise evidence, and video transcripts preferring Whisper `large-v3` (`transcript_hq.json`) over base transcripts (`transcript.json`), with YouTube `&t=Xs` timestamp citations.
- Explicit coverage and provenance flags (`resource_status`, `verified_full_coverage`) so AI consumers never assume missing content was captured.

`python src/cli.py package --cert <slug>` writes `complete_archive/path_<ID>_recursos_completos.zip`: the same study guide at the root, `ai_library/`, pages, images, documents and video frames. Source video and audio are left out by default.

## Security and Data Preservation

- Never commit `.google_skills_browser/`, the contents of `certifications/`, `.tools/`, or generated `*.zip` archives (all excluded in `.gitignore`).
- `src/package_security.py` redacts ephemeral signed URLs and session artifacts before building shareable AI packs.
- The tool never bypasses paywalls, logins, CAPTCHAs, or quiz start gates; blocked or partial items are recorded in `coverage_report.json` and `extraction_integrity_report.json`.

## Verification

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests
```
