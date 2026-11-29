# Pipeline Optimizations

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607653` (kind: `video`, order: 45)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607653, https://www.youtube.com/watch?v=wtl4G62dD3A

## [page] Best Practices - Pipeline Optimizations | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607653
ID: `f82b58ad987aabc3` | Provenance: `extracted_page`

# Best Practices - Pipeline Optimizations | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607653

Previous

Mark as completed
Next

## [video_transcript] Video wtl4G62dD3A
Source: https://www.youtube.com/watch?v=wtl4G62dD3A
Time: 0.0-131.52s | https://www.youtube.com/watch?v=wtl4G62dD3A&t=0s
ID: `1f17b705f11239fd` | Provenance: `whisper_hq`

This is our last section on data flow best practices. Here we'll explore a few things that we should keep in mind while designing our data flow pipelines. Let's look into some general guidelines we should consider while developing data flow pipelines. Whenever possible, filter data early in the pipeline and move any steps that reduce data volume up in your pipeline. this will reduce the overall data volume flowing through the pipeline enabling efficient use of the pipeline resources this includes placing them above window operations as well even though the window transform itself does nothing more than tag element in preparation for the next aggregation step in the DAG data collected from external systems often needs cleaning since a single message can suffer from multiple issues that needs correction, think carefully about the direct acyclic graph or DAG you will need. If an element contains data with multiple defects, you must ensure that the elements flows through all of the appropriate transforms. Whenever possible, apply data transformations serially to let the data flow service optimize DAG for you. Whenever transformations are applied serially, they can be merged together in single stage, enabling them to be processed in the same worker nodes and reducing costly ION network operations. If your pipeline interacts with external systems, look out for back pressure, and external systems may be a key value store like Bigtable or HBase used for lookups in your pipeline or an EDW sink your pipeline writes to. It is recommended that you ensure the appropriate capacity of external systems to avoid back pressure issues. Enabling auto scaling for a data flow pipelines is also a good idea. If for some reason your external system is backlogged your data flow pipeline can

## [video_transcript] Video wtl4G62dD3A
Source: https://www.youtube.com/watch?v=wtl4G62dD3A
Time: 131.52-197.14s | https://www.youtube.com/watch?v=wtl4G62dD3A&t=131s
ID: `e1e938bd5d9e6732` | Provenance: `whisper_hq`

scale down instead of under utilizing pipeline resources. In this module we started with Intro to Beam Schemas. We discussed its usefulness while dealing with structured data. Then we looked into best practices for handling unprocessable or erroneous records. Next, we covered best practices around error handling and generation of POJOs. We wrapped up this session with overview of DAG optimizations and ways to exploit lifecycle of Dufun to do batch processing. Thanks for joining. Thank you.

