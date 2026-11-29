# Troubleshooting workflow

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614231` (kind: `video`, order: 13)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614231, https://www.youtube.com/watch?v=OAuXXpTv4wY

## [page] Troubleshooting and Debug - Troubleshooting workflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614231
ID: `d107795040518025` | Provenance: `extracted_page`

# Troubleshooting and Debug - Troubleshooting workflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614231

Previous

Mark as completed
Next

## [video_transcript] Video OAuXXpTv4wY
Source: https://www.youtube.com/watch?v=OAuXXpTv4wY
Time: 0.16-118.63s | https://www.youtube.com/watch?v=OAuXXpTv4wY&t=0s
ID: `afc65507fda69178` | Provenance: `whisper_hq`

Hey there! My name is Omar Ismail, a Solutions Developer at Google Cloud. In this module, we learn how to troubleshoot and debug Dataflow pipelines. We will begin by looking at the general troubleshooting workflow for Dataflow. The general troubleshooting workflow involves two steps. First, checking for errors in the job, and second, looking for anomalies in the Job Metrics tab. Let us begin by looking at how to check for errors in a job. The most common first step is to look in the Dataflow jobs page and notice the status of the job in question. If the job is in the failed state, we can then click into the job and dive deeper into the root cause. It is also important to note that not all problematic jobs will be in a failed state. It is possible that certain problematic jobs are still in the running state. In the job graph view page, the most common place to look for errors is the error notification above the job graph. If the job failed then, you will also see the individual step in the job graph that failed. More detailed error messages can be found by expanding the logs section as shown below. Click the open icon to view the full logs in Cloud Logging. Job logging provides a simple UI to filter and search for logs within the job. The next part of this section involves looking for anomalies in the job using the Job Metrics tab. Data freshness and system latency are good indicators of the performance of a streaming data flow job. Increasing data freshness indicates that the pipeline workers are unable to keep up with the data being ingested into the pipeline. system latency indicates that a certain work item within the pipeline is taking a long time to get processed. For all dataflow jobs, the CPU utilization graph is a good indicator of the parallelism

## [video_transcript] Video OAuXXpTv4wY
Source: https://www.youtube.com/watch?v=OAuXXpTv4wY
Time: 118.63-134.07s | https://www.youtube.com/watch?v=OAuXXpTv4wY&t=118s
ID: `d5354e99d27f6ebd` | Provenance: `whisper_hq`

in a job and can also indicate if a job is CPU bound. The latter half of the CPU graph shown here is a good example of limited parallelism in a pipeline where only one or few workers have a high CPU utilization, with others close to zero.

