# Geolocation

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614253` (kind: `video`, order: 35)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614253, https://www.youtube.com/watch?v=QbAVtgKptJo

## [page] Reliability - Geolocation | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614253
ID: `4464d30c05160957` | Provenance: `extracted_page`

# Reliability - Geolocation | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614253

Previous

Mark as completed
Next

## [video_transcript] Video QbAVtgKptJo
Source: https://www.youtube.com/watch?v=QbAVtgKptJo
Time: 0.18-113.22s | https://www.youtube.com/watch?v=QbAVtgKptJo&t=0s
ID: `9e99da9a035acd54` | Provenance: `whisper_hq`

In this section we'll talk about how selecting the location of your Dataflow processing can impact the reliability of your pipeline. Dataflow is a regional service. When a user submits a job to a regional endpoint without explicitly specifying a zone, the Dataflow service routes the job to a zone in a despecified region based on resource availability. In other words, Dataflow will pick the best zone for the job based on available capacity. If you explicitly specify a zone, you will not get this benefit. If a job submission fails due to a zone issue, retrying without explicitly specifying a zone will usually fix the issue. This is a helpful technique in the event of a zonal outage. Note that you cannot change the location of a job after it has started. If it is a streaming job, you will have to drain or cancel the pipeline first before launching it again. This applies to when you relaunch a job in the same region without the zone specified or if you choose to relaunch a job in an entirely different region. When thinking about the locations of your dataflow job, there are three elements to be aware. Your sources, your processing, and your sinks. You should always locate your resources in the same region. For an additional layer of reliability, you can also elect to use multi-regional sources and sinks. Services like Google Cloud Storage, BigQuery and PubSub provide geo-reductant options that make your data seamlessly accessible in multiple regions. Data flow processing can only occur in one region, but in the event of a regional outage, using multi-regional sources and sinks allows you to move your data processing to a different region without suffering from performance penalties. You should try to avoid any configurations that have critical cross-region dependencies.

## [video_transcript] Video QbAVtgKptJo
Source: https://www.youtube.com/watch?v=QbAVtgKptJo
Time: 113.22-135.22s | https://www.youtube.com/watch?v=QbAVtgKptJo&t=113s
ID: `dea319aa99fe701b` | Provenance: `whisper_hq`

If you have a pipeline that has a critical dependency on services from multiple regions, your pipeline is likely to be affected by a failure in any of those regions. For example, a pipeline that is reading from a cloud storage bucket in US central 1 and writing to a BigQuery table in US east 4 could go down if either one of those two regions are down.

