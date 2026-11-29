# Flexible Resource Scheduling

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520339` (kind: `video`, order: 11)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520339, https://www.youtube.com/watch?v=MJNXqM7ie7Y

## [page] Separating Compute and Storage with Dataflow - Flexible Resource Scheduling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520339
ID: `0a7fba5562cb797b` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Flexible Resource Scheduling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520339

Previous

Mark as completed
Next

## [video_transcript] Video MJNXqM7ie7Y
Source: https://www.youtube.com/watch?v=MJNXqM7ie7Y
Time: 0.4-61.28s | https://www.youtube.com/watch?v=MJNXqM7ie7Y&t=0s
ID: `dfabd0f37af18c87` | Provenance: `whisper_hq`

now let's talk about flexible resource scheduling or in short flexrs flexrs helps you reduce the cost of your batch processing pipelines because you can use advanced scheduling techniques and the dataflow shuffle service and leverage a mix of preemptible and normal virtual machines when you submit a flexrs job the dataflow service places the job into a queue and submits it for execution within six hours from job creation. This makes FlexRS suitable for workloads that are not time critical such as daily or weekly jobs that can be completed within a certain time window. As soon as you submit your FlexRS job, Dataflow reports a job ID and performs an early validation run to verify execution parameters, configurations, quota, and permissions. In case of failure, The error is reported immediately and you don't have to wait for a delayed execution. To enable FlexRS, please refer to Dataflow official documentation.

