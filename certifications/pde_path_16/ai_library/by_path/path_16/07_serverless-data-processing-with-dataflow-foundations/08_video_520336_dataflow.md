# Dataflow

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520336` (kind: `video`, order: 8)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520336, https://www.youtube.com/watch?v=v0D8x62w4Zo

## [page] Separating Compute and Storage with Dataflow - Dataflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520336
ID: `f208d616e8e71d92` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520336

Previous

Mark as completed
Next

## [video_transcript] Video v0D8x62w4Zo
Source: https://www.youtube.com/watch?v=v0D8x62w4Zo
Time: 0.16-83.76s | https://www.youtube.com/watch?v=v0D8x62w4Zo&t=0s
ID: `b48d5c38c6043bd0` | Provenance: `whisper_hq`

now let's discuss how to separate compute and storage with dataflow this module contains four sections in this video we talk about dataflow dataflow allows you to execute your beam pipelines on google cloud there are several reasons why our customers love dataflow so much first it's because it is fully managed and auto-configured second dataflow optimizes the graph execution by fusing operations efficiently and by not waiting for previous steps to finish before starting a new one unless there is a dependency involved third auto scaling happens step by step in the middle of a pipeline job as a job needs more resources it receives them automatically you don't have to manually scale resources to match job needs and you don't pay for vm resources that aren't being used dataflow will turn down the workers as the job demand decreases all of this happens while maintaining strong streaming semantics aggregations like sums and counts are correct even if the input source send duplicate records as we mentioned in a previous course dataflow can also handle late arriving records with intelligent watermarking now let's talk about how to separate compute and storage and save money and time with dataflow Shuffle Service, Dataflow Streaming Engine, and Flexible Resource Scheduling.

