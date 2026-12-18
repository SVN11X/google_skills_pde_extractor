# lab_guide

A Windows desktop app in Rust that guides the owner step by step while they do a Google Skills lab by hand. It reads the guides written by the Python pipeline. The format is in [docs/specs/lab-guide.md](../docs/specs/lab-guide.md). The decision is in [docs/decisions/0002-rust-lab-guide-app.md](../docs/decisions/0002-rust-lab-guide-app.md).

The app never clicks, submits or runs anything on Google Skills. It never runs a command or downloads code. It never stores a secret variable such as the student password.

## What goes here

- `src/`: Rust modules. `model` (serde types), `library` (finding labs), `progress` (progress.json), `text` (variables and markdown subset), `timer`, `locale`, `app` (egui window), `main` (arguments).
- `locales/es.json`: every Spanish UI string.
- `tests/fixtures/`: small invented guides in the layout `certifications/<cert>/labs/...`. Never captured Google content.

## What does not go here

- Captured labs and `progress.json`. They live in `certifications/<cert>/labs/` and are ignored by Git.
- Built files. `target/` is ignored.
- Spanish text in code.

## Naming

Rust files use snake_case. Locale keys use snake_case. Fixture folders follow the real layout: `lab_<id>` or `focus_<id>`.

## Build and run

Run these in the `lab_guide` folder.

```
cargo build --release
cargo run --release
cargo run --release -- --root C:\path\to\repo
```

Checks, as in CI:

```
cargo fmt --check
cargo clippy --all-targets -- -D warnings
cargo test
```

Without `--root`, the app walks up from the current folder, then from the executable folder, until it finds a `certifications/` folder.

Progress is stored per certification in `certifications/<cert>/labs/progress.json`, written atomically after each change. Done steps are keyed as `<section index>:<block index>`.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | The app closed normally, or `--help` was shown |
| 2 | Bad arguments |
| 3 | No `certifications/` folder found |
| 4 | The window could not start |
