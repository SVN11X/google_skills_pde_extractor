# Extract, Load, and Transform (ELT) Architecture

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650797` (kind: `video`, order: 29)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650797, https://www.youtube.com/watch?v=kk9MZj2pIGA

## [page] The Extract, Load, and Transform Data Pipeline Pattern - Extract, Load, and Transform (ELT) Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650797
ID: `455577349765f0f4` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - Extract, Load, and Transform (ELT) Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650797

Previous

Mark as completed
Next

## [video_transcript] Video kk9MZj2pIGA
Source: https://www.youtube.com/watch?v=kk9MZj2pIGA
Time: 1.87-53.45s | https://www.youtube.com/watch?v=kk9MZj2pIGA&t=1s
ID: `e278e9dd3bf56e14` | Provenance: `whisper_hq`

Extract, load, and transform centers around data being loaded into BigQuery first. Once data is loaded, there are multiple ways to transform it. Procedural languages like SQL can be used to transform data. Scheduled queries can be used to transform data on a regular basis. Scripting and programming languages like Python can be used to transform data. And a tool like Dataform simplifies transformation beyond basic programming options. In an extract, load, and transform pattern pipeline, structured data is first loaded into BigQuery staging tables. Transformations are then applied within BigQuery itself using SQL scripts or tools like Dataform with SQL workflows. The transformed data is finally moved to production tables in BigQuery, ready for use. This approach leverages BigQuery's processing power for efficient data transformation.

