# Introduction to Reliability

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614251` (kind: `video`, order: 33)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614251, https://www.youtube.com/watch?v=PMhsYU7sYL0

## [page] Reliability - Introduction to Reliability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614251
ID: `2bcff9c9b86b2f1c` | Provenance: `extracted_page`

# Reliability - Introduction to Reliability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614251

Previous

Mark as completed
Next

## [video_transcript] Video PMhsYU7sYL0
Source: https://www.youtube.com/watch?v=PMhsYU7sYL0
Time: 0.59-115.49s | https://www.youtube.com/watch?v=PMhsYU7sYL0&t=0s
ID: `484e21f76e2d3d2a` | Provenance: `whisper_hq`

FEDERICO PATOTA Hi, I'm Federico Patotta, a cloud consultant here at Google. In this module, we will learn how to implement reliability in data flow pipelines. There are different approaches for reliability based on the type of pipeline you are running. Batch jobs are simple. If a batch job does not launch or if it fails during execution, you can always rerun the job. Source data is not lost and partial data written to sinks can be rewritten if it was written at all. all. Streaming jobs, on the other hand, are more complex. Streaming jobs are continuously processing data and behave like a long-lived application. Thus, reliability is of the utmost importance. You must be vigilant for various failure modes and when a failure inevitably occurs, you must act fast to minimize data loss and downtime. Most of the reliability best practices in this specific module are for streaming pipelines. In particular, the second half of this module focuses on disaster recovery and high availability configurations. With that being said, lessons covered in the monitoring and geolocation sections are also relevant for your batch workloads. We can classify the pipeline's failures in two broad categories. Failures related to user code data shapes and failures caused by autoges. Software bugs are a reality of software engineering, including data processing applications. Transient errors and corrupted data can impact your data processing jobs, so it's important to know how to mitigate the adverse effects that can be produced unintentionally by software bugs. Dataflow sits at the center of multiple Google Cloud services. That also means that Dataflow is susceptible to various outage modalities, including service outages, zonal outages, and regional outages.

## [video_transcript] Video PMhsYU7sYL0
Source: https://www.youtube.com/watch?v=PMhsYU7sYL0
Time: 115.49-149.97s | https://www.youtube.com/watch?v=PMhsYU7sYL0&t=115s
ID: `50e486de5cf306e6` | Provenance: `whisper_hq`

If a network service is down, Dataflow will likely be impacted by it. Similarly, if Compute Engine instances are inaccessible in a particular zone or region where Dataflow workers are running, the data processing jobs will be affected. Since Dataflow is often connected between different parts of a customer application running on GCP, users need to be especially vigilant for any service disruptions. In the following modules, we will discuss different strategies to mitigate the risk of these incidents and increase the reliability of your Dataflow workloads.

