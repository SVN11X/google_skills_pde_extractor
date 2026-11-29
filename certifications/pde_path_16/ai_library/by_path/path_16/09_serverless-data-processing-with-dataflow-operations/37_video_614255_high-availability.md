# High Availability

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614255` (kind: `video`, order: 37)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614255, https://www.youtube.com/watch?v=bPt-DWtFzr4

## [page] Reliability - High Availability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614255
ID: `9bd067a6a9bb7be0` | Provenance: `extracted_page`

# Reliability - High Availability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614255

Previous

Mark as completed
Next

## [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 0.21-103.77s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=0s
ID: `4a76353ed6073658` | Provenance: `whisper_hq`

In this final section, we will look at different high availability configurations for your data flow pipelines. This section only applies to streaming pipelines. High availability is a hard requirement for some use cases. If you are processing financial transactions or identifying cybersecurity threats in an event stream, there are very real external risks if your pipeline goes down. Your specific needs should be assessed when considering how to implement a highly available architecture of your own. when considering high availability you need to take three factors into considerations first downtime how much downtime can your application tolerate without breaking business continuity many organizations define recovery time objectives or rtos to articulate these upper levels second data loss how much of your data can your application afford to lose in the event of an outage et managers will often use the term recovery point objectives or rpos to describe this requirement third cost running in a highly available configuration doesn't come for free and it is important to consider how much your business is willing to pay to ensure that their data pipelines reach sufficient reliability standards now that we've discussed the consideration let's look at a couple of possible configurations on dataflow you can choose to make redundant sources that are available in multiple regions in this example architecture you can maintain two independent subscriptions in two different regions that are reading from the same topic. If a regional outage occurs, you can start a replacement pipeline in the second region and have the pipeline consume data from the backup subscription. If a region goes offline, you can

## [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 103.77-204.89s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=103s
ID: `ec0995a0b12554a1` | Provenance: `whisper_hq`

start a new pipeline in a different region immediately to continue processing. Your application might drop data in the process as the intermediate data in the original pipeline will be dropped. However, you can replay the backup subscription to an appropriate time to keep data loss at a minimum if you are coordinating PubSub snapshots between the two subscriptions. Using a multi-regional sync can also ensure that your new pipeline will be able to write to the sync without degraded latency. Downframe applications must know how to switch to the running pipeline's output. Since only the source data is duplicated, it is more cost-efficient than other alternative high-availability configurations. If your application cannot tolerate data loss, run duplicate pipelines in parallel in two different regions. Your pipelines will consume the same data from two different subscriptions, process data using workers in different regions, and write to multi-regional sinks in each location. This architecture provides geographical redundancy and fault tolerance. We have already discussed how PubSub's global architecture makes setting up redundant subscriptions in different regions really easy. Dataflow workers can only work in one zone per job. By running parallel pipelines in separate Google Cloud regions, you can isolate your jobs from failures that affect a single region. Using multi-regional storage locations for your data sinks is not a requirement, but provides you one extra degree of fault tolerance. Applications that read from the processed datasets must have a way to switch to the running pipeline's output. In the example above, we are running pipelines in two different continents, America and Europe.

## [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 204.89-245.49s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=204s
ID: `54c35cfe648d2723` | Provenance: `whisper_hq`

However, this would be the approach if you were running on the same continent but in different regions. For example, running redundant pipelines in US Central 1 and US East 1. This architecture basically offers you zero downtime, given you will have multiple instances of your pipeline running. Similarly, as your data is being processed in multiple regions, data loss is extremely unlikely. However, since you are duplicating resources across the entire stack, this approach is the most expensive high availability configuration. This is the end of this module. You should now be able to take snapshots of your data flow pipeline for disaster recovery requirements.

