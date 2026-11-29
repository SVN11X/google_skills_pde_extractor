# Dataflow Shuffle Service

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520337` (kind: `video`, order: 9)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520337, https://www.youtube.com/watch?v=dV9RkG-3nh0

## [page] Separating Compute and Storage with Dataflow - Dataflow Shuffle Service | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520337
ID: `6df64fc985a7fd36` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow Shuffle Service | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520337

Previous

Mark as completed
Next

## [video_transcript] Video dV9RkG-3nh0
Source: https://www.youtube.com/watch?v=dV9RkG-3nh0
Time: 0.16-78.88s | https://www.youtube.com/watch?v=dV9RkG-3nh0&t=0s
ID: `01821ecbefeeef16` | Provenance: `whisper_hq`

In this video, we look at the Dataflow Shuffle service. A shuffle is a Dataflow-based operation behind transforms such as group-by-key, co-group-by-key, and combine. The Dataflow shuffle operation partitions and groups data by key in a scalable, efficient, fault-tolerant manner. Currently, Dataflow uses a shuffle implementation that runs entirely on worker virtual machines and consumes worker CPU, memory, and persistent disk storage. The service-based Dataflow shuffle feature, available for batch pipelines only, moves the shuffle operations out of the worker VMs and into the Dataflow service backend. With the Dataflow shuffle service you will have faster execution time of batch pipelines for the majority of the job types. The worker nodes will benefit from a reduction in consumed CPU, memory and persistent disk storage resources. And your pipelines will have better autoscaling because the worker nodes VMs no longer hold any Shuffle data and can therefore be scaled down earlier. Also, because of the service, you will get better fault tolerance. An unhealthy VM holding Dataflow Shuffle data will not cause the entire job to fail, which would happen without the feature. See the Dataflow official documentation to learn how to enable the Dataflow Shuffle service for your batch pipelines.

