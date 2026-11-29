# Logging

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614227` (kind: `video`, order: 9)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614227, https://www.youtube.com/watch?v=t4wX59vIz8Q

## [page] Logging and Error Reporting - Logging | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614227
ID: `65ccf61722aa42dd` | Provenance: `extracted_page`

# Logging and Error Reporting - Logging | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614227

Previous

Mark as completed
Next

## [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 0.53-121.52s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=0s
ID: `5e55147c4ad0972d` | Provenance: `whisper_hq`

Hello there! My name is Omar Ismail, a solutions developer at Google Cloud. In this module, we learn about the logs panel at the bottom of the job graph and job metrics pages, as well as the centralized error reporting page. Let's get started with logging. I've created and cancelled a streaming pipeline that I designed not to work so we can see some error logs. I set the sync to a bucket I do not have access to. How can I get logging info about this job? Let's start by expanding the logs panel at the bottom of the page. The first tab is the job logs tab. These are messages that are from the Dataflow service. We can filter to show a minimum log level. For example, if I want to see logs with a severity of error and above, I would select error. If I am looking for a specific message, I can type it in the filter text box. The next tab I can click is the worker logs tab. Worker logs are from the VMs running the worker. Just like in the job logs tab, we can filter by log level and by message. If I want to see logs from a specific step or any of its sub-steps, I click on the sub-step or step in the jobs graph page. Here I have selected the write sharded bundles to temp file sub-step that is part of the TextIO.Write step. If I want to return to looking at the general logview, I click on the white space outside of the step. This returns us to the Worker Logs tab. We now move on to the Diagnostic tab. This tab shows the frequency of each error across time in your entire project, as well as when it was first seen and last seen. Clicking Clicking on the error takes you to the error reporting page, which provides more detailed information. We talk about the error reporting page in the next module.

## [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 121.52-233.0s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=121s
ID: `6819bb0bf7850d34` | Provenance: `whisper_hq`

Not only does the Diagnostic tab shows errors coming from user exceptions, it also provides job insights for you. During the pipeline's life, Dataflow analyzes the logs that are part of your job and highlights important ones in the Diagnostics tab. A few of these are listed on this slide. If the jar file provided to the worker were missing required classes, you will get a worker jar file misconfiguration error message. The diagnostic tab also shows if the worker VM had to kill a process or shut down due to the JVM crashing. If your code is running a step that is taking a long time to perform operations, you might see a lengthy operation message in the diagnostic tab. If the slow processing is due to a hotkey, then the diagnostic tab will show you that hotkey was detected. In streaming scenarios, your pipeline might fail to process if you are grouping a huge amount of data without using a combined transform, or are producing a large amount of data from a single input element. If this happens, the diagnostic tab will tell you that the commit key request exceeds the size limit. Finally, if there was a high rate of log messages from the job and some of them were not sent to cloud logging, throttling logger worker will appear in your diagnostic tab. In this example, I have a batch job that failed. Upon checking the diagnostic tab, I can see that the JVM crashed due to memory pressure. Without sifting through the logs, I can find the cause of failure just by looking at the diagnostic tab. If your pipeline reads from or loads data into BigQuery, there is one more tab that can be viewed. This is the BigQuery jobs tab, and it can be used for troubleshooting and monitoring BigQuery jobs that are part of your pipeline. This tab will appear if you are using Beam 2.24

## [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 233.0-348.36s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=233s
ID: `15118ef8cb4b66c5` | Provenance: `whisper_hq`

and larger and have the BigQuery admin role. Your Beam code can either read an entire BigQuery table or issue a query to read parts of a table. When the former is used, BigQuery exports the table as a JSON file to GCS using an extract job. When the latter is used, BigQuery exports the selected rows as JSON files to GCS, using a query job. If either of the two read methods are used, they will appear in the BigQuery jobs tab. The BigQuery I.O. supports two methods of inserting data into BigQuery. Load jobs and streaming inserts. By default, the BigQuery I.O. uses load jobs when you sync bounded P collections and streaming inserts when you sync unbounded P collections. only low jobs will appear in the BigQuery jobs tab. Let's look at a batch job that read and wrote data using BigQuery. The pipeline I ran read from a BigQuery table with stats on tornadoes, computed the number of tornadoes in each month, and outputted the results to a different BigQuery table. The pipeline read from BigQuery using an extract job and wrote to BigQuery using a low job. Let's view them in the BigQuery jobs tab. First, select the location to pull BQ jobs from. BigQuery jobs run in the same location as the dataset they read from or write to. Let's retrieve the jobs. Depending on how many BigQuery jobs the pipeline ran, it may take a few minutes to retrieve the job list. As my job was quick, the jobs are retrieved almost immediately. As we can see, the pipeline ran two BigQuery jobs. The extract job read the BigQuery table and exported the results to GCS, and the load job wrote to BigQuery via GCS as well. If I want more detailed information about each job, I can press on the command line button, and a popup window will appear showing a gcloud command to run.

## [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 349.16-385.24s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=349s
ID: `ce66fb8ffe27636b` | Provenance: `whisper_hq`

Let us run it in Cloud Shell, and view the results. Some of the statistics available are the destination URI, the table we are reading from, and the length of time the job took to run. We can also see how many bytes were read, the timeline of the job, and if it ran in a BigQuery reservation.

