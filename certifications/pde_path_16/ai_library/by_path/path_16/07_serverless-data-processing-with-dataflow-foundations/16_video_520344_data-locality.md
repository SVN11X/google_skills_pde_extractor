# Data Locality

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520344` (kind: `video`, order: 16)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520344, https://www.youtube.com/watch?v=fFn2mf1TIrc

## [page] Security - Data Locality | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520344
ID: `72fb7897a83ae549` | Provenance: `extracted_page`

# Security - Data Locality | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520344

Previous

Mark as completed
Next

## [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 0.32-121.9s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=0s
ID: `2ab3f43a6e3344f3` | Provenance: `whisper_hq`

Hey there! My name is Omar Ismail, a solutions developer at Google Cloud. In this module, we talk about the different ways you can enhance security while running Dataflow. We discuss four security features in this module. Let us get started with data locality. Data locality ensures that all data and metadata stay in one region. When you launch a Dataflow job, A backend exists in a Google managed project that deploys and controls your pipeline. As we discussed in the IAM module, the Dataflow service account communicates between your project and the Dataflow backend. The Dataflow backend exists in a few regions across the globe and can be different from the region in which your workers run. What metadata is transferred between your project and the regional endpoint? There are regular health checks from the workers, workers requesting a work item, and the regional endpoint responding with a work item, the worker item status, and autoscaling events. Unexpected events are also transferred to the regional endpoint. For example, unhandled exceptions in user code, jobs that failed to launch because of permissions, worker item failures, and errors from another related system, such as Compute Engine. These items are stored at the regional endpoint and are visible to you on the Dataflow UI, along with any other info you see in the UI, such as pipeline parameter values, job name, job ID, and start time. There are a couple of reasons for specifying a regional endpoint. The first is to support your project's security and compliance needs. For example, if you work for a bank in certain countries, regulatory rules mandate that data does not leave the country of operation. These rules can be met by specifying the regional endpoint.

## [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 121.9-240.18s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=121s
ID: `aa237192c0f167f8` | Provenance: `whisper_hq`

You can also specify a regional endpoint to minimize network latency and network transport costs. If your pipeline sources, sinks, and staging locations are all in the same region, you will not be charged for network egress because all the info remains in the same region. If you have a pipeline with workers in North America Northeast and its regional endpoint is set to US Central 1, your network egress charge will increase because of the metadata that is transferred between your project and the regional endpoint. In the next couple of slides, we will show you how to specify the regional endpoint you want the dataflow service to run in. If you want to use a supported regional endpoint and have no zone preference within the region, Specify the region flag only. In this case, the regional endpoint automatically selects the best zone based on available capacity. In Apache Beam 2.15 and greater, specifying this flag is mandatory. If you need worker processing to occur in a specific zone of a region that has a regional endpoint, specify both region and worker zone flags. Use the region flag to specify the regional endpoint, and use the worker zone flag to specify the specific zone within that region. If you need worker processing to occur in a specific region that does not have a regional endpoint, specify both region and worker region flags. Use the region flag to specify the supported regional endpoint that is closest to the region where the worker processing must occur. Use worker region flag to specify a region where worker processing must occur. Compared to the scenarios on the two previous slides, specifying a different region for the regional endpoint and the worker has the potential to create greater latency.

## [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 240.18-251.96s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=240s
ID: `06209db5c5faa984` | Provenance: `whisper_hq`

It is important to note that even if no regional endpoint exists in a region you want your data to be kept in, only metadata is transferred. Your application data stays in that region.

