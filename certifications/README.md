# certifications

Local exports of the extraction pipeline. Every certification has its own subfolder, so files from different learning paths never mix.

## What goes here

- One folder per certification, named `<slug>_path_<N>`, where `<slug>` comes from `config/certifications.json` and `<N>` is the learning-path id. Examples: `pde_path_16`, `pcd_path_82`.
- `path_<N>` for a path that is not registered in `config/certifications.json`.
- `combined_ai_library/`, written by `python src/cli.py multi-path`, with the AI corpus of every folder here.

- `ERRATA.md` next to a module's extracted text: what the course says, the current fact and the official URL. It is committed, the course text is not.

## What does not go here

- Nothing in this folder is committed except this README and the `ERRATA.md` files. The exports hold course material from Google Skills and large media, so `.gitignore` excludes them.
- Browser profiles, credentials and scratch files.

## How to add a certification

```powershell
python src/cli.py add-cert --slug pca --name "Professional Cloud Architect Certification" --path-url https://partner.skills.google/paths/NUMBER
python src/cli.py all --cert pca --watchdog
```
