# 0001. Keep every certification export under certifications/ and out of Git

- Status: accepted
- Date: 2026-11-28
- Proposed by: Claude Code
- Accepted by: owner, in the Claude Code session of 2026-11-28 (chose "certifications/" and "nothing uploaded")

## Context

Exports were split between `export_pde/` at the repository root (Path 16) and `export_paths/<slug>_path_<N>/` (other paths). The owner wants all certifications in one parent folder. The owner also asked to upload the data to the repository. The repository is public, the exports hold Google Skills course material (transcripts, documents, lesson text, screenshots, video frames), and together they weigh about 3.3 GB with 84 files over 5 MB. docs/goals.md lists committing large exported media as a non-goal.

## Decision

Every export lives in `certifications/<slug>_path_<N>/`, or `certifications/path_<N>/` for a path that is not registered. `src/skills_paths.py` defines the folder once (`EXPORTS_DIR`, `DEFAULT_OUT_DIR`). Git tracks only `certifications/README.md`. No export data is pushed to GitHub.

## Alternatives considered

- Keep `export_pde/` and `export_paths/`. Simplest, but certifications stay in two places with two naming rules.
- Push the text AI library to this public repository. It redistributes third-party course content and conflicts with the non-goal.
- Push the text AI library to a new private repository. Possible later if the owner wants a remote copy.

## Consequences

- One place to find every certification, and one naming rule.
- Existing local exports must be moved once from `export_pde/` and `export_paths/` to `certifications/`.
- To undo, point `EXPORTS_DIR` and `DEFAULT_OUT_DIR` back to the old folders, restore the old `out_dir` values in `config/certifications.json`, and move the folders back.
