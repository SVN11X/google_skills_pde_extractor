# Source,  Sinks & external systems

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614238` (kind: `video`, order: 20)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614238, https://www.youtube.com/watch?v=6wxDRex1EZ0

## [page] Performance - Source,  Sinks & external systems | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614238
ID: `c9c40fb0362de0c8` | Provenance: `extracted_page`

# Performance - Source,  Sinks & external systems | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614238

Previous

Mark as completed
Next

## [video_transcript] Video 6wxDRex1EZ0
Source: https://www.youtube.com/watch?v=6wxDRex1EZ0
Time: 0.69-133.69s | https://www.youtube.com/watch?v=6wxDRex1EZ0&t=0s
ID: `1663d77927dacb4c` | Provenance: `whisper_hq`

In this section, we'll discuss the impact of external systems on a Dataflow pipeline. In the Dataflow service, most sources and syncs abstract the user from the need to deal with read-stage parallelism. Sometimes, this hides underlying issues that impact a pipeline's performance. For example, if you're reading gzip files via TextIO, gzip files can't be read in parallel. a single thread will deal with each file. This will have three negative effects. First one is that only one machine can do the read IO operation. After the read stage, all few stages will need to run on the same worker that read the data. In any shuffle stage, a single machine will need to push all the data from the file to all other machines. This single host network becomes the bottleneck. switch to uncompressed files while using text IO or switch to compressed Aero format. Beam runners are designed to be able to rapidly chew through parallel work, pin up many threads across many machines to achieve this goal. This can easily swamp an external system. This is an issue for both batch and streaming pipelines. The effect on the external system are often more pronounced in batch or during backlog processing in a streaming pipeline. To alleviate this issue, make use of a batch mechanism in the call to external system. And use a mechanism like group into batches, transforms, or start bundle and finish bundle. You should also provision external services to handle the peak volume of the data flow pipeline. While working in cloud, it's sometimes easy to forget the impact of the simple choices we make while developing applications. Co-location is one such aspect. Using services and resources from same region usually means relatively lower latency for inter-service communication. This lower latency may result

## [video_transcript] Video 6wxDRex1EZ0
Source: https://www.youtube.com/watch?v=6wxDRex1EZ0
Time: 133.69-145.69s | https://www.youtube.com/watch?v=6wxDRex1EZ0&t=133s
ID: `0b049625bd150480` | Provenance: `whisper_hq`

in significant performance gains, especially when the pipeline involves significant interaction with external services like BigQuery, Bigtable, or any other service outside of Dataflow.

