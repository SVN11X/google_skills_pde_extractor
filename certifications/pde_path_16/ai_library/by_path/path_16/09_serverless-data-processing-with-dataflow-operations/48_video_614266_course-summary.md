# Course Summary

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614266` (kind: `video`, order: 48)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614266, https://www.youtube.com/watch?v=I5KljnQo2Ok

## [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614266
ID: `5f51a4d3a380b8e5` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614266

Previous

Mark as completed
Next

## [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 0.75-109.61s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=0s
ID: `f256aef1be7f41e4` | Provenance: `whisper_hq`

Congratulations! You've made it to the end of the operations course and the final installment of the Dataflow series. You're ready to build a modern data platform now. Before we do that, let's summarize the main concepts we covered in each of the modules in the operations course. We started this course with the walkthrough of the Dataflow monitoring experience. We learned how to use the jobs list page to filter for jobs that we wanted to monitor or investigate. We We looked at how the Job Graph, Job Info, and Job Metrics tabs collectively provide a comprehensive summary of your Dataflow job. Lastly, we learned how we can use Dataflow's integration with Metrics Explorer for creating alerting policies for Dataflow metrics. We explored two important integrations in the Dataflow operational toolkit, logging and error reporting. The Logging panel helps you sift through job and worker logs and provides a Diagnostics tab that surfaces errors. You can click through to the error reporting interface to investigate the frequency of these errors and examine the full stack traces of these errors. We use the monitoring, logging, and error reporting capabilities and incorporated them into our recommended troubleshooting workflow, which leverages Dataflow's integrated error reporting and jobs metrics tab. We then reviewed four common modes of failure for Dataflow, failure to build the pipeline, failure to start the pipeline on Dataflow, failure during pipeline execution, and performance issues. Performance is a key consideration for any data engineer operating a data processing system. In this module, we review how pipeline design can impact your performance. The topology, coders, windows, and logging that you implement can have adverse impacts on your pipeline performance

## [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 109.61-214.63s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=109s
ID: `1f9408cfcf9b3b82` | Provenance: `whisper_hq`

if not taken into careful consideration. The shape of your data, specifically if your key space is skewed, can cause worker imbalances and cause underutilization for your pipeline. Your Dataflow pipeline will interact with sources, sinks, and external systems. A well-tuned pipeline will take the limitations and constraints of these pieces into account. Lastly, Shuffle and Streaming Engine can help offload data storage from worker-attached disks onto a highly scalable backend that will deliver performance benefits to your pipeline. As your data requirements evolve, so do your Dataflow pipelines. A robust Dataflow architecture implements testing at various abstraction layers, starting with the do functions at the lowest level, then P transforms, then pipelines, and finally, for entire end-to-end systems. Dataflow's continuous integration, continuous deployment model requires using the direct runner to validate your pipeline in a local environment, followed by testing it on a production runner before it is pushed to production. Beam provides helpful functions like P assert, test pipeline, and test stream to help implement this testing architecture. Dataflow offers features such as update, drain, snapshots, and cancel so that you can adjust the deployment of your streaming pipelines as needed. Next, we discussed how to implement reliability best practices for your Dataflow pipelines. Monitoring dashboards and alerts can help notify you when your system is encountering a bottleneck. And using dead letter queues and error logging can prevent pipelines from going down when corrupted data enters the pipeline. Protecting your pipelines from zonal and regional outages require thoughtfulness about how you specify the location of your sources, sinks, and Dataflow job.

## [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 214.63-277.45s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=214s
ID: `7cc96ea694769864` | Provenance: `whisper_hq`

But data loss can be mitigated with PubSub and Dataflow snapshots. High availability can be implemented by running redundant pipelines in different zones or regions. Our last module covers flex templates, which makes it easy to share and standardize Dataflow pipelines for your organization. Templates allow you to call Dataflow pipelines by making an API call without the fuss of installing runtime dependencies in your development environment. Google offers a variety of templates directly in Cloud Console, which allows you to launch Dataflow jobs without writing a single line of code. Flex Templates offers advantages over classic Dataflow templates and are encouraged for all templating needs. To conclude, Dataflow offers a whole suite of features that makes it easy to manage your data processing system. This operational toolkit will help you focus your efforts on insights, not infrastructure, and ensure that you can spend your time creating value for your customers, not keeping the lights on. We're excited to see what your organization builds on Dataflow.

