# JSON data handling

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607651` (kind: `video`, order: 43)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607651, https://www.youtube.com/watch?v=RlyOHCxYJ1M

## [page] Best Practices - JSON data handling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607651
ID: `2d71d75b5b438446` | Provenance: `extracted_page`

# Best Practices - JSON data handling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607651

Previous

Mark as completed
Next

## [video_transcript] Video RlyOHCxYJ1M
Source: https://www.youtube.com/watch?v=RlyOHCxYJ1M
Time: 0.08-75.1s | https://www.youtube.com/watch?v=RlyOHCxYJ1M&t=0s
ID: `c673e9fbc21f47b0` | Provenance: `whisper_hq`

In this section, we'll explore best practices involved in handling JSON data. Processing JSON strings in Dataflow is a common need. For example, when processing clickstream information captured from web applications. To process JSON strings, you often need to convert them into either rows or plain old Java objects, also known as POJOs, for the duration of the pipeline processing. The Apache Beam built-in transform JSON to row is a good solution for converting JSON strings to rows. If you need to convert JSON strings to a POJO using AutoValue, register a schema for the type by using the default schema annotation. Then use the convert utility class so you end up with code similar to the following code snippet. it. The structure of JSON data may change frequently. Use dead letter pattern to handle unsuccessful messages resulting from unexpected structures or schemas. For more details, refer to queuing unprocessable data for further analysis.

