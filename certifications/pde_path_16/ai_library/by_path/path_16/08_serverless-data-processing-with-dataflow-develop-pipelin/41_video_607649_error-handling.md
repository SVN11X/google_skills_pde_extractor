# Error handling

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607649` (kind: `video`, order: 41)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607649, https://www.youtube.com/watch?v=qFctZg4fax0

## [page] Best Practices - Error handling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607649
ID: `cc222b86b912898c` | Provenance: `extracted_page`

# Best Practices - Error handling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607649

Previous

Mark as completed
Next

## [video_transcript] Video qFctZg4fax0
Source: https://www.youtube.com/watch?v=qFctZg4fax0
Time: 0.0-65.08s | https://www.youtube.com/watch?v=qFctZg4fax0&t=0s
ID: `366959cefb7999f6` | Provenance: `whisper_hq`

The next section covers error handling. In this section, we will explore best practices to handle errors and exceptions in a data flow pipeline. How should I handle errors and exceptions in my data flow pipeline? As you might already know, errors and exceptions are part of any data processing pipeline. To write a performant fault-tolerant pipeline, it is important to handle them appropriately always wrap the user code in do fun functions with a try catch block handle the different exceptions according to their severity in the exception block rather than just log the issue send the raw data out as side output into a storage medium such as big query or quick table using a string column to store the raw unprocessed data you can use tuple tags to write output to multiple sinks. In case of erroneous records, you can use tuple tags to send data to a dead letter queue.

