# Shuffle and streaming engine

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614239` (kind: `video`, order: 21)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614239, https://www.youtube.com/watch?v=1K-9PTUn8qQ

## [page] Performance - Shuffle and streaming engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614239
ID: `85a02f6805b4081b` | Provenance: `extracted_page`

# Performance - Shuffle and streaming engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614239

Previous

Mark as completed
Next

## [video_transcript] Video 1K-9PTUn8qQ
Source: https://www.youtube.com/watch?v=1K-9PTUn8qQ
Time: 0.34-121.82s | https://www.youtube.com/watch?v=1K-9PTUn8qQ&t=0s
ID: `6092cda85f19a14a` | Provenance: `whisper_hq`

Now, let's explore some Dataflow-specific performance optimization options. Dataflow Shuffle is the base operation behind Dataflow Transforms such as GroupByKey, CoGroupByKey, and Combine. The Dataflow Shuffle operation partitions and groups data by key in a scalable, efficient, and fault-tolerant manner. Currently, Dataflow uses a shuffle implementation that runs entirely on worker virtual machines and consumes worker CPU, memory, and persistent disk storage. The service-based Dataflow shuffle feature available for batch pipelines only moves the shuffle operation out of the worker into the Dataflow service backend. The service-based Dataflow shuffle has the following benefits. faster execution time of batch pipelines for majority of job types. A reduction in consumed CPU, memory and persistent disk storage resources on the worker VMs. It also results in better auto scaling since VMs no longer hold any shuffle data and can therefore be scaled down earlier. It also gives better fault tolerance. An unhealthy VM holding Dataflow Shuffle data will not cause the entire job to fail as would happen if not using the feature. Dataflow Shuffle and the Streaming Engine feature offloads the Windows state storage operation from persistent disks attached to workers to a backend service. It also implements an efficient shuffle for streaming cases. The Dataflow Shuffle service is applicable to batch pipelines while the Streaming Engine service is built for streaming pipelines. No code changes are required to get the benefit of these features. Worker nodes continue running your user code that implement data transforms and transparently communicate with the streaming or shuffle engine to store the pipeline state.

## [video_transcript] Video 1K-9PTUn8qQ
Source: https://www.youtube.com/watch?v=1K-9PTUn8qQ
Time: 121.82-144.94s | https://www.youtube.com/watch?v=1K-9PTUn8qQ&t=121s
ID: `d19af75ef3f322b2` | Provenance: `whisper_hq`

Many scalability and auto scaling issues can be resolved by enabling shuffle and streaming engine for your batch and streaming pipelines respectively. This is the end of this NERD module. You should now be able to understand performance considerations for pipelines and consider how the shape of your data can affect pipeline performance.

