# Job Graph

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614222` (kind: `video`, order: 4)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614222, https://www.youtube.com/watch?v=de96TzefOjI

## [page] Monitoring - Job Graph | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614222
ID: `5305555140cb4519` | Provenance: `extracted_page`

# Monitoring - Job Graph | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614222

Previous

Mark as completed
Next

## [video_transcript] Video de96TzefOjI
Source: https://www.youtube.com/watch?v=de96TzefOjI
Time: 0.14-119.3s | https://www.youtube.com/watch?v=de96TzefOjI&t=0s
ID: `29003af7b10b2894` | Provenance: `whisper_hq`

Now let's focus on what we see on the job graph. In the middle of the page, we see a visual representation of the steps from my Beam code. I am running a batch pipeline that reads data from a BigQuery table, reshuffles it, and writes it to a cloud storage bucket in TensorFlow record format. The records are split across training, validation, and test sets. In Beam, some steps are made up of substeps. we can see these by expanding each step as this is a batch job steps are executed sequentially the next part should not start until the one before it finishes dataflow optimizes your pipeline for both streaming and batch pipelines part of the optimization includes fusing multiple steps in your pipeline into single steps if we press on any step we can see how dataflow splits each stage into a number of optimized stages some stages will be shared between different steps for example if i press on the record to example step and view its stages and then press on reshuffle results and view its stages we can see they share a common stage when that stage starts the ui will show both record to example and reshuffle results running if we were running a streaming job, all the stages and steps would run concurrently. Pressing on each step not only shows us the optimized stages, but also throughput info for each step across time. Below that, we see the total number of elements added and the estimated size. Another metric available at each step and sub-step is the wall time. This shows the total amount of time by the assigned workers to run each step. This can be a useful metric to look at when you want to see where your workers are spending the most amount of time. Eventually, the batch job will complete.

## [video_transcript] Video de96TzefOjI
Source: https://www.youtube.com/watch?v=de96TzefOjI
Time: 119.86-201.22s | https://www.youtube.com/watch?v=de96TzefOjI&t=119s
ID: `0add778b39146c78` | Provenance: `whisper_hq`

In batch jobs, as we are dealing with a known amount of data, jobs do get completed. Once a job finishes, all steps should be marked with a green checkmark, as shown here. If a job fails, The steps that failed will be shown in red with an error symbol. As streaming jobs process unbounded collections, there is no completion time for the job unless you cancel or drain it. Beam lets you set custom metrics for your pipeline. The metrics class has three methods that can be used. Counter, Distribution, and Gauge. The counter method lets you increment and decrement any variable or event you are interested in tracking. The distribution method is not a histogram, but tracks for you the count, minimum, maximum, and the mean. The gauge method lets you see the latest value of their variable you set it to track. Please review our public docs to see which custom metric types are supported in Dataflow. The Dataflow UI displays any custom metric on the right pane of the job graph page. For example, this is a pipeline run of the Beam Java word count example. On the Dataflow UI, we see the custom metrics associated with the job here. We count the number of empty lines and the length distribution of each line.

