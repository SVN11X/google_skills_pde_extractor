# Goals

<!-- Written by the owner. AI tools may format or translate this file, never invent its content. Replace every TODO(owner) line. -->

## Vision

Extract, verify, and package authorized Google Skills learning-path materials into a clean, source-grounded corpus designed for AI study assistants and retrieval pipelines.

## Users

- Primary user: The repository owner preparing Google Cloud Professional Data Engineer (and additional Google Skills paths) study material for AI-assisted review.
- Downstream consumer: AI coding/study agents inspecting the codebase and consuming `ai_library/study_corpus.jsonl`.

## Objectives

1. Provide one coherent, resumable 5-stage pipeline from web extraction to verified AI corpus (`src/cli.py`).
2. Preserve all previously extracted local artifacts (`certifications/`, `.google_skills_browser/`) without accidental overwrites or loss.
3. Produce truthful coverage reports and provenance metadata so AI outputs can cite exact pages and video timestamps (`&t=Xs`).

## Non-goals

- Bypassing authentication, DRM, paywalls, CAPTCHAs, or YouTube rate limits.
- Automatically starting or submitting graded quizzes or cloud labs.
- Committing private browser profiles, large exported media, or third-party binaries to Git.

## Success criteria

- `python -m unittest discover -s tests` passes all offline unit tests.
- `python src/cli.py --help` exposes the full end-to-end workflow without legacy intermediate launchers.
- TODO(owner): Define target coverage thresholds for Path 16 or additional paths in `config/paths.txt`.

## Priorities

- Correctness, data preservation, and truthfulness of coverage reports over forced completeness.
- TODO(owner): Confirm any additional trade-offs (for example, transcription quality vs. runtime on CPU).

## Constraints

- Windows-first execution environment (`.venv` + Playwright Chromium + local CPU `faster-whisper` `int8` workers without requiring CUDA/cuDNN).
- TODO(owner): Add any hardware, storage, or schedule constraints.
