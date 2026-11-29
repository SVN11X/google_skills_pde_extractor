# Glossary

The shared language of this project. Use these terms exactly, in code and in conversation. The second column holds the word the owner uses, so a request in another language maps to the right term.

| Term | Owner's word | Means here | Does not mean |
|------|--------------|------------|---------------|
| learning-path | ruta / path | A Google Skills curriculum URL such as `https://www.skills.google/paths/16`. | An arbitrary external documentation site. |
| crawl | extracción base | Stage 1 browser traversal (`src/extractor.py`) capturing pages, links, images, and video metadata. | Deep iframe interaction capture. |
| rise-deep | captura Rise | Stage 2 non-destructive expansion of Articulate Rise accordions, tabs, and cards (`src/deep_capture_path16.py`). | Starting or submitting graded quizzes. |
| transcript-hq | transcripción HQ | Local CPU `faster-whisper` `large-v3` output (`transcript_hq.json`) stored alongside base transcripts. | Overwriting original YouTube subtitle transcripts. |
| ai-corpus | biblioteca IA | Stage 5 sanitized JSONL and ZIP output (`ai_library/study_corpus.jsonl`) built by `src/build_ai_corpus.py`. | Raw browser session data or unredacted signed URLs. |
