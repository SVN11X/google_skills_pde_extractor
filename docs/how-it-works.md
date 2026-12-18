# How it works

<!-- An AI tool may draft this file from the real code, never from a guess. It stays a draft until the owner confirms it. Update it in the same change that alters the main flow. Paths in backticks must exist: the check reads them. -->

Status: draft.

## From start to finish

```mermaid
flowchart TD
    CFG["config/certifications.json + config/paths.txt + config/seed_catalog.json"] --> ST0["Stage 0: Deno setup<br/>src/bootstrap_deno.py"]
    ST0 --> ST1["Stage 1: Crawl pages & media<br/>src/extractor.py + src/watchdog_runner.py + src/yt_dlp_runner.py"]
    ST1 --> OUT1["certifications/*/pages/, videos/, crawl_state.json, coverage_report.json"]
    OUT1 --> ST2["Stage 2: Recover docs, HTML5 bundles, Rise & quizzes<br/>src/recover_path_resources.py + src/deep_capture_path16.py"]
    ST2 --> OUT2["certifications/*/resource_coverage_report.json + rise_deep/"]
    OUT2 --> ST3["Stage 3: Local Whisper HQ transcripts<br/>src/complete_hq.py + src/upgrade_transcripts.py + src/whisper_batch_worker.py"]
    ST3 --> OUT3["certifications/*/videos/*/transcript_hq.json + hq_upgrade_report.json"]
    OUT3 --> ST4["Stage 4: Offline integrity & Rise gap audits<br/>src/audit_complete_path.py + src/auditar_rise_deep.py"]
    ST4 --> OUT4["certifications/*/extraction_integrity_report.json + rise_deep_gap_audit.json"]
    OUT4 --> ST5["Stage 5: Sanitized AI corpus & full ZIP<br/>src/build_ai_corpus.py + src/package_full_export.py + src/package_security.py"]
    OUT5["certifications/*/ai_library/study_corpus.jsonl + study_pack_path_*.zip"]
    OUT4 --> OUT5
    ST5 --> OUT5
    OUT1 --> ST6["Stage 6: Lab guides<br/>src/lab_guides.py"]
    ST6 --> OUT6["certifications/*/labs/index.json + labs/*/lab_guide.json"]
```

1. **Bootstrap runtime (`setup`)**: `src/bootstrap_deno.py` checks for Deno >= 2.3.0 locally in `.tools/deno/deno.exe` (or on `PATH`) and downloads the official Windows binary verified by SHA256 so `src/yt_dlp_runner.py` can resolve YouTube streams cleanly.
2. **Base crawl & media (`crawl`)**: `src/extractor.py` loads `config/seed_catalog.json` (Path 16 only, other paths write `initial_catalog.json` from the activities on their path page after the crawl), opens a persistent Playwright Chromium profile (`.google_skills_browser/`), saves visible page markdown (`pages/**/content.md`), metadata (`metadata.json`), images, screenshots, YouTube transcripts, and FFmpeg video frames (`interval` and `scene`). `src/watchdog_runner.py` optionally supervises long runs and skips stalled URLs safely without deleting prior progress. `src/multi_path.py` runs crawls sequentially across multiple paths listed in `config/paths.txt`. Paths can live on `www.skills.google` or `partner.skills.google`, and a crawl stays on the site of its start page. If `partner.skills.google` denies access to a course template or lab (for example a Skill Badge) and redirects to the dashboard, `src/extractor.py` detects the redirect instead of marking the page `ok`, tries the matching public `www.skills.google` catalog URL with the user's own session, and records `fetched_url` in `metadata.json`. `crawl`, `all` and the watchdog always pass `--follow-public-articles`, so every certification also saves the cloud.google.com documentation pages that its course pages link to directly. Links found on those documentation pages are never followed, also after a resume. `--cert <slug>` in `src/cli.py` reads `config/certifications.json` (helpers in `src/skills_paths.py`) to pick the path URL and a separate output folder, so certifications never share files.
3. **Deep resource & Rise capture (`recover`, `deep-rise`)**: `src/recover_path_resources.py` resumes incomplete documents, HTML5 bundles, and quiz previews from each page's `metadata.json`. `src/deep_capture_path16.py` safely expands non-destructive UI controls (accordions, tabs, flip cards) inside Articulate Rise iframes, validates public SVG assets via `src/rise_svg_asset.py`, and records block-level evidence in `lesson_blocks.json` and `lesson_content.md` under each page's `rise_deep` directory.
4. **Local Whisper HQ transcription (`transcribe`)**: `src/recover_transcripts.py`, `src/upgrade_transcripts.py`, and `src/complete_hq.py` run Faster-Whisper on CPU (`int8`) in isolated worker subprocesses (`src/whisper_worker.py`, `src/whisper_batch_worker.py`) to avoid CUDA/cuDNN crashes and preserve original `transcript.txt` files while writing `transcript_hq.json` and `transcript_hq.txt`.
5. **Offline verification (`audit`)**: `src/audit_complete_path.py` and `src/auditar_rise_deep.py` inspect the local export directory offline (no browser or network) and write `extraction_integrity_report.json`, `rise_deep_gap_audit.json`, and `rise_deep_gap_priority.csv`.
6. **AI corpus & packaging (`build-ai`, `package`)**: `src/build_ai_corpus.py` merges page markdown, deep Rise observations, office/PDF extracts, and timestamped transcripts (preferring `transcript_hq.json`) into curriculum-ordered module/submodule Markdown files (`INDEX.md`, `hierarchy.json`, and per-submodule `.md` files under the output `by_path` directory), plus enriched `study_corpus.jsonl`, the learner study guide `README.md` (modules in curriculum order with their lessons and counts) and `study_pack_path_<ID>.zip`. `src/package_security.py` strips ephemeral signed URLs and session artifacts. `src/package_full_export.py` packages the sanitized export into a reproducible archive with pages, images, documents, frames, the organized AI library and the study guide as `README.md` at the archive root. Source video and audio stay out unless `--include-source-media` is passed.
7. **Lab guides (`labs capture`, `labs build`)**: `src/lab_guides.py` finds the lab pages already crawled under `pages/*/metadata.json` (URLs with `/labs/<id>` or `/focuses/<id>`). `labs capture` opens each lab page in the same persistent profile, only navigates and reads, and saves the instructions as `labs/<lab_key>/instructions.html` plus `page.json`. It never presses Start Lab, Check my progress or End Lab, never answers a probe and never types. It skips labs already captured unless `--force`, and lists labs it could not capture (signed out, access denied) with exit code 3. `labs build` runs offline and writes `lab_guide.json` per lab and one `index.json`, following `docs/specs/lab-guide.md`. A desktop app reads these files to guide the owner through each lab by hand.

## Parts

- `src/cli.py`: Single entry point orchestrating all pipeline stages (`setup`, `crawl`, `recover`, `deep-rise`, `transcribe`, `audit`, `build-ai`, `package`, `labs`, `multi-path`, `all`, `list-certs`, `add-cert`).
- `scripts/run_windows.bat`: Windows bootstrapper that creates `.venv`, installs `requirements.txt` and Playwright Chromium, and forwards commands to `src/cli.py`.
- `src/extractor.py`, `src/watchdog_runner.py`, `src/multi_path.py`, `src/bootstrap_deno.py`, `src/yt_dlp_runner.py`: Stage 1 crawler, supervisor, multi-path runner, and bounded `yt-dlp` / Deno helpers.
- `src/recover_path_resources.py`, `src/deep_capture_path16.py`, `src/rise_svg_asset.py`: Stage 2 document, HTML5 bundle, Articulate Rise, quiz-preview, and SVG validation logic.
- `src/complete_hq.py`, `src/upgrade_transcripts.py`, `src/recover_transcripts.py`, `src/whisper_batch_worker.py`, `src/whisper_worker.py`: Stage 3 isolated CPU Whisper transcription workers and HQ completion orchestrators.
- `src/audit_complete_path.py`, `src/auditar_rise_deep.py`: Stage 4 offline integrity and coverage gap auditors.
- `src/build_ai_corpus.py`, `src/package_full_export.py`, `src/package_security.py`: Stage 5 AI JSONL corpus builder, ZIP packager, and signed-URL sanitizer.
- `src/lab_guides.py`: Stage 6 lab instruction capture (read-only browsing) and offline lab guide builder. The format is `docs/specs/lab-guide.md`.
- `config/certifications.json`, `config/paths.txt` and `config/seed_catalog.json`: Certification registry with one output folder each, default path list, and Path 16 initial activity catalog.
- `src/skills_paths.py`: Shared path URL rules for both Google Skills sites and the certification registry helpers.
- `tests/`: Offline unit tests covering all modules (`tests/test_cli.py`, `tests/test_extractor.py`, `tests/test_audit_resource_recovery.py`, etc.).

## Where to start reading

Start with `src/cli.py` to see the complete 5-stage orchestration order and exit codes (`0` success, `1` stage failure, `2` CLI usage error). Then read `src/extractor.py` (Stage 1) and `src/build_ai_corpus.py` (Stage 5) to understand the input/output schema consumed by downstream AI tools.

## Run it and check it

Run the full pipeline:

```powershell
python src/cli.py all --cert pde
```

Run offline verification tests:

```powershell
python -m unittest discover -s tests
python src/cli.py --help
```

## Not covered

- Bypassing Google Skills authentication, paywalls, anti-bot controls, CAPTCHAs, or YouTube rate limits (`429`).
- Automatically starting graded quizzes or labs (`start` / `submit` controls are explicitly blocked).
- Guaranteeing 100% extraction of dynamic or gated LMS modules; incomplete items remain marked `partial` in manifests and reports.
