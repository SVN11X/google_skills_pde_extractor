# Dataflow Streaming Engine

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520338` (kind: `video`, order: 10)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520338, https://www.youtube.com/watch?v=t_aWDwOYcwQ

## [page] Separating Compute and Storage with Dataflow - Dataflow Streaming Engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520338
ID: `0fec0b3a983a23f2` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow Streaming Engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520338

Previous

Mark as completed
Next

## [video_transcript] Video t_aWDwOYcwQ
Source: https://www.youtube.com/watch?v=t_aWDwOYcwQ
Time: 0.16-67.72s | https://www.youtube.com/watch?v=t_aWDwOYcwQ&t=0s
ID: `af5466781633e3a7` | Provenance: `whisper_hq`

In this video, we look at the Dataflow streaming engine. Just like the shuffle component in batch, the streaming engine offloads the window state storage from the persistent disks attached to worker VMs to a backend service. It also implements an efficient shuffle for streaming cases. Luckily, no code changes are required. Worker nodes continue running your user code that implements data transforms and transparently communicate with the streaming engine to source state. With the Dataflow streaming engine, you will have a reduction in consumed CPU, memory, and persistent disk storage resources on the worker VMs. Streaming Engine works best with smaller worker machine types, like N1 standard 2, and does not require persistent disks beyond a smaller worker boot disk. This leads to a lower resource and quota consumption. With Streaming Engine, your pipeline will be more responsive to variations in incoming data volume. Finally, you will have improved supportability, since you don't need to redeploy your pipelines to apply in service updates. To activate Dataflow Streaming Engine, see Dataflow official documentation.

