# Config

Default input configuration for the extraction pipeline:

- `certifications.json`: Registry of certifications. Each entry has a `slug`, a `name`, a `path_url` on `www.skills.google` or `partner.skills.google`, and its own `out_dir` so exports never mix. Use `python src/cli.py list-certs` to see it and `python src/cli.py add-cert` to add one.
- `paths.txt`: List of learning-path URLs processed by `src/multi_path.py`.
- `seed_catalog.json`: Sanitized 13-activity seed catalog for Path 16 used by `src/extractor.py`.
