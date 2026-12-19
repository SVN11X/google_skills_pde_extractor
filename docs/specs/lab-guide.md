# Lab guide format

Status: accepted. Format version 1.

## Purpose

The owner does every Google Skills lab by hand. The pipeline captures each lab's instructions once, without starting the lab, and writes a structured guide. The desktop app in `lab_guide/` reads that guide and walks the owner through the lab: what to type, what output to expect, when to press **Check my progress** on the real lab page.

Neither the pipeline nor the app ever clicks **Start Lab**, **Check my progress**, **End Lab** or submits an answer. This keeps the non-goal in `docs/goals.md`.

The app shows one command at a time, inside the step that explains it. It never joins a lab's commands into one script, never runs a command and never downloads code from outside the captured lab. Challenge labs show their tasks as the page writes them, without solutions.

## Where the files live

```
certifications/<cert>/labs/
  index.json                 every lab of the certification, in path order
  progress.json              written by the app only, local progress
  <lab_key>/
    instructions.html        outerHTML of #markdown-lab-instructions, as captured
    page.json                capture metadata (url, title, header text, captured_at)
    lab_guide.json           structured guide, built offline from the two files above
```

`certifications/` is ignored by Git, so none of these files are committed. Tests use small hand-written fixtures, never captured Google content.

`<lab_key>` is `lab_<id>` for URLs that contain `/labs/<id>` and `focus_<id>` for `/focuses/<id>`.

## Which pages are labs

A page under `certifications/<cert>/pages/*/metadata.json` is a lab when its `url` matches `/labs/\d+` or `/focuses/\d+`. Ignore URLs that contain `resume_on_desktop`. When two pages point to the same lab id, keep the first in path order.

## Source HTML facts

Observed on a public lab page (`#markdown-lab-instructions` inside `#lab-instructions`, open shadow DOM):

| Element | Meaning |
|---|---|
| `h2` starting with `Task N.` | a task |
| other `h2` (Overview, Setup and requirements, Congratulations!) | intro, setup or wrap-up section |
| `ql-code-block language=".."` | code. Attribute `output` means expected output, otherwise a command or file content. Attribute `templated` means it holds lab variables |
| `{{{project_0.project_id \| "PROJECT_ID"}}}` | a lab variable with its label, inside templated code |
| `ql-variable key=".." placeholder=".."` | a lab variable inside prose |
| `ql-activity-tracking step="N"` | a checkpoint scored by **Check my progress** |
| `ql-multiple-choice-probe stem=".." optiontitles='[..]' answerindex="N"` | an ungraded practice question |
| `ql-true-false-probe` | same, true or false (handle when present) |
| `ql-infobox`, `ql-warningbox`, `ql-callout` | notes with tone info, warning and callout |
| `aside` | a note with tone info |
| `img alt src` | screenshot hosted on cdn.qwiklabs.com |
| `table` whose first `tr` has `th` cells | a settings table. The `th` cells become the header, each `td` row becomes a body row |
| `table` without `th` whose first row is all bold | the first row becomes the header, with the `**` removed |
| `ql-code-block` inside a `td` | inline code in that cell, with lab variables normalized |
| `table` inside a single-cell row of another `table` | its header row and rows are flattened into the outer table's rows; nothing in it counts as skipped |
| `ql-hint` | collapsed hint that is ignored |

## index.json

```json
{
  "format_version": 1,
  "certification": "pcd_path_82",
  "generated_at": "2026-12-18T12:00:00+00:00",
  "labs": [
    {
      "key": "lab_652674",
      "title": "Building Event-Driven Orchestration on Google Cloud",
      "source_url": "https://www.skills.google/paths/82/course_sessions/47910498/labs/652674",
      "module_index": 2,
      "module_title": "Service Orchestration and Choreography on Google Cloud",
      "state": "built",
      "guide": "lab_652674/lab_guide.json"
    }
  ]
}
```

`state` is `missing` (no capture yet), `captured` (HTML saved, guide not built) or `built`. `module_index` and `module_title` come from `ai_library/by_path/path_<N>/hierarchy.json` and are `null` when the lab is not found there.

## lab_guide.json

```json
{
  "format_version": 1,
  "key": "lab_652674",
  "title": "Building Event-Driven Orchestration on Google Cloud",
  "code": "GSP294",
  "source_url": "https://www.skills.google/...",
  "captured_at": "2026-12-18T12:00:00+00:00",
  "duration_minutes": 90,
  "level": "Intermediate",
  "variables": [
    {"key": "project_0.project_id", "label": "PROJECT_ID", "secret": false},
    {"key": "user_0.password", "label": "Password", "secret": true}
  ],
  "checkpoints": [
    {"step": 1, "title": "Create a bucket with the Cloud Storage JSON/REST API", "section_index": 5}
  ],
  "sections": [
    {
      "kind": "task",
      "title": "Task 1. Using the API library",
      "task_number": 1,
      "blocks": [
        {"type": "paragraph", "text": "Open the **Navigation menu** and select `APIs & Services`."},
        {"type": "step", "number": 1, "text": "Run the following command:"},
        {"type": "code", "role": "command", "language": "bash", "text": "gcloud config set compute/region {{project_0.default_region}}"},
        {"type": "code", "role": "output", "language": "plaintext", "text": "Updated property [compute/region]."},
        {"type": "note", "tone": "warning", "text": "Use an Incognito window."},
        {"type": "image", "alt": "Navigation menu", "src": "https://cdn.qwiklabs.com/..."},
        {"type": "table", "header": ["Setting", "Value"], "rows": [["Region", "{{project_0.default_region}}"], ["Bucket", "demo-bucket"]]},
        {"type": "checkpoint", "step": 1, "title": "Create a bucket with the Cloud Storage JSON/REST API"},
        {"type": "quiz", "stem": "A computing device that makes a request...", "options": ["Client", "Server"], "answer_index": 0},
        {"type": "heading", "level": 3, "text": "View your bucket"},
        {"type": "bullet", "text": "A plain list item."}
      ]
    }
  ]
}
```

Rules:

- `kind` is `intro`, `setup`, `task` or `wrap_up`. Sections before the first task are `intro`, except a section whose title contains `Setup` which is `setup`. Sections after the last task are `wrap_up`.
- Text fields use a small markdown subset: `` `code` ``, `**bold**` and `[text](url)`. Nothing else.
- Lab variables are written as `{{key}}` in every text field, for example `{{project_0.project_id}}`. Each distinct key appears once in `variables`, with the label from the source. A key whose name contains `password` is `secret: true`.
- Code `text` keeps the source characters exactly, including indentation and line breaks. Only the variable syntax is normalized.
- `step` numbers restart in each ordered list. Nested list items keep their own numbering.
- `duration_minutes`, `level` and `code` are `null` when the page header does not show them.
- Unknown elements are skipped and counted in the build log, never guessed.

## progress.json

Written and read only by the app.

```json
{
  "format_version": 1,
  "labs": {
    "lab_652674": {
      "values": {"project_0.project_id": "qwiklabs-gcp-01-abc", "project_0.default_region": "us-east1"},
      "done_steps": ["3:1", "3:2"],
      "done_sections": [3],
      "checkpoints": {"1": "passed"},
      "timer_started_at": "2026-12-18T12:00:00+00:00",
      "finished": false
    }
  }
}
```

The app never stores a secret variable. Each `done_steps` entry is `<section index>:<block index>`, both 0-based. Quiz answers are not stored. `checkpoints` values are `passed` or `failed`, as the owner reports them after pressing the real button.
