# 0002. Rust desktop app that guides labs

- Status: accepted
- Date: 2026-12-18
- Proposed by: Claude Code, from the owner's request
- Accepted by: owner, in the Claude Code session of 2026-12-18 (chose Rust and asked for a realistic guide app)

## Context

The owner asked on 2026-12-18 for an app, built in Rust, that guides them through Google Skills labs. The owner does each lab by hand in the browser. The Python pipeline captures the instructions of every lab and writes a structured guide, defined in docs/specs/lab-guide.md. Something has to read those guides and show them one step at a time, with the lab values filled in, a timer and checkpoint reminders.

docs/goals.md lists as a non-goal: automatically starting or submitting graded quizzes or cloud labs.

## Decision

- Build a native Windows app with egui through eframe, in a new top-level folder `lab_guide/`, declared in `.standard.yml` as an extra folder.
- Dependencies: `eframe` (window and UI), `serde` with derive and `serde_json` (read the guide files and write progress.json). Nothing else. Time parsing, atomic writes and argument parsing use the standard library.
- Plain modules, no abstraction layers: `model`, `library`, `progress`, `text`, `timer`, `locale`, `app`, `main`.
- Spanish UI strings live in `lab_guide/locales/es.json`, loaded with `include_str!`.
- The app never clicks, submits or automates anything on Google Skills. It never runs a command, never joins a lab's commands into one script and never downloads code. It opens the lab's `source_url` in the default browser only when the owner presses a button.
- The app never stores or substitutes a secret variable. It reminds the owner to copy it from the lab panel.
- Challenge labs show their tasks as written, without solutions.
- CI for the crate is `.github/workflows/rust.yml`: format, clippy and tests on Windows.

## Alternatives considered

- A terminal UI. Simplest to build, but long steps, code with copy buttons and highlighted variables read worse, and the owner works next to a browser.
- A web view or local web server. Needs a second language for the UI or an embedded browser engine, and a server that listens on a port.
- The public repository Velu2k03/Google-Cloud-Arcade-Masterclass, which the owner gave as a reference. Rejected: it ships one-shot scripts that finish labs automatically, which is a non-goal in docs/goals.md, and it runs remote code inside the lab project.
- Doing nothing and reading the Markdown corpus by hand. It has no timer, no variable form and no progress.

## Consequences

- Easier: one executable, no runtime, fast start, the guide never leaves the machine.
- Harder: a second language and toolchain in the repository, and about 15 MB of release binary that is not committed.
- Undo: delete `lab_guide/`, `.github/workflows/rust.yml` and the `extra_folders` entry. Nothing in the Python pipeline depends on the app.
