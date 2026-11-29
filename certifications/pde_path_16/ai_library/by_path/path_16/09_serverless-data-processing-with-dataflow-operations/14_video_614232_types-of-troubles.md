# Types of troubles

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614232` (kind: `video`, order: 14)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614232, https://www.youtube.com/watch?v=65TdpfdySjA

## [page] Troubleshooting and Debug - Types of troubles | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614232
ID: `c79b767690a06626` | Provenance: `extracted_page`

# Troubleshooting and Debug - Types of troubles | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614232

Previous

Mark as completed
Next

## [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 1.04-106.48s | https://www.youtube.com/watch?v=65TdpfdySjA&t=1s
ID: `1c3f3ea833ec6281` | Provenance: `whisper_hq`

Let's move on to the different types of troubles seen in Dataflow pipelines. Typically, a failed or problematic Apache Beam pipeline run can be attributed to one of the following causes. 1. Graph or pipeline construction errors when building the job graph. 2. Errors in job validation by the Dataflow service. 3. Exceptions during pipeline execution. And finally, slow running pipelines or lack of output that affect the performance of the pipeline. Let's start by looking at the first type of trouble. These types of errors occur while Apache Beam is building your Dataflow pipeline and validating the Beam aspects as well as the input-output specifications of your pipeline. These errors can typically be reproduced using the direct runner and can be tested against using unit tests. Keep in mind that no job will be created on the Dataflow service if there is an error while building the pipeline. The example shown here depicts an error where the pipeline code is performing an illegal operation that is checked and caught while building the code on the Beam side. This message should be visible in the console or terminal window where you ran your Apache Beam pipeline. Let's move on to the second type of job troubles. Once the Dataflow service has received your pipeline's graph, the service will attempt to validate your job. This validation includes the following, making sure the service can access your job's associated cloud storage buckets for file staging and temporary output, checking the required permissions in your Google Cloud project, making sure the service can access input and output sources such as files. If your job fails the validation process, you'll see an error message in the data flow

## [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 106.48-213.5s | https://www.youtube.com/watch?v=65TdpfdySjA&t=106s
ID: `7a6c3782d160b46d` | Provenance: `whisper_hq`

monitoring interface, as well as in your console or terminal window if you are using blocking execution. The error displayed is an example of a situation in which the pipeline code passed its validation, but the pipeline was rejected by Dataflow due to lack of permissions in the project where the job was tried to run. These errors cannot be reproduced with the direct runner. They require the Dataflow runner and potentially the Dataflow service. To iterate quickly and protect against regression, build a small test that runs your pipeline or a fragment of it. Since the error does not depend on scale, running on a tiny amount of data so it isn't costly. Let's move on to the third type of job troubles. While your job is running, you may encounter errors or exceptions in your worker code. These errors generally mean that the do functions in your pipeline code have generated unhandled exceptions, which result in failed tasks in your Dataflow job. Exceptions in your user code are reported in the Dataflow monitoring interface. You can investigate these exceptions using the general troubleshooting workflow described in the beginning of this module. The above screenshot shows that using cloud logging to see the error from the Dataflow interface gives us a more detailed stack trace on the exception. Consider guarding against errors in your code by adding exception handlers. For example, if you'd like to drop elements that fail some custom input validation done in a Pardew, handle the exception within your DoFn and drop the elements or return it separately. More details on this can be found in the Best Practices module of the Developing Pipelines with Dataflow course. You can also track failing elements in a few different ways.

## [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 214.14-321.02s | https://www.youtube.com/watch?v=65TdpfdySjA&t=214s
ID: `54ae0303685d6d1f` | Provenance: `whisper_hq`

You can log the failing elements and check the output using cloud logging. You can check the Dataflow worker and worker startup logs for warnings or errors related to work item failures. And finally, you can have your PAR do write the failing elements to an additional output for later inspection. It is important to note that batch and streaming pipelines have different behaviors and handle exceptions differently. In batch pipelines, the Dataflow service retries failed tasks up to four times. In streaming pipelines, your failed job may stall indefinitely. You will need to use other signals to troubleshoot your job. High data freshness, job logs, cloud monitoring, metrics for pipeline progress, and error counts. Let's move on to the final type of job troubles. Multiple factors such as pipeline design, data shape, interactions with sources, sinks, and external systems can affect the performance of a pipeline. These will be covered in further detail in the performance module of this course. The user interface provides useful information to debug performance problems at a step level. Use the user interface to identify expensive steps. The step info section can provide useful information including wall time, input elements, input bytes, output elements, and output bytes. Wall time for a step provides the total approximate time spent across all threads in all workers on the following actions. initializing the step, processing data, shuffling data, and ending the step. The input element count is the approximate number of elements that the step received, and the estimated size provides the total volume of data that was received. Similarly, the output element count is the approximate number of elements produced by

## [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 321.02-336.94s | https://www.youtube.com/watch?v=65TdpfdySjA&t=321s
ID: `0a91485c4450922b` | Provenance: `whisper_hq`

the step, and the estimated size provides the total volume of data that was produced. This is the end of this module. You should now be able to use the structured approach to debug data flow pipelines and examine common causes for pipeline failures.

