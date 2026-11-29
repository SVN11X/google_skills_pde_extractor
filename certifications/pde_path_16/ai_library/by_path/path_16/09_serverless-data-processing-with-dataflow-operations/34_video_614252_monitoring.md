# Monitoring

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614252` (kind: `video`, order: 34)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614252, https://www.youtube.com/watch?v=kEdN0I0xlCw

## [page] Reliability - Monitoring | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614252
ID: `b8789fa810662ab7` | Provenance: `extracted_page`

# Reliability - Monitoring | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614252

Previous

Mark as completed
Next

## [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 0.75-108.31s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=0s
ID: `122c4ddadea5dfe0` | Provenance: `whisper_hq`

Now, we will discuss how a good monitoring strategy can improve the reliability of your dataflow workloads. First, we start with a reminder that for batch jobs, tasks with failing items are retried up to four times. After four failures, the job will fail. As mentioned before, a batch job can be rerun with little fear of data loss or interruption of existing services, as long as it is rerun within a user-desired service-level objective, or SLO. For streaming pipelines, failing work items will be retried indefinitely. In the rest of this module, we will discuss techniques to prevent your streaming workloads from being stuck forever. Erroneous records may cause your pipeline to get stuck or fail outright. As described in previous modules, we highly recommend implementing a dead-letter queue and error logging to prevent these failure modes. This can help catch problems in user code or in data shapes. This code snippet shows an example of a pattern written in Java. There are a few things to note here. We wrap user code inside a process element function with a try-catch block. Inside of the catch block, we do not log every error or exception, as it may overwhelm the whole pipeline. Instead, we send the erroneous record to an alternative dead-letter sink. We use tuple tags so that we can write to multiple outputs in the resulting P collection. This helps us ride to downstream P-collections as well as send raw data to a persistent storage medium like BigQuery or Cloud Storage so that we can inspect them offline. To maximize the reliability of your workloads, it is essential to implement a robust monitoring and alerting strategy. Monitoring and alerting policies can help you catch issues with your data processing before they bring down production systems.

## [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 108.31-216.87s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=108s
ID: `c000a147bc2ed3b5` | Provenance: `whisper_hq`

It lets you combine different types of metrics and observe important service level indicators or SLIs of pipeline performance. If you are comparing those SLIs against acceptable threshold, monitoring can give you critical insights for early detection of potential issues. Dataflow provides a web-based monitoring interface that can be used to view and manage jobs. You can create metrics-based alerts with a couple of clicks. We've covered this in our monitoring module. In addition, Dataflow's integration cloud monitoring provides extensive flexibility for pipeline monitoring. You can collect custom metrics that point to health conditions that are relevant for your use case, like the number of erroneous records that have been detected. The possibilities are endless with data flows monitoring integration. For batch workloads, you might be interested in the overall runtime of your job. If the job runs on a recurring schedule, you might want to ensure that the job completes successfully within a given period of time some variance in pipeline execution time is expected across runs due to a variety of factors but if they are violating your service level objectives or slos you need to be notified right away with cloud monitoring you can track the elapsed time for a job and create an alert that goes off if the elapsed time exceeds a threshold that is equivalent to your slo this can be entirely done using its integration with dataflow For streaming pipelines, you want steady and sustained data processing. Datablo provides standard metrics like data freshness and system latency that make it easy to track whether your pipeline is falling behind. You can create an alert with a couple of clicks from the Dataflow monitoring UI that will

## [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 216.87-236.91s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=216s
ID: `430ec2c037de972d` | Provenance: `whisper_hq`

be triggered if these selected metrics fall behind a specified threshold. This is an example of a simple alerting policy. You can combine it with custom metrics or with other statistics to determine the failure condition that matters to your workload. These alerts are essential for improving the reliability posture of your dataflow pipelines.

