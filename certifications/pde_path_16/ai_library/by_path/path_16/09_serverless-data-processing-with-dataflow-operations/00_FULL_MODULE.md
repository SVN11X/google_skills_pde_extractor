# 09. Serverless Data Processing with Dataflow: Operations

- Path: `16` | Module ID: `course_templates_264`
- Submodules: 49 | Total chunks: 194

## Tabla de contenidos

- 00. Serverless Data Processing with Dataflow: Operations (`overview`, 1 chunks)
- 01. Course Introduction (`video`, 3 chunks)
- 02. Job List (`video`, 3 chunks)
- 03. Job Info (`video`, 2 chunks)
- 04. Job Graph (`video`, 3 chunks)
- 05. Job Metrics (`video`, 5 chunks)
- 06. Metrics Explorer (`video`, 3 chunks)
- 07. Quiz (`quiz`, 1 chunks)
- 08. Additional Resources (`document`, 2 chunks)
- 09. Logging (`video`, 5 chunks)
- 10. Error Reporting (`video`, 2 chunks)
- 11. Quiz (`quiz`, 1 chunks)
- 12. Additional Resources (`document`, 2 chunks)
- 13. Troubleshooting workflow (`video`, 3 chunks)
- 14. Types of troubles (`video`, 5 chunks)
- 15. Quiz (`quiz`, 1 chunks)
- 16. Serverless Data Processing with Dataflow - Monitoring, Logging and Error Reporting for Dataflow Jobs (`lab`, 10 chunks)
- 17. Additional Resources (`document`, 2 chunks)
- 18. Pipeline Design (`video`, 3 chunks)
- 19. Data Shape (`video`, 3 chunks)
- 20. Source,  Sinks & external systems (`video`, 3 chunks)
- 21. Shuffle and streaming engine (`video`, 3 chunks)
- 22. Quiz (`quiz`, 1 chunks)
- 23. Additional Resources (`document`, 2 chunks)
- 24. Testing and CI/CD Overview (`video`, 4 chunks)
- 25. Unit Testing (`video`, 5 chunks)
- 26. Integration Testing (`video`, 3 chunks)
- 27. Artifact Building (`video`, 2 chunks)
- 28. Deployment (`video`, 9 chunks)
- 29. Quiz (`quiz`, 1 chunks)
- 30. Serverless Data Processing with Dataflow - Testing with Apache Beam (Java) (`lab`, 19 chunks)
- 31. Serverless Data Processing with Dataflow - Testing with Apache Beam (Python) (`lab`, 20 chunks)
- 32. Additional Resources (`document`, 2 chunks)
- 33. Introduction to Reliability (`video`, 3 chunks)
- 34. Monitoring (`video`, 4 chunks)
- 35. Geolocation (`video`, 3 chunks)
- 36. Disaster Recovery (`video`, 5 chunks)
- 37. High Availability (`video`, 4 chunks)
- 38. Quiz (`quiz`, 1 chunks)
- 39. Additional Resources (`document`, 2 chunks)
- 40. Classic templates (`video`, 2 chunks)
- 41. Flex templates (`video`, 3 chunks)
- 42. Using flex templates (`video`, 3 chunks)
- 43. Google-provided templates (`video`, 3 chunks)
- 44. Quiz (`quiz`, 1 chunks)
- 45. Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Java) (`lab`, 10 chunks)
- 46. Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Python) (`lab`, 10 chunks)
- 47. Additional Resources (`document`, 2 chunks)
- 48. Course Summary (`video`, 4 chunks)

## 00. Serverless Data Processing with Dataflow: Operations (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/264

### [page] Serverless Data Processing with Dataflow: Operations
Source: https://www.skills.google/paths/16/course_templates/264
ID: `7329ca4618090176` | Provenance: `extracted_page`

# Serverless Data Processing with Dataflow: Operations

Origen: https://www.skills.google/paths/16/course_templates/264

Course

# Serverless Data Processing with Dataflow: Operations

14 hours 45 minutes

Advanced

Updated 6 months ago

Start

316

In the last installment of the Dataflow course series, we will introduce the components of the Dataflow operational model. We will examine tools and techniques for troubleshooting and optimizing pipeline performance. We will then review testing, deployment, and reliability best practices for Dataflow pipelines. We will conclude with a review of Templates, which makes it easy to scale Dataflow pipelines to organizations with hundreds of users. These lessons will help ensure that your data platform is stable and resilient to unanticipated circumstances.

Earn a badge today!

## 01. Course Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614219, https://www.youtube.com/watch?v=J4Zc2VFFNR0

### [page] Introduction - Course Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614219
ID: `f85a91ad0c8a362e` | Provenance: `extracted_page`

# Introduction - Course Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614219

Previous

Mark as completed
Next

### [video_transcript] Video J4Zc2VFFNR0
Source: https://www.youtube.com/watch?v=J4Zc2VFFNR0
Time: 0.24-112.0s | https://www.youtube.com/watch?v=J4Zc2VFFNR0&t=0s
ID: `e57cf6cbad6a8801` | Provenance: `whisper_hq`

Hi, and welcome to the third installment of the Dataflow series, Dataflow Operations. My name is Mehran Nazeer, and I'm a product manager with Google Cloud Dataflow. You have arrived at the final course of the Dataflow course series, which seeks to provide you all of the skills needed to build your modern data platform on Dataflow. In the foundations course, we learned about the building blocks of Dataflow, including Shuffle, Streaming Engine, flexible resource scheduling, and Beam portability. We also covered horizontal integrations with Dataflow, including IAM, quotas, and security features. We then moved to developing pipelines, which explored how you can turn your business logic into a Dataflow pipeline. We re-examined the building blocks of the Beam SDK, introduced advanced features like state and timers, reviewed best practices, and concluded with the deep dive on SQL, DataFrames, and Notebooks. In the last installment of the Dataflow course series, we will introduce the components of the Dataflow operational model. These lessons will help ensure that your data platform is stable and resilient to unanticipated circumstances. Let's review the outline for the Dataflow operations course. First, we'll explore Dataflow monitoring, which includes a walkthrough of the various screens of the Dataflow console experience. Next, we'll discuss the logging and error reporting integrations, a critical piece of the Dataflow operations stack. We will review our recommended approach for troubleshooting and debugging Dataflow pipelines, then explore common causes for pipeline errors. From there, we will do a thorough examination of performance optimization techniques for Dataflow pipelines. This module will help you get the most out of your Dataflow jobs.

### [video_transcript] Video J4Zc2VFFNR0
Source: https://www.youtube.com/watch?v=J4Zc2VFFNR0
Time: 112.0-154.95s | https://www.youtube.com/watch?v=J4Zc2VFFNR0&t=112s
ID: `b3f4be3c61be7fb3` | Provenance: `whisper_hq`

We will discuss testing and continuous integration, continuous deployment, otherwise known as CICD, with Dataflow, which will help you safely test and roll out changes to your pipelines. We will move on to reliability with Dataflow pipelines and discuss methods for building systems that are resilient to corrupted data and data center outages. The final module of this course will cover Flex Templates, a feature that helps data engineering teams standardize and reuse Dataflow pipeline code. Many operational challenges can be solved with Flex Templates. We will conclude the course with the recap of all the key lessons from the modules. Let's get started.

## 02. Job List (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614220, https://www.youtube.com/watch?v=iJtZcQ8PqV4

### [page] Monitoring - Job List | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614220
ID: `e3385da5f753b106` | Provenance: `extracted_page`

# Monitoring - Job List | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614220

Previous

Mark as completed
Next

### [video_transcript] Video iJtZcQ8PqV4
Source: https://www.youtube.com/watch?v=iJtZcQ8PqV4
Time: 0.34-155.58s | https://www.youtube.com/watch?v=iJtZcQ8PqV4&t=0s
ID: `ac214ec48f2bec16` | Provenance: `whisper_hq`

Hey there! My name is Omar Ismail, a solutions developer at Google Cloud. You have launched your Apache Beam pipeline onto Dataflow, and now you want to view its usage. What monitoring resources exist? There is a Dataflow monitoring page which you will learn to use for both batch and streaming jobs. Dataflow also integrates with Cloud Monitoring. Cloud Monitoring is mostly used as a backend to build the Dataflow UI, and you can use it as well to build your own custom dashboards. Let's start by looking at the job list page in Dataflow. This is the first page you see when you visit Dataflow. The job list page shows all the jobs that have run over the last 30 days. If we click on the running button, we see only the jobs that are running. In my project, I currently have two. If we toggle back to show all jobs and enable sorting, the columns become sortable. For example, I can sort by the start time or by pipeline status. Let's switch off sorting and view how filtering works. Click into the filter text box and you can choose any of the columns to filter by. I am going to select status and that shows me all the available statuses. Let me select all the ones that failed. I can use more than one filter, and set its relationship to the previous one. AND is implied by default, so if you want your condition to be an OR, you'll need to select the OR option. I am not going to set an OR, instead I'm going to filter by name, and find jobs that have the word Wikipedia in them. Imagine a use case where you want to check the status of all of your failed jobs that ran with the word wikipedia in them instead of having to add that filter every time you can bookmark that link and revisit those

### [video_transcript] Video iJtZcQ8PqV4
Source: https://www.youtube.com/watch?v=iJtZcQ8PqV4
Time: 155.58-182.58s | https://www.youtube.com/watch?v=iJtZcQ8PqV4&t=155s
ID: `92fee5d9b61040fd` | Provenance: `whisper_hq`

jobs every time if i take the link in the url copy it open a new tab and then paste and go we can see that it takes us back to the filtered view that we had. We can then go ahead and add the link as a bookmark.

## 03. Job Info (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614221, https://www.youtube.com/watch?v=IfzjMEWu-No

### [page] Monitoring - Job Info | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614221
ID: `3c7ea89f31dd840b` | Provenance: `extracted_page`

# Monitoring - Job Info | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614221

Previous

Mark as completed
Next

### [video_transcript] Video IfzjMEWu-No
Source: https://www.youtube.com/watch?v=IfzjMEWu-No
Time: 0.32-33.48s | https://www.youtube.com/watch?v=IfzjMEWu-No&t=0s
ID: `59ac6dbce155047e` | Provenance: `whisper_hq`

Now that we have seen where all the dataflow jobs are listed, let us explore how we can monitor one job. The first page you see when you click on a job is the job graph page. Let's go over what we see on the screen. To the right, we have the job info panel. This shows basic metadata about the job, such as the regional endpoint being used, the worker location, and the encryption type. Below that, we see the number of resources that are in use, and below that, we see the parameters used to run the pipeline.

## 04. Job Graph (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614222, https://www.youtube.com/watch?v=de96TzefOjI

### [page] Monitoring - Job Graph | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614222
ID: `5305555140cb4519` | Provenance: `extracted_page`

# Monitoring - Job Graph | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614222

Previous

Mark as completed
Next

### [video_transcript] Video de96TzefOjI
Source: https://www.youtube.com/watch?v=de96TzefOjI
Time: 0.14-119.3s | https://www.youtube.com/watch?v=de96TzefOjI&t=0s
ID: `29003af7b10b2894` | Provenance: `whisper_hq`

Now let's focus on what we see on the job graph. In the middle of the page, we see a visual representation of the steps from my Beam code. I am running a batch pipeline that reads data from a BigQuery table, reshuffles it, and writes it to a cloud storage bucket in TensorFlow record format. The records are split across training, validation, and test sets. In Beam, some steps are made up of substeps. we can see these by expanding each step as this is a batch job steps are executed sequentially the next part should not start until the one before it finishes dataflow optimizes your pipeline for both streaming and batch pipelines part of the optimization includes fusing multiple steps in your pipeline into single steps if we press on any step we can see how dataflow splits each stage into a number of optimized stages some stages will be shared between different steps for example if i press on the record to example step and view its stages and then press on reshuffle results and view its stages we can see they share a common stage when that stage starts the ui will show both record to example and reshuffle results running if we were running a streaming job, all the stages and steps would run concurrently. Pressing on each step not only shows us the optimized stages, but also throughput info for each step across time. Below that, we see the total number of elements added and the estimated size. Another metric available at each step and sub-step is the wall time. This shows the total amount of time by the assigned workers to run each step. This can be a useful metric to look at when you want to see where your workers are spending the most amount of time. Eventually, the batch job will complete.

### [video_transcript] Video de96TzefOjI
Source: https://www.youtube.com/watch?v=de96TzefOjI
Time: 119.86-201.22s | https://www.youtube.com/watch?v=de96TzefOjI&t=119s
ID: `0add778b39146c78` | Provenance: `whisper_hq`

In batch jobs, as we are dealing with a known amount of data, jobs do get completed. Once a job finishes, all steps should be marked with a green checkmark, as shown here. If a job fails, The steps that failed will be shown in red with an error symbol. As streaming jobs process unbounded collections, there is no completion time for the job unless you cancel or drain it. Beam lets you set custom metrics for your pipeline. The metrics class has three methods that can be used. Counter, Distribution, and Gauge. The counter method lets you increment and decrement any variable or event you are interested in tracking. The distribution method is not a histogram, but tracks for you the count, minimum, maximum, and the mean. The gauge method lets you see the latest value of their variable you set it to track. Please review our public docs to see which custom metric types are supported in Dataflow. The Dataflow UI displays any custom metric on the right pane of the job graph page. For example, this is a pipeline run of the Beam Java word count example. On the Dataflow UI, we see the custom metrics associated with the job here. We count the number of empty lines and the length distribution of each line.

## 05. Job Metrics (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614223, https://www.youtube.com/watch?v=c-yufsjsoSA

### [page] Monitoring - Job Metrics | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614223
ID: `174a3226ff16d02d` | Provenance: `extracted_page`

# Monitoring - Job Metrics | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614223

Previous

Mark as completed
Next

### [video_transcript] Video c-yufsjsoSA
Source: https://www.youtube.com/watch?v=c-yufsjsoSA
Time: 0.05-117.25s | https://www.youtube.com/watch?v=c-yufsjsoSA&t=0s
ID: `f68b239ca93348c9` | Provenance: `whisper_hq`

The other page available on the Dataflow UI is the Job Metrics tab. This shows us time series data for our job. This page varies between batch and streaming. Let's look at the job metrics for the BigQuery to TensorFlow Records batch pipeline we ran earlier. The first graph shows the number of workers that ran across the lifetime of the job with autoscaling enabled. At certain points during the job, we can see that the Dataflow service decided that more workers were needed to increase the job throughput. The green line shows how many workers are needed and the blue line shows the current number of workers. There will be a small time gap between the two as each new worker needs time to spin up and for work to be assigned to it. The second graph shows the throughput for each substep versus time. Recall that your beam steps are made up of substeps, and here we see the throughput of each one. In the job graph tab, we discussed how batch pipelines do not run all the steps concurrently. We can see that on this graph here. The first hump shows the records being read, and the second one shows the records being partitioned and saved to Google Cloud Storage. The third graph shows each CPU's utilization percentage. In our job run, we see that all workers reach near 100% CPU utilization. A healthy pipeline should have all the workers running at around the same CPU utilization rate. If you see that a couple of your workers are running at 100% and the rest of the workers have low utilization, your pipeline is likely unhealthy and suffering from an uneven distribution of workload. Some beam operations, like group-by-key, cannot be split across workers. Each worker will be assigned a range of keys to group. If your data is heavily skewed, one worker

### [video_transcript] Video c-yufsjsoSA
Source: https://www.youtube.com/watch?v=c-yufsjsoSA
Time: 117.25-232.36s | https://www.youtube.com/watch?v=c-yufsjsoSA&t=117s
ID: `aa4fcc52e76546f8` | Provenance: `whisper_hq`

could end up doing all the work while the others do nothing. On the CPU utilization graph, we see this as a couple of workers having a high CPU utilization while the others have low CPU utilization. The last graph in batch pipelines is the worker error log count. As the name suggests, this shows the number of log entries from the workers that had a level of error. In batch jobs, if processing an element fails four times in a row, the whole batch pipeline fails. Let us now look at a streaming pipeline's job metrics page. This is for a pipeline I ran that reads from PubSub and syncs to BigQuery. Just like batch pipelines, there are graphs for autoscaling, throughput, CPU utilization, and worker error lock count. In addition to these graphs, there are a few graphs for streaming jobs. Let us start with the first two, the data freshness and system latency graphs. These graphs are great to measure the health of a streaming pipeline. The data freshness graph shows the difference between real time and the output watermark. The output watermark is a timestamp where any timestamp prior to the watermark is nearly guaranteed to have been processed. For example, if the current time is 9.26am and the data freshness graph's value at that time is 6 minutes, that means that all elements with a timestamp of 9.20am or earlier have arrived and have been processed by the pipeline. The system latency graph shows how long it takes elements to go through the pipeline. If the pipeline is blocked at any stage, the latency will increase. For example, imagine our pipeline reads from PubSub, does some beam transformation on the elements, then syncs them into Spanner. Suddenly, Spanner goes down for 5 minutes.

### [video_transcript] Video c-yufsjsoSA
Source: https://www.youtube.com/watch?v=c-yufsjsoSA
Time: 232.36-344.08s | https://www.youtube.com/watch?v=c-yufsjsoSA&t=232s
ID: `e4e95cc3c98da689` | Provenance: `whisper_hq`

When this happens, PubSub won't receive confirmation from Dataflow that an element has been sunk into Spanner. confirmation is needed for PubSub to delete that element. As there is no confirmation, the system latency and data freshness graphs will both rise to 5 minutes. Once the Spanner service comes back, all the elements will be written into Spanner and Dataflow will confirm that with PubSub, returning the system latency and data freshness graphs to normal. In addition to the data freshness and system latency graphs, streaming jobs can also have an input and output metrics at the bottom of the metrics page. Input metrics and output metrics are displayed if your streaming data flow job has read or written records using PubSub. In my case, I only had PubSub as an input so I can only see input metrics. If I have more than one PubSub source or sink, I can view the metrics of any one of them by clicking on the drop down and choosing the PubSub source or sink I want. In my case, I only have one PubSub source, and that is my subscription, named DataFlowFun. The first graph we talk about is the request per second graph. Request per seconds is the rate of API requests to read or write data by the source or sink over time. If this rate drops to zero, or decreases significantly for an extended period relative to your expected behavior, then the pipeline might be blocked performing certain operations or there is no data to read. If this happens, you should review steps that have a high system watermark to see where the blockage is happening. Also, examine the worker logs for errors or indications that slow processing is occurring. The second graph is the response errors per seconds by error type graph. Response

### [video_transcript] Video c-yufsjsoSA
Source: https://www.youtube.com/watch?v=c-yufsjsoSA
Time: 344.08-451.72s | https://www.youtube.com/watch?v=c-yufsjsoSA&t=344s
ID: `fc5dc3ffd2e1ef75` | Provenance: `whisper_hq`

errors per second by type error is the rate of failed API requests to read or write data by the source or sync over time. If errors occur frequently and repeatedly, see what they are and cross-reference them to the specific error code documentation on PubSub error codes. For all pipelines, you can restrict the timeline for the graphs and logs using the time selector tool. Right now, I have a job that has been running for a few hours. How do I focus on a specific time interval. This is where the time selector tool comes in and I'll show you how to use it. Open the time selector tool by pressing on the button showing the current time range selected. This will open a drop down menu. You can select a time range for the charts and logs ranging from hours to the maximum lifetime of the pipeline. You can even choose a custom time range by setting the start and end time you want to view. Let's click the max time for the pipeline to see how the graphs change across the pipelines entire time, and press apply to see the change. Keep an eye on the data freshness and system latency graphs. At the beginning of our run, the pipeline had a lot of data to read. If I bring the cursor near the peak of the data freshness graph, we can see the pipeline was approximately 16 hours behind wall time when it started. This is because I first sent data to a PubSub subscription for 16 hours before starting the pipeline. If I want to zoom into a specific time period from the graph, I press on the start point I am interested in and drag and hold to the end of the time period I am interested in. Once I release the pointer, all the graphs will be zoomed in to the time range highlighted. If I want to exit the zoomed view, I press on the reset zoom button at the top.

## 06. Metrics Explorer (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614224, https://www.youtube.com/watch?v=sUaiJ_SnfMc

### [page] Monitoring - Metrics Explorer | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614224
ID: `5fb01de350f19645` | Provenance: `extracted_page`

# Monitoring - Metrics Explorer | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614224

Previous

Mark as completed
Next

### [video_transcript] Video sUaiJ_SnfMc
Source: https://www.youtube.com/watch?v=sUaiJ_SnfMc
Time: 0.34-101.7s | https://www.youtube.com/watch?v=sUaiJ_SnfMc&t=0s
ID: `31ba24b0950343a8` | Provenance: `whisper_hq`

We've explored the Dataflow UI and its monitoring capabilities, let's look at how Cloud Monitoring Metrics Explorer can be used with Dataflow. Cloud Monitoring Metrics Explorer is the sink into which all the Dataflow metrics we've seen are exported. You can explore Dataflow metrics using the Metrics Explorer and build custom dashboards to view them. The available metrics range from plotting the job status to custom metrics that you create. Here is an example of a custom dashboard using cloud monitoring. This dashboard shows the data watermark lag across all pipelines that start with a specific name. What other metrics can be used? It depends on what you want to measure. Some metrics that can be used are shown on this page. For example, if you want to see if your job failed, set isFailed to greater than zero and filter by job name. If you want to see if a dependency is failing, set up a counter to measure the number of times the dependency is called and plot the results using the user counter metric. You may have noticed that most of the graphs we looked at had a create alerting policy button. Cloud monitoring gives you the ability to create alerts and be notified when a certain metric crosses a specific threshold. Where can this be useful? In streaming pipelines, if an element fails to get processed, it is retried indefinitely. Streaming pipelines have no concept of failure unless you specifically cancel or drain the job you can catch indefinite retries by setting an alert if system latency increases over a predefined value every time an alert is triggered an incident and a corresponding event are created if you specified a notification mechanism in the alert such as an email or sms you will also

### [video_transcript] Video sUaiJ_SnfMc
Source: https://www.youtube.com/watch?v=sUaiJ_SnfMc
Time: 101.7-128.2s | https://www.youtube.com/watch?v=sUaiJ_SnfMc&t=101s
ID: `1c8840e7d4b7f0c3` | Provenance: `whisper_hq`

receive a notification the alerting policies provided are on a per pipeline basis but you can build your own custom alerting policy grouping more than one pipeline using cloud monitoring This is the end of this module. You should now be able to navigate the Dataflow job details UI, interpret job metric graphs to diagnose pipeline regressions, and set up alerts on Dataflow jobs using cloud monitoring.

## 07. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614225

### [page] Monitoring - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614225
ID: `733082de8f17f228` | Provenance: `extracted_page`

# Monitoring - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614225

### Quiz

Previous

Next

## 08. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614226

### [page] Monitoring - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614226
ID: `ec6cba58f9a045c2` | Provenance: `extracted_page`

# Monitoring - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614226

Download document

Previous

Next

### [recovered_document] document: 614226
Source: https://www.skills.google/paths/16/course_templates/264/documents/614226
ID: `ea9036975bcf6d23` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Guides
●
Building production-ready data pipelines using Dataﬂow:
monitoring
Reference
●
Using the Dataﬂow monitoring UI
●
Using Cloud Monitoring

## 09. Logging (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614227, https://www.youtube.com/watch?v=t4wX59vIz8Q

### [page] Logging and Error Reporting - Logging | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614227
ID: `65ccf61722aa42dd` | Provenance: `extracted_page`

# Logging and Error Reporting - Logging | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614227

Previous

Mark as completed
Next

### [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 0.53-121.52s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=0s
ID: `5e55147c4ad0972d` | Provenance: `whisper_hq`

Hello there! My name is Omar Ismail, a solutions developer at Google Cloud. In this module, we learn about the logs panel at the bottom of the job graph and job metrics pages, as well as the centralized error reporting page. Let's get started with logging. I've created and cancelled a streaming pipeline that I designed not to work so we can see some error logs. I set the sync to a bucket I do not have access to. How can I get logging info about this job? Let's start by expanding the logs panel at the bottom of the page. The first tab is the job logs tab. These are messages that are from the Dataflow service. We can filter to show a minimum log level. For example, if I want to see logs with a severity of error and above, I would select error. If I am looking for a specific message, I can type it in the filter text box. The next tab I can click is the worker logs tab. Worker logs are from the VMs running the worker. Just like in the job logs tab, we can filter by log level and by message. If I want to see logs from a specific step or any of its sub-steps, I click on the sub-step or step in the jobs graph page. Here I have selected the write sharded bundles to temp file sub-step that is part of the TextIO.Write step. If I want to return to looking at the general logview, I click on the white space outside of the step. This returns us to the Worker Logs tab. We now move on to the Diagnostic tab. This tab shows the frequency of each error across time in your entire project, as well as when it was first seen and last seen. Clicking Clicking on the error takes you to the error reporting page, which provides more detailed information. We talk about the error reporting page in the next module.

### [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 121.52-233.0s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=121s
ID: `6819bb0bf7850d34` | Provenance: `whisper_hq`

Not only does the Diagnostic tab shows errors coming from user exceptions, it also provides job insights for you. During the pipeline's life, Dataflow analyzes the logs that are part of your job and highlights important ones in the Diagnostics tab. A few of these are listed on this slide. If the jar file provided to the worker were missing required classes, you will get a worker jar file misconfiguration error message. The diagnostic tab also shows if the worker VM had to kill a process or shut down due to the JVM crashing. If your code is running a step that is taking a long time to perform operations, you might see a lengthy operation message in the diagnostic tab. If the slow processing is due to a hotkey, then the diagnostic tab will show you that hotkey was detected. In streaming scenarios, your pipeline might fail to process if you are grouping a huge amount of data without using a combined transform, or are producing a large amount of data from a single input element. If this happens, the diagnostic tab will tell you that the commit key request exceeds the size limit. Finally, if there was a high rate of log messages from the job and some of them were not sent to cloud logging, throttling logger worker will appear in your diagnostic tab. In this example, I have a batch job that failed. Upon checking the diagnostic tab, I can see that the JVM crashed due to memory pressure. Without sifting through the logs, I can find the cause of failure just by looking at the diagnostic tab. If your pipeline reads from or loads data into BigQuery, there is one more tab that can be viewed. This is the BigQuery jobs tab, and it can be used for troubleshooting and monitoring BigQuery jobs that are part of your pipeline. This tab will appear if you are using Beam 2.24

### [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 233.0-348.36s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=233s
ID: `15118ef8cb4b66c5` | Provenance: `whisper_hq`

and larger and have the BigQuery admin role. Your Beam code can either read an entire BigQuery table or issue a query to read parts of a table. When the former is used, BigQuery exports the table as a JSON file to GCS using an extract job. When the latter is used, BigQuery exports the selected rows as JSON files to GCS, using a query job. If either of the two read methods are used, they will appear in the BigQuery jobs tab. The BigQuery I.O. supports two methods of inserting data into BigQuery. Load jobs and streaming inserts. By default, the BigQuery I.O. uses load jobs when you sync bounded P collections and streaming inserts when you sync unbounded P collections. only low jobs will appear in the BigQuery jobs tab. Let's look at a batch job that read and wrote data using BigQuery. The pipeline I ran read from a BigQuery table with stats on tornadoes, computed the number of tornadoes in each month, and outputted the results to a different BigQuery table. The pipeline read from BigQuery using an extract job and wrote to BigQuery using a low job. Let's view them in the BigQuery jobs tab. First, select the location to pull BQ jobs from. BigQuery jobs run in the same location as the dataset they read from or write to. Let's retrieve the jobs. Depending on how many BigQuery jobs the pipeline ran, it may take a few minutes to retrieve the job list. As my job was quick, the jobs are retrieved almost immediately. As we can see, the pipeline ran two BigQuery jobs. The extract job read the BigQuery table and exported the results to GCS, and the load job wrote to BigQuery via GCS as well. If I want more detailed information about each job, I can press on the command line button, and a popup window will appear showing a gcloud command to run.

### [video_transcript] Video t4wX59vIz8Q
Source: https://www.youtube.com/watch?v=t4wX59vIz8Q
Time: 349.16-385.24s | https://www.youtube.com/watch?v=t4wX59vIz8Q&t=349s
ID: `ce66fb8ffe27636b` | Provenance: `whisper_hq`

Let us run it in Cloud Shell, and view the results. Some of the statistics available are the destination URI, the table we are reading from, and the length of time the job took to run. We can also see how many bytes were read, the timeline of the job, and if it ran in a BigQuery reservation.

## 10. Error Reporting (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614228, https://www.youtube.com/watch?v=1cERq7EI5-A

### [page] Logging and Error Reporting - Error Reporting | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614228
ID: `c00ff88351b9e373` | Provenance: `extracted_page`

# Logging and Error Reporting - Error Reporting | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614228

Previous

Mark as completed
Next

### [video_transcript] Video 1cERq7EI5-A
Source: https://www.youtube.com/watch?v=1cERq7EI5-A
Time: 0.21-73.51s | https://www.youtube.com/watch?v=1cERq7EI5-A&t=0s
ID: `afcbb5225d4d14c0` | Provenance: `whisper_hq`

Now let's talk about the error reporting page. In the last module, we showed the different types of tabs available in the Logs pane. One of them was the Diagnostic tab, which shows you a list of frequently occurring errors for your job. Pressing on the error takes you to the error reporting page. Error reporting aggregates and displays errors produced in your running cloud services. For Dataflow, error reporting shows you your most frequent or new errors that occur across all the Dataflow pipelines in your project. you can see how many times the error occurred across a specific time frame by pressing on the different time ranges on the top right. You can view the jobs where the error occurred. We can see the error occurred in a couple of Dataflow jobs that I ran. If we scroll down, we can see the full stack trace for the error. If your company has an issue tracker, you can link this error reporting page to it by pasting your issue tracker link here. Once you've seen an error and have it handled. You can change its status from open to either acknowledged, resolved, or muted. This is the end of this module. You should now be able to use the data flow logs and diagnostic widgets to troubleshoot pipeline issues.

## 11. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614229

### [page] Logging and Error Reporting - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614229
ID: `34df93f5f675652c` | Provenance: `extracted_page`

# Logging and Error Reporting - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614229

### Quiz

Previous

Next

## 12. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614230

### [page] Logging and Error Reporting - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614230
ID: `85758b83c41bdd11` | Provenance: `extracted_page`

# Logging and Error Reporting - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614230

Download document

Previous

Next

### [recovered_document] document: 614230
Source: https://www.skills.google/paths/16/course_templates/264/documents/614230
ID: `7994e5a9dd5e1f75` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Reference
●
Logging pipeline messages

## 13. Troubleshooting workflow (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614231, https://www.youtube.com/watch?v=OAuXXpTv4wY

### [page] Troubleshooting and Debug - Troubleshooting workflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614231
ID: `d107795040518025` | Provenance: `extracted_page`

# Troubleshooting and Debug - Troubleshooting workflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614231

Previous

Mark as completed
Next

### [video_transcript] Video OAuXXpTv4wY
Source: https://www.youtube.com/watch?v=OAuXXpTv4wY
Time: 0.16-118.63s | https://www.youtube.com/watch?v=OAuXXpTv4wY&t=0s
ID: `afc65507fda69178` | Provenance: `whisper_hq`

Hey there! My name is Omar Ismail, a Solutions Developer at Google Cloud. In this module, we learn how to troubleshoot and debug Dataflow pipelines. We will begin by looking at the general troubleshooting workflow for Dataflow. The general troubleshooting workflow involves two steps. First, checking for errors in the job, and second, looking for anomalies in the Job Metrics tab. Let us begin by looking at how to check for errors in a job. The most common first step is to look in the Dataflow jobs page and notice the status of the job in question. If the job is in the failed state, we can then click into the job and dive deeper into the root cause. It is also important to note that not all problematic jobs will be in a failed state. It is possible that certain problematic jobs are still in the running state. In the job graph view page, the most common place to look for errors is the error notification above the job graph. If the job failed then, you will also see the individual step in the job graph that failed. More detailed error messages can be found by expanding the logs section as shown below. Click the open icon to view the full logs in Cloud Logging. Job logging provides a simple UI to filter and search for logs within the job. The next part of this section involves looking for anomalies in the job using the Job Metrics tab. Data freshness and system latency are good indicators of the performance of a streaming data flow job. Increasing data freshness indicates that the pipeline workers are unable to keep up with the data being ingested into the pipeline. system latency indicates that a certain work item within the pipeline is taking a long time to get processed. For all dataflow jobs, the CPU utilization graph is a good indicator of the parallelism

### [video_transcript] Video OAuXXpTv4wY
Source: https://www.youtube.com/watch?v=OAuXXpTv4wY
Time: 118.63-134.07s | https://www.youtube.com/watch?v=OAuXXpTv4wY&t=118s
ID: `d5354e99d27f6ebd` | Provenance: `whisper_hq`

in a job and can also indicate if a job is CPU bound. The latter half of the CPU graph shown here is a good example of limited parallelism in a pipeline where only one or few workers have a high CPU utilization, with others close to zero.

## 14. Types of troubles (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614232, https://www.youtube.com/watch?v=65TdpfdySjA

### [page] Troubleshooting and Debug - Types of troubles | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614232
ID: `c79b767690a06626` | Provenance: `extracted_page`

# Troubleshooting and Debug - Types of troubles | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614232

Previous

Mark as completed
Next

### [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 1.04-106.48s | https://www.youtube.com/watch?v=65TdpfdySjA&t=1s
ID: `1c3f3ea833ec6281` | Provenance: `whisper_hq`

Let's move on to the different types of troubles seen in Dataflow pipelines. Typically, a failed or problematic Apache Beam pipeline run can be attributed to one of the following causes. 1. Graph or pipeline construction errors when building the job graph. 2. Errors in job validation by the Dataflow service. 3. Exceptions during pipeline execution. And finally, slow running pipelines or lack of output that affect the performance of the pipeline. Let's start by looking at the first type of trouble. These types of errors occur while Apache Beam is building your Dataflow pipeline and validating the Beam aspects as well as the input-output specifications of your pipeline. These errors can typically be reproduced using the direct runner and can be tested against using unit tests. Keep in mind that no job will be created on the Dataflow service if there is an error while building the pipeline. The example shown here depicts an error where the pipeline code is performing an illegal operation that is checked and caught while building the code on the Beam side. This message should be visible in the console or terminal window where you ran your Apache Beam pipeline. Let's move on to the second type of job troubles. Once the Dataflow service has received your pipeline's graph, the service will attempt to validate your job. This validation includes the following, making sure the service can access your job's associated cloud storage buckets for file staging and temporary output, checking the required permissions in your Google Cloud project, making sure the service can access input and output sources such as files. If your job fails the validation process, you'll see an error message in the data flow

### [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 106.48-213.5s | https://www.youtube.com/watch?v=65TdpfdySjA&t=106s
ID: `7a6c3782d160b46d` | Provenance: `whisper_hq`

monitoring interface, as well as in your console or terminal window if you are using blocking execution. The error displayed is an example of a situation in which the pipeline code passed its validation, but the pipeline was rejected by Dataflow due to lack of permissions in the project where the job was tried to run. These errors cannot be reproduced with the direct runner. They require the Dataflow runner and potentially the Dataflow service. To iterate quickly and protect against regression, build a small test that runs your pipeline or a fragment of it. Since the error does not depend on scale, running on a tiny amount of data so it isn't costly. Let's move on to the third type of job troubles. While your job is running, you may encounter errors or exceptions in your worker code. These errors generally mean that the do functions in your pipeline code have generated unhandled exceptions, which result in failed tasks in your Dataflow job. Exceptions in your user code are reported in the Dataflow monitoring interface. You can investigate these exceptions using the general troubleshooting workflow described in the beginning of this module. The above screenshot shows that using cloud logging to see the error from the Dataflow interface gives us a more detailed stack trace on the exception. Consider guarding against errors in your code by adding exception handlers. For example, if you'd like to drop elements that fail some custom input validation done in a Pardew, handle the exception within your DoFn and drop the elements or return it separately. More details on this can be found in the Best Practices module of the Developing Pipelines with Dataflow course. You can also track failing elements in a few different ways.

### [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 214.14-321.02s | https://www.youtube.com/watch?v=65TdpfdySjA&t=214s
ID: `54ae0303685d6d1f` | Provenance: `whisper_hq`

You can log the failing elements and check the output using cloud logging. You can check the Dataflow worker and worker startup logs for warnings or errors related to work item failures. And finally, you can have your PAR do write the failing elements to an additional output for later inspection. It is important to note that batch and streaming pipelines have different behaviors and handle exceptions differently. In batch pipelines, the Dataflow service retries failed tasks up to four times. In streaming pipelines, your failed job may stall indefinitely. You will need to use other signals to troubleshoot your job. High data freshness, job logs, cloud monitoring, metrics for pipeline progress, and error counts. Let's move on to the final type of job troubles. Multiple factors such as pipeline design, data shape, interactions with sources, sinks, and external systems can affect the performance of a pipeline. These will be covered in further detail in the performance module of this course. The user interface provides useful information to debug performance problems at a step level. Use the user interface to identify expensive steps. The step info section can provide useful information including wall time, input elements, input bytes, output elements, and output bytes. Wall time for a step provides the total approximate time spent across all threads in all workers on the following actions. initializing the step, processing data, shuffling data, and ending the step. The input element count is the approximate number of elements that the step received, and the estimated size provides the total volume of data that was received. Similarly, the output element count is the approximate number of elements produced by

### [video_transcript] Video 65TdpfdySjA
Source: https://www.youtube.com/watch?v=65TdpfdySjA
Time: 321.02-336.94s | https://www.youtube.com/watch?v=65TdpfdySjA&t=321s
ID: `0a91485c4450922b` | Provenance: `whisper_hq`

the step, and the estimated size provides the total volume of data that was produced. This is the end of this module. You should now be able to use the structured approach to debug data flow pipelines and examine common causes for pipeline failures.

## 15. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614233

### [page] Troubleshooting and Debug - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614233
ID: `d488b0f06dbc0370` | Provenance: `extracted_page`

# Troubleshooting and Debug - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614233

### Quiz

Previous

Next

## 16. Serverless Data Processing with Dataflow - Monitoring, Logging and Error Reporting for Dataflow Jobs (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/264/labs/614234

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `a2b6f9a1c11e92c3` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614234

#### Checkpoints

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Create an alerting policy.
- Perform simple troubleshooting for pipelines.
- See how the Diagnostic and BQ tabs work.
- Explore the Error Reporting page.

### Prerequisites

Basic familiarity with Python.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `993093399914a8ea` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `840cbaaac46254ab` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

## Task 1. Create virtual environment and install dependencies

1. Create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

## Task 2. Create alerting policy

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `3b47025b84a750a9` | Provenance: `extracted_page`

In this section, you will create an alert policy that gets triggered when the condition is met.

1. From the left navigation pane, navigate to **Monitoring** > **Alerting**.
2. On the Alerting page, click on **+ CREATE POLICY**.
3. Click on **Select a metric** dropdown and deselect **Active**.

a. Type **Dataflow Job** in filter by resource and metric name and click on **Dataflow Job > Job**. Select `Failed` and click **Apply**.

b. Set **Rolling windows** to 2 mins and **Rolling windows function** to `Sum`.

c. Click **Next**. Set **0** as your **Threshold value**.
4. Click on the **NEXT** button to go to the **Configure notifications and finalize alert** step.
5. On the form that loads, click on the **Notification Channels** drop-down menu, and click on **MANAGE NOTIFICATION CHANNELS**.

This opens a new window that lists the supported notification channel types.

6. Scroll down to the row that says **Email** and click on **ADD NEW** on the far right.

a. For **Email Address**, enter your personal email address.

**Note:** 
   The Google Skills student account email will not work as it is a temporary account.

b. For **Display Name**, enter `Qwiklabs Student`.

c. Click on **Save**. You can now close this window and go back to the previous **Create alerting policy** window.
7. Click on the refresh icon to the left of **MANAGE NOTIFICATION CHANNELS**.
8. Next, click on the **Notification Channels** drop-down menu again. This time you should see the display name of the student account you just added.
9. Check the checkbox to the left of the name **Qwiklabs Student** and click **OK**.
10. Enter `Failed Dataflow Job` as the **Alert Name** in the textbox.
11. Click **Next** again.
12. Review the alert and click **Create Policy**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `6678f73669322d72` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Create Alerting Policy

## Task 3. Failure starting the pipeline on Dataflow

1. Review the code for your pipeline below:

import argparse
import logging
import argparse, logging, os
import apache\_beam as beam
from apache\_beam.io import WriteToText
from apache\_beam.options.pipeline\_options import PipelineOptions
class ReadGBK(beam.DoFn):
def process(self, e):
k, elems = e
for v in elems:
logging.info(f"the element is {v}")
yield v
def run(argv=None):
parser = argparse.ArgumentParser()
parser.add\_argument(
'--output', dest='output', help='Output file to write results to.')
known\_args, pipeline\_args = parser.parse\_known\_args(argv)
read\_query = """(
SELECT
version,
block\_hash,
block\_number
FROM
`bugquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 1
LIMIT
1000000 )
UNION ALL (
SELECT
version,
block\_hash,
block\_number
FROM
`bigquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 2
LIMIT
1000 ) ;"""
p = beam.Pipeline(options=PipelineOptions(pipeline\_args))
(p
| 'Read from BigQuery' >> beam.io.ReadFromBigQuery(query=read\_query, use\_standard\_sql=True)
| "Add Hotkey" >> beam.Map(lambda elem: (elem["version"], elem))
| "Groupby" >> beam.GroupByKey()
| 'Print' >> beam.ParDo(ReadGBK())
| 'Sink' >> WriteToText(known\_args.output))
result = p.run()
if \_\_name\_\_ == '\_\_main\_\_':
logger = logging.getLogger().setLevel(logging.INFO)
run()

2. In **Cloud Shell**, open a new file named `my_pipeline.py`. Copy and paste the code from above into this file and save it, using your preferred text editor (the example below refers to Vim):

vi my\_pipeline.py

3. After you paste the code into the file, be sure to save it.
4. Run the command below to create a storage bucket:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `90ef53f8aa3d7eb8` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

5. Next, you will attempt to launch the pipeline using the command below (note that the command will fail):

# Attempt to launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

The above command to launch the pipeline will fail with a stacktrace similar to the one shown in the screenshot below:

This failure is on the Beam end. In the code, we specify `WriteToText(known_args.output)`.
Since we did not pass in the --output flag, the code did not pass Beam validation, and was not able to launch in Dataflow. As this did not reach Dataflow, no job ID is associated with this launch operation. This means you should not get any alert email in your inbox.

Click *Check my progress* to verify the objective.
Failure starting the pipeline on Dataflow

## Task 4. Invalid BigQuery table

In this section, you try to launch the pipeline again with the required **--output** flag. While this does succeed in launching the Dataflow pipeline, the job will fail after a few minutes because we intentionally add an invalid BigQuery table. This should trigger the alerting policy and result in an alert email being sent.

1. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `bfc2a7dbf218511c` | Provenance: `extracted_page`

**Note:** Sometimes, the region your lab is in might have limited resource availability. If running the above script returns a `ZONE_RESOURCE_POOL_EXHAUSTED` error try changing the request by adding this line to change your resource request to a configuration that often has less demand:
`--worker_disk_type=compute.googleapis.com/projects/${PROJECT_ID}/zones/<YOUR-CURRENT-ZONE>/diskTypes/pd-standard`

2. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
3. Click **Jobs**.
4. Click on the Dataflow job listed on that page.

If you wait for about four minutes, you will see that the job fails. This triggers the alerting policy and you can look in your email inbox to view the alert email.

5. Below the Dataflow pipeline job graph, you will see the **Logs** panel. Click **Show**. This will expose the following tabs: **Jobs logs**, **Worker logs**, **Diagnostics**, **BigQuery jobs** and **Data Sampling**.
6. Click on the **Job logs** tab and explore the log entries.
7. Next, click on the **Worker logs** tab and explore those logs as well.

**Note:** 
You will notice that the logs can be expanded when you click on them.
Logs that get repeated can appear in the **Diagnostics** tab.

8. When you click on the **Diagnostics** tab, you will see a clickable link.
9. Click on it and this takes you to the Error Reporting page. This shows us an expanded view of the error. Looking at the stack trace, you will see the issue: a typo in the pipeline code!

In the code, **bigquery** is intentionally misspelled as **bugquery**, so this fails the Dataflow job and triggers the alerting policy to send an email. In the next section, you will fix the code and relaunch the pipeline.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `46c0e36f93e0074e` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Invalid BigQuery table

## Task 5. Too much logging

1. Using a text editor (such as Vim or your preferred editor), open the `my_pipeline.py` file and fix the code by replacing `bugquery` with `bigquery`.

**Note:** 
   In the code, you will find the misspelled **bugquery** in the **SELECT** statement as `bugquery-public-data.crypto_bitcoin.transactions`. Change it to `bigquery-public-data.crypto_bitcoin.transactions`.
2. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner

The pipeline will take about seven minutes to complete.

3. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
4. Click **Jobs**. When you click on this new job, in the job graph page on the far right you should see **Job status** as `succeeded`. If the job is not complete, please wait for it to complete and succeed.
5. Expand on the **Logs** at the bottom and review the logs in the **Worker logs** tab.

In the **Worker logs** tab, you will see log entries with the format `the element is {'version' : ....... }`, as shown in the screenshot below:

These entries are being logged because of the following line in the pipeline code:

logging.info(f"the element is {v}")

6. Click on the **Diagnostics** tab and you will see a message about throttling logs.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `5ced98247e1d2733` | Provenance: `extracted_page`

7. Click on it and navigate to the **Error Reporting** page. Excessive logging is raised as a job insight, with a public doc link showing what the issue is.

The simple fix to this issue would be to remove the logging line of code from your pipeline code and rerun the dataflow pipeline. Upon completion, you should no longer see the same message in the **Diagnostics** tab.

**Note:** You are not required to rerun this pipeline in order to complete this lab.

8. Go back to the Dataflow Jobs page by clicking the back button on your browser.
9. Under the expanded logs panel, click on the **BigQuery jobs** tab. From the **Data Location** drop-down menu, select us (multiple regions in United States) and click on **Load BigQuery jobs**. Then click **Confirm**.

You will see two jobs listed that were part of the pipeline.

10. Click on **Command line** on the far right of the first job, and, on the pop-up, click on **Run in Cloud Shell**.

This will paste the command in your Cloud Shell. Make sure to run the command.

11. The output of the command shows the file locations used to read/write to BigQuery, their size, and how long the job took. If a BigQuery job has failed, this would be the place to look for the cause of failure.

Click *Check my progress* to verify the objective.
Too much logging

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `d0f5bf0376b5d813` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 17. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614235

### [page] Troubleshooting and Debug - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614235
ID: `debd0b8b8b544834` | Provenance: `extracted_page`

# Troubleshooting and Debug - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614235

Download document

Previous

Next

### [recovered_document] document: 614235
Source: https://www.skills.google/paths/16/course_templates/264/documents/614235
ID: `dde84398dba14e71` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Reference
●
Troubleshooting your pipeline
●
Common error guidance

## 18. Pipeline Design (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614236, https://www.youtube.com/watch?v=4bV0pNalCB0

### [page] Performance - Pipeline Design | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614236
ID: `c6df94c67fd1baab` | Provenance: `extracted_page`

# Performance - Pipeline Design | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614236

Previous

Mark as completed
Next

### [video_transcript] Video 4bV0pNalCB0
Source: https://www.youtube.com/watch?v=4bV0pNalCB0
Time: 0.82-138.3s | https://www.youtube.com/watch?v=4bV0pNalCB0&t=0s
ID: `5b2221de0af04885` | Provenance: `whisper_hq`

Hi, I'm Ajay. I'm a strategic cloud engineer at Google. In this module, we'll discuss performance considerations we should be aware of while developing batch and streaming pipelines in Dataflow. We will begin with some general pipeline design considerations. Then we will discuss effects of data shape on performance of a pipeline. Next, we'll see impact of external systems on a Dataflow pipeline. In the end, we'll wrap up this section with insights of dataflow-specific performance optimization options. Let's begin with Overview of Pipeline Design Decisions Which Impacts Performance of a Pipeline. We might sometimes underestimate simple considerations that are critical to a pipeline's performance. Filtering data early might be considered one such option. it is recommended to place transformations that reduce the volume of data as high up on the graph as possible this includes placing them above window operations even though the window transformation itself does nothing more than tag element in preparation for the next aggregation step in the dag choose coders that provide good performance for example in the java sdk do not use serializable coder choose a more efficient coder for example protocoder or schemas protip encoding and decoding are a large source of overhead in a pipeline thus if you have large block but only need to read part of it you could selectively decode just that part for example using protobufs field mask type may be an option to just do that So instead of parsing full blob to proto and then extracting a key to groupby, you could just read the key. If your pipeline has large window aggregating large volume of data, you can create window plus combine before the main sliding window to reduce the volume of elements to be processed by the main window.

### [video_transcript] Video 4bV0pNalCB0
Source: https://www.youtube.com/watch?v=4bV0pNalCB0
Time: 138.3-269.48s | https://www.youtube.com/watch?v=4bV0pNalCB0&t=138s
ID: `0ef6dabc544dd85a` | Provenance: `whisper_hq`

Runners may support fusion as part of graph optimization. Such optimizations can include fusing multiple steps or transforms in your pipeline's execution graph into a single phase. There are few cases in your pipeline where you may want to prevent the Dataflow service for performing fusion optimizations. Before we discuss graph optimizations further, let's first understand what a fan-out transformation is. In a fan-out transformation, a single element can output hundreds or thousands of times as many elements for example in this diagram a single input element given and value 1 outputs multiple output elements the primary example where fusion is not desirable is in large fan-out transforms where a single element can output hundreds or thousands of times as many elements you can insert a reshuffle after your first power do the data for service never fuses power to operation across an aggregation alternatively you can pass your intermediate p collection as a side input to another power do the data for service always materializes side inputs this will also prevent fusion one of the common service ticket resolutions for performance comes from that old favorite too much logging in the data flow runner logs are sent from all workers to a central location in stack driver thousands of machines all pushing hundreds of logs per second can cause massive back pressure log dot info should be almost always be avoided against pre-collection element granularity this will rarely be useful in logs log dot error should also be carefully considered using a dead letter pattern followed by a count per window of five minutes may be better suited for reporting data errors

## 19. Data Shape (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614237, https://www.youtube.com/watch?v=Rr0MNKbrstg

### [page] Performance - Data Shape | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614237
ID: `22a8debb3469093e` | Provenance: `extracted_page`

# Performance - Data Shape | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614237

Previous

Mark as completed
Next

### [video_transcript] Video Rr0MNKbrstg
Source: https://www.youtube.com/watch?v=Rr0MNKbrstg
Time: 0.69-136.25s | https://www.youtube.com/watch?v=Rr0MNKbrstg&t=0s
ID: `72f267badb733790` | Provenance: `whisper_hq`

In this section, we will discuss the effects of data shape on a pipeline's performance. Unique characteristics of data you are processing also affect the performance of data flow pipelines. For example, data skew often results in unbalanced data processing. As discussed in the Serverless Data Processing with Data Flow course, operations like group by key merge multiple P collections into one. during a group by key or combine operation keys will be shuffled to workers all values related to one key will be sent to the same machine throughout the process this can be a problem when the data you are processing is skewed for example columns used as keys that are nullable often end up being hotkeys to mitigate the hotkey issue we can use one of the following three techniques. The first one is to use the helper API with fanout. This allows for the definition of intermediate workers before the final combine step. Another similar API is with hotkey fanout. It is available for combine per key and allows for a function to determine intermediate steps. Using data flow shuffle for batch or streaming services also alleviates this issue. The Dataflow shuffle or streaming service offloads the shuffle operation to a backend service. This means that shuffle operation is not constrained by resources available on a single worker machine. The Dataflow service makes it easier to detect and surface hotkeys. To do so, set hotkey logging enabled flag to true. Enabling this flag will print specific keys that are bottleneck which can help Dataflow developers to implement custom logic for those specific keys. Without the flag, Dataflow service will print if they think they detected a hotkey but cannot reveal what the key is. Keyspace used in your pipeline also has an

### [video_transcript] Video Rr0MNKbrstg
Source: https://www.youtube.com/watch?v=Rr0MNKbrstg
Time: 136.25-211.97s | https://www.youtube.com/watch?v=Rr0MNKbrstg&t=136s
ID: `7bcbe4815fd248cf` | Provenance: `whisper_hq`

impact on its performance. For example, the maximum amount of parallelism is determined by the number of keys. More machines will not be able to do any more work if your key space is limited. Below are some general guidelines regarding key space. Too few keys is bad. It's hard to share workload and per key ordering will keep performance if your pipeline key space is limited. Too many keys can also lead to issues. It can be bad too. Overhead starts to creep in if your key space is very large. If the key space is very large, consider using hashes separating keys out internally. This is especially useful if keys carry date-time information. In this case, you can reuse processing keys from the past that are no longer active, essentially for free. Pro tip, if windows are distinct, the window can be added as part of the key to shard work across more workers. adding the window to the key improves the ability of the system to parallelize processing since those keys can now be processed in parallel on different machines since they are now recognized as unrelated.

## 20. Source,  Sinks & external systems (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614238, https://www.youtube.com/watch?v=6wxDRex1EZ0

### [page] Performance - Source,  Sinks & external systems | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614238
ID: `c9c40fb0362de0c8` | Provenance: `extracted_page`

# Performance - Source,  Sinks & external systems | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614238

Previous

Mark as completed
Next

### [video_transcript] Video 6wxDRex1EZ0
Source: https://www.youtube.com/watch?v=6wxDRex1EZ0
Time: 0.69-133.69s | https://www.youtube.com/watch?v=6wxDRex1EZ0&t=0s
ID: `1663d77927dacb4c` | Provenance: `whisper_hq`

In this section, we'll discuss the impact of external systems on a Dataflow pipeline. In the Dataflow service, most sources and syncs abstract the user from the need to deal with read-stage parallelism. Sometimes, this hides underlying issues that impact a pipeline's performance. For example, if you're reading gzip files via TextIO, gzip files can't be read in parallel. a single thread will deal with each file. This will have three negative effects. First one is that only one machine can do the read IO operation. After the read stage, all few stages will need to run on the same worker that read the data. In any shuffle stage, a single machine will need to push all the data from the file to all other machines. This single host network becomes the bottleneck. switch to uncompressed files while using text IO or switch to compressed Aero format. Beam runners are designed to be able to rapidly chew through parallel work, pin up many threads across many machines to achieve this goal. This can easily swamp an external system. This is an issue for both batch and streaming pipelines. The effect on the external system are often more pronounced in batch or during backlog processing in a streaming pipeline. To alleviate this issue, make use of a batch mechanism in the call to external system. And use a mechanism like group into batches, transforms, or start bundle and finish bundle. You should also provision external services to handle the peak volume of the data flow pipeline. While working in cloud, it's sometimes easy to forget the impact of the simple choices we make while developing applications. Co-location is one such aspect. Using services and resources from same region usually means relatively lower latency for inter-service communication. This lower latency may result

### [video_transcript] Video 6wxDRex1EZ0
Source: https://www.youtube.com/watch?v=6wxDRex1EZ0
Time: 133.69-145.69s | https://www.youtube.com/watch?v=6wxDRex1EZ0&t=133s
ID: `0b049625bd150480` | Provenance: `whisper_hq`

in significant performance gains, especially when the pipeline involves significant interaction with external services like BigQuery, Bigtable, or any other service outside of Dataflow.

## 21. Shuffle and streaming engine (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614239, https://www.youtube.com/watch?v=1K-9PTUn8qQ

### [page] Performance - Shuffle and streaming engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614239
ID: `85a02f6805b4081b` | Provenance: `extracted_page`

# Performance - Shuffle and streaming engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614239

Previous

Mark as completed
Next

### [video_transcript] Video 1K-9PTUn8qQ
Source: https://www.youtube.com/watch?v=1K-9PTUn8qQ
Time: 0.34-121.82s | https://www.youtube.com/watch?v=1K-9PTUn8qQ&t=0s
ID: `6092cda85f19a14a` | Provenance: `whisper_hq`

Now, let's explore some Dataflow-specific performance optimization options. Dataflow Shuffle is the base operation behind Dataflow Transforms such as GroupByKey, CoGroupByKey, and Combine. The Dataflow Shuffle operation partitions and groups data by key in a scalable, efficient, and fault-tolerant manner. Currently, Dataflow uses a shuffle implementation that runs entirely on worker virtual machines and consumes worker CPU, memory, and persistent disk storage. The service-based Dataflow shuffle feature available for batch pipelines only moves the shuffle operation out of the worker into the Dataflow service backend. The service-based Dataflow shuffle has the following benefits. faster execution time of batch pipelines for majority of job types. A reduction in consumed CPU, memory and persistent disk storage resources on the worker VMs. It also results in better auto scaling since VMs no longer hold any shuffle data and can therefore be scaled down earlier. It also gives better fault tolerance. An unhealthy VM holding Dataflow Shuffle data will not cause the entire job to fail as would happen if not using the feature. Dataflow Shuffle and the Streaming Engine feature offloads the Windows state storage operation from persistent disks attached to workers to a backend service. It also implements an efficient shuffle for streaming cases. The Dataflow Shuffle service is applicable to batch pipelines while the Streaming Engine service is built for streaming pipelines. No code changes are required to get the benefit of these features. Worker nodes continue running your user code that implement data transforms and transparently communicate with the streaming or shuffle engine to store the pipeline state.

### [video_transcript] Video 1K-9PTUn8qQ
Source: https://www.youtube.com/watch?v=1K-9PTUn8qQ
Time: 121.82-144.94s | https://www.youtube.com/watch?v=1K-9PTUn8qQ&t=121s
ID: `d19af75ef3f322b2` | Provenance: `whisper_hq`

Many scalability and auto scaling issues can be resolved by enabling shuffle and streaming engine for your batch and streaming pipelines respectively. This is the end of this NERD module. You should now be able to understand performance considerations for pipelines and consider how the shape of your data can affect pipeline performance.

## 22. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614240

### [page] Performance - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614240
ID: `e06dbde3ea0b8759` | Provenance: `extracted_page`

# Performance - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614240

### Quiz

Previous

Next

## 23. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614241

### [page] Performance - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614241
ID: `5df28d9008a81623` | Provenance: `extracted_page`

# Performance - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614241

Download document

Previous

Next

### [recovered_document] document: 614241
Source: https://www.skills.google/paths/16/course_templates/264/documents/614241
ID: `83a93622295fc6e7` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Guides
●
Building production-ready data pipelines using Dataﬂow:
planning data pipelines

## 24. Testing and CI/CD Overview (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614242, https://www.youtube.com/watch?v=kA3LO8Cr13M

### [page] Testing and CI/CD - Testing and CI/CD Overview | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614242
ID: `59f1671df2315f25` | Provenance: `extracted_page`

# Testing and CI/CD - Testing and CI/CD Overview | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614242

Previous

Mark as completed
Next

### [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 0.0-105.9s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=0s
ID: `0656f2d49997ef15` | Provenance: `whisper_hq`

Hi, my name is Vince Gonzalez, and I'm a data engineer with Google Cloud. This module will introduce frameworks and features available to streamline your CICD workflow for data flow pipelines. In this module, we'll cover an overview of testing in CICD. We'll discuss unit testing your beam pipelines, integration tests, artifact building, and considerations around deploying your pipelines. Let's get into the overview. you. Software engineers are no stranger to application life cycle management. After all, that's how we keep applications fresh and up to date. Dataflow pipelines are no different. Dataflow pipelines are authored according to well-understood best practices within software engineering. First, Dataflow pipelines need a comprehensive testing strategy. So we should be implementing unit tests, integration tests, and end-to-end tests to ensure that our pipeline behaves as we expect. The approach to development should also be well-structured. A haphazard rollout can result in corrupted data being written to the sink or disruptions to your downstream applications. Finally, data engineers should strive to validate changes made to pipeline logic and have a rollback plan if there's a bad release. While all these considerations are similar to general application development, there are some key differences to point out. Data pipelines often aggregate data, and this makes them stateful in that they must accumulate the result of some aggregation over time. This means that if you need to update your pipeline, you need to consider any state that may exist in the pipeline you're updating. We'll discuss this in more detail later, but when you change your pipeline, you'll need to account for existing state as well as any changes to the pipeline logic and topology.

### [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 105.9-213.24s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=105s
ID: `baa0d380b2769bf4` | Provenance: `whisper_hq`

Changes you make need to be compatible with the pipeline you're updating. If they're not, you might have to devise alternate migration strategies that might require reprocessing data. If you do roll out a bad configuration, you could be dealing with more than just an unpleasant experience for end users. If your pipeline makes non-identity side effects to external systems, you'll have to account for those effects after a rollback. This raises the stakes for ensuring safe releases. Now that we understand some of the challenges that come with testing and deploying data processing applications, let's take a look at what testing and CI-CD look like with Beam and Dataflow. Testing in Beam is well summed up by this diagram. You can read this from the center out, starting with the Beam pipeline itself and some handcrafted test inputs, then moving to other P-Transforms and Dufun subclasses before considering integration testing, testing, which involve real data sources and sinks. So let's talk about unit tests. All pipelines revolve around transforms, and the lowest level we typically deal with in Beam is the Dufun. Since these are essentially functions, we validate their behavior with unit tests that operate on input data sets. They produce output data sets that we validate with assertions. Similarly, we can provide test inputs the entire pipeline, which might include our Dufunds as well as other P-Transforms and Dufund subclasses. We also assert that the results of the entire pipeline are what we expect. For system integration tests, we incorporate a small amount of test data using the actual IOs. This should be a small amount of data since our goal is to ensure the interaction with the IOs produces the expected results.

### [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 213.24-328.4s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=213s
ID: `c2405861ea9dfaec` | Provenance: `whisper_hq`

Finally, end-to-end tests use a full testing dataset, which is more representative of the data our pipeline will see in production. Whatever tooling you're using in your CI-CD testing environment, you'll make use of the direct runner, which runs on your local machine, and your production runners, which run on the cloud service of your choice, like Dataflow. The direct runner will be used for local development, unit tests, and small integration tests with your data sources. use your production runner when it's time to do larger integration tests and when you want to test performance and when you want to test pipeline deployment and rollback more broadly the CI CD lifecycle looks something like this it's iterative and moves through a cycle of development artifact building and testing followed by deployment in the development part of the lifecycle we write our code executing unit tests locally using the direct runner and and executing integration tests using the Dataflow runner. As we develop and test, we're committing to source repositories along the way. These commits and pushes trigger the continuous integration system to compile and test our code in an automated manner using Cloud Build or a similar CI system. Once the builds complete successfully, artifacts are deployed first to a pre-production environment where end-to-end tests are run. If these succeed, we deploy to our production environment. Thank you.

## 25. Unit Testing (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614243, https://www.youtube.com/watch?v=PrN__co9DwM

### [page] Testing and CI/CD - Unit Testing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614243
ID: `4eab126b7ecc33d6` | Provenance: `extracted_page`

# Testing and CI/CD - Unit Testing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614243

Previous

Mark as completed
Next

### [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 0.21-112.4s | https://www.youtube.com/watch?v=PrN__co9DwM&t=0s
ID: `b6190b7daa4e7d07` | Provenance: `whisper_hq`

Now that we've gotten the overview of the lifecycle, let's take a look at unit testing in some detail. Unit tests are fundamental to all software development, and Beam is no exception. We use unit tests in Beam to assert behavior of one small, testable piece of your production pipeline. These small portions are usually either individual do-funds or p-transforms. These tests should complete quickly, and they should run locally with no dependencies on external systems. To get started with unit testing in Beam Java pipelines, we need a few dependencies. Beam uses JUnit4 for unit testing, and here you can see an example of the dependency section of a Maven POM for a Beam pipeline. In a regular Beam pipeline, the Pipeline object represents your pipeline. TestPipeline is a class included in the Beam SDK specifically for testing transforms. So when writing tests, use TestPipeline in place of Pipeline, where you would create a pipeline object. Unlike Pipeline.create, TestPipeline.create handles setting pipeline options internally. PAssert is another class provided as part of Beam that lets you check the output of your transforms. Assertions on the contents of a P collection are incorporated into the pipeline. These assertions can be checked no matter what kind of pipeline runner is used. used. P-Assert becomes part of your pipeline alongside the transforms. P-Assert works on both local and production runners. Putting this all together, unit tests help you ensure the correct functioning of your pipeline. Your pipeline is made up of due fund subclasses and composite transforms, which might combine multiple due funds. Unit tests let you provide known input to your due funds and composite transforms, then compare the output of those

### [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 112.4-220.96s | https://www.youtube.com/watch?v=PrN__co9DwM&t=112s
ID: `627bd4684700680d` | Provenance: `whisper_hq`

transforms with a verified set of expected outputs. The Apache Beam SDK provides a JUnit rule called TestPipeline for unit testing individual transforms like your DoFund subclasses, composite transforms like your PTransform subclasses, and entire pipelines. You can use TestPipeline on a Beam pipeline runner such as the direct runner or the dataflow runner to apply assertions on the contents of PCollection objects using PAssert as shown in the code snippet here in this minimal example we instantiate a test pipeline then create a test p collection containing some data then we assert that the p collection contains the data we expect in any order one thing to keep in mind when you're developing your pipeline is that it's an anti-pattern to design your pipeline too much around anonymous subclasses of do fun anonymous subclasses make it impossible to test the correctness of the transform without duplicating the code in the test which will quickly become a challenge to maintain anonymous classes are also not as reusable as named subclasses would be so prefer named subclasses to anonymous ones when we compare the right hand code block to the anti-pattern in the left block we see that the do funds are now named subclasses in other words rather than putting the do fund code in line in our pardue we create an instance of the transform named subclasses are easily testable, so we can validate their behavior independently without having to execute the entire pipeline. In addition to the functionality of our transforms, we can and should test our assumptions about how windowed transforms will behave. Beam provides a create.timestamped method which can be used to create timestamped elements in a testing P collection. You can manipulate the

### [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 220.96-329.26s | https://www.youtube.com/watch?v=PrN__co9DwM&t=220s
ID: `f7a35156cad6e3ce` | Provenance: `whisper_hq`

timestamp directly as we do in this example by adding the window duration to the timestamp of the last element. Then, in the right-hand code block, you can see that we apply fixed windows of window duration and perform a count on the windowed elements. We can then assert that the resulting p-collection contains the windowed calculations we expect. Note that windowing takes place in both batch and streaming pipelines. Testing how your windowed transforms behave is useful in both types of pipelines. Speaking of streaming pipelines, let's talk about how to test TestStream is a testing input that generates an unbounded P collection of elements, advancing the watermark and processing time as elements are emitted. After all of the specified elements are emitted, TestStream stops producing output. Each call to a TestStream.Builder method will only be reflected in the state of the pipeline after each method before it has completed and no more progress can be made by the pipeline. A pipeline runner must ensure that no more progress can be made in the pipeline before advancing the state of the test stream. For streaming pipeline tests, we'll use TestStream to create a pipeline object that enables you to model the effect development timings. Let's take a look at what this looks like in code. To use TestStream, you first create a TestStream instance. Then you add timestamped elements to it. You can manipulate the timestamps in the test stream by adjusting the timestamp object and manipulate the position of the watermark using an instant object. Advancing the watermark to infinity closes all windows so that you can perform your windowed calculation and assert on the result. Test stream is supported by the direct runner and the data flow runner.

### [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 329.26-349.7s | https://www.youtube.com/watch?v=PrN__co9DwM&t=329s
ID: `c50e5269ebed309a` | Provenance: `whisper_hq`

Use both to carry out your streaming pipeline tests. can also test more complex streaming interactions. In this example we're asserting on the presence of certain elements in particular panes of a window. We also ensure that for all the panes none have less than three elements or more than five.

## 26. Integration Testing (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614244, https://www.youtube.com/watch?v=mVeOcJs2GSM

### [page] Testing and CI/CD - Integration Testing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614244
ID: `06ee904956e37adb` | Provenance: `extracted_page`

# Testing and CI/CD - Integration Testing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614244

Previous

Mark as completed
Next

### [video_transcript] Video mVeOcJs2GSM
Source: https://www.youtube.com/watch?v=mVeOcJs2GSM
Time: 0.53-104.85s | https://www.youtube.com/watch?v=mVeOcJs2GSM&t=0s
ID: `0a75b7dcfb967b5d` | Provenance: `whisper_hq`

Now that we've gotten through the overview of unit testing, let's take a look at integration testing in some detail. An actual pipeline reads from two data sources and writes to BigQuery. Integration tests create a smaller amount of data and assert that the output of the transforms are what we expect. For large integration tests, we work with data on closer to a production scale. To do this, we can clone data from a production project to a non-production project. This diagram looks at a batch pipeline reading from two sources on Cloud Storage and writing to BigQuery. We can use a storage transfer service to copy Cloud Storage data. We can copy a BigQuery data set or even work with the production data set as read-only. Let's take a look at large integration testing for streaming pipelines. One of the nice things about streaming data sources like Cloud PubSub is that you can easily attach extra subscriptions to a topic. This comes at an extra cost, but for any major updates, you should consider cloning the production environment and running through the various lifecycle events. To clone the PubSub stream, you can simply create a new subscription against the production topic. You may also consider doing this activity on a regular cadence, such as after you have had a certain number of minor updates to your pipelines. The other option this brings is the ability to carry out A-B testing. This can be dependent on the pipeline and on the update, But if the data you're streaming can be split, for example on entry to the topic, and the sinks can tolerate different versions of the transforms, then this gives you a great way to ensure everything goes smoothly in production. In integration tests, we typically test the entire pipeline without sources and sinks.

### [video_transcript] Video mVeOcJs2GSM
Source: https://www.youtube.com/watch?v=mVeOcJs2GSM
Time: 104.85-123.81s | https://www.youtube.com/watch?v=mVeOcJs2GSM&t=104s
ID: `6c13e01d39b285d9` | Provenance: `whisper_hq`

In this example, we see a PTransform subclass called WeatherStatsPipeline that summarizes integers representing weather data. We create a test pipeline instance and test WeatherStats pipeline by creating a p-collection of integers and asserting that the results of the pipeline transformations match the data we expect.

## 27. Artifact Building (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614245, https://www.youtube.com/watch?v=Lr4TAdG6vmQ

### [page] Testing and CI/CD - Artifact Building | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614245
ID: `ed7165e612cea23f` | Provenance: `extracted_page`

# Testing and CI/CD - Artifact Building | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614245

Previous

Mark as completed
Next

### [video_transcript] Video Lr4TAdG6vmQ
Source: https://www.youtube.com/watch?v=Lr4TAdG6vmQ
Time: 0.66-72.54s | https://www.youtube.com/watch?v=Lr4TAdG6vmQ&t=0s
ID: `da9a1f57ecac7ba7` | Provenance: `whisper_hq`

In this section, we'll review artifact building. Specifically, we'll cover how we should package Apache Beam with the rest of our pipeline artifacts. Apache Beam uses semantic versioning. Version numbers use the form major.minor.incremental and are incremented as follows. Major versions are incremented for incompatible API changes. Minor versions are incremented for new functionality added in a backward incompatible manner. Finally, the incremental version is incremented for forward compatible bug fixes. Build artifacts necessary for your Java pipelines are available on Maven Central. There are lots of packages available for Beam and you'll usually need more than just the core. The build system is Maven or Gradle. Here we're showing snippets of a Maven POM. It's typical that you'll need to pull in more than just the core. Notice here that we're pulling in other dependencies for the Dataflow runner and and for GCP IOs. We recommend that you use Beam 2.26 and higher. Versions from 2.26 use the Google Cloud Libraries BOM to specify Google-related library versions, which reduce the potential for dependency conflicts.

## 28. Deployment (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614246, https://www.youtube.com/watch?v=9dmhnu84iw0

### [page] Testing and CI/CD - Deployment | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614246
ID: `a26c7c0504afcc98` | Provenance: `extracted_page`

# Testing and CI/CD - Deployment | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614246

Previous

Mark as completed
Next

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 1.65-110.66s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=1s
ID: `0bc80e8c83f75184` | Provenance: `whisper_hq`

So having tested, built, and established our environment, let's talk about deployment. We'll look at three distinct stages of the pipeline lifecycle, deployment, in-flight, and termination. Let's begin with deployment. There are two ways to deploy your Dataflow job. We can use a direct launch in which we run the pipeline directly from the development environment. For Java pipelines, this means running the pipeline from Gradle or Maven. For Python, this means running the Python script directly. This method can be used for both batch and streaming pipelines. We can also use templates. Templates allow us to launch a pipeline without having access to a developer environment. Templates are built and deployed as an artifact on cloud storage and can be used for both batch and streaming pipelines. Separating the development and execution environments makes it easy to automate your data flow deployments and enable non-technical users. If you're using an external scheduler like Airflow, you'll be able to use Airflow's built-in support for Dataflow, which calls a template when invoked. You would supply your pipeline options via the operator arguments. More generically, if you're operating the deployment via CLI tooling, you can provide the options via gcloud commands. You might notice that Dataflow SQL is not on this list. Dataflow SQL is a special case of a templated deployment. it's actually a user interface built on top of a flex template when we're deploying our pipeline for the first time we need to submit the pipeline to the dataflow service with a unique name this name will be used by the cloud monitoring tools when you look at the monitoring page in the console next we'll move on to pipeline actions that can be taken on in-flight pipelines these

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 110.66-214.62s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=110s
ID: `65c6cac864c97fc7` | Provenance: `whisper_hq`

actions are only available to streaming pipelines since batch jobs can simply be relaunched As a streaming pipeline processes data, it accumulates state. It's useful to have ways to preserve the state so that we can manage changes to our pipeline without the risk of permanent data loss. We can use snapshots for this. With snapshots, we can save the state of an executing pipeline before launching the new pipeline. This way, if we need to roll back our pipeline to a previous version, we can do that without losing the data processed by the version being rolled back. Since streaming pipelines are long-running applications, we're likely to need to modify our pipeline from time to time. Now that we've saved the state of the running pipeline with a snapshot, we can safely update it. When you update a job on a Dataflow service, you replace the existing job with a new job that runs your updated pipeline code. The Dataflow service retains the job name, but runs the replacement job with an updated job ID. If for any reason you're not happy with how the replacement job is running, you can roll back the prior version by creating a job from a snapshot. Let's explore these two actions a little more deeply. Dataflow snapshots are useful for several scenarios. As mentioned, Dataflow snapshots provides a copy of intermediate state of your pipeline at the moment the snapshot is taken. You can use that snapshot to validate a pipeline update use it as a checkpoint for you to roll back your pipeline in the event of an unhealthy release. You can also use snapshots for backups and recovery use cases. We'll explore this in more depth in the reliability module. Lastly, snapshots create a safe path for migrating pipelines to Streaming Engine.

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 215.66-324.46s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=215s
ID: `30a35f86c592a3d5` | Provenance: `whisper_hq`

If you want to reap the benefits of smoother auto scaling and superior performance, you can take a snapshot and create a job from that snapshot. The new job will run on Streaming engine the flip side of this is that jobs created from snapshots cannot be run with streaming engine disabled let's see how we use dataflow snapshots we'll cover two snapshot workflows creating snapshots and creating a job from a snapshot we can create a snapshot in the ui or using the cli we can navigate to the job details page of the pipeline of interest You'll see a create snapshot button to initiate the snapshot. After you click on the button, you'll be prompted to select if your snapshot will or will not be created with a source snapshot. If you are using PubSub, creating a snapshot with source will allow you to create a coordinated snapshot between your unread messages and accumulated state. This makes it easier to roll back your pipeline to a known point in time. The pipeline will pause processing while the snapshot is being taken. Depending on how much data is buffered, it could take a matter of minutes. We recommend planning to take snapshots during periods of the day when latency can be tolerated, such as non-business hours. You can also create snapshots using the CLI or API. These methods allow you to automate snapshots of your dataflow pipelines, which lends itself nicely to scheduling snapshots on a weekly cadence. To create a job from a snapshot, we have to pass in two extra parameters, as seen in the sample command here we have to enable streaming engine with the dash dash enable streaming engine flag secondly we pass in the snapshot id into the create from snapshot parameter if you're creating a job from the snapshot for a modified graph the new graph

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 324.46-426.86s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=324s
ID: `d9742de1bda30dc0` | Provenance: `whisper_hq`

must be compatible with the prior job we'll discuss update compatibility shortly now that we've snapshotted our pipeline we're ready to update our pipeline there are various reasons why you might want to update your dataflow job. One is to enhance or otherwise improve your pipeline code. Another is to fix bugs in your pipeline code. You might also want to update your pipeline to handle changes in the data format. Finally, you might want to change your pipeline to account for version and other changes in your data source. To update your pipeline, you'll need to do a couple of things. First, you need to pass the update and job name options when you submit the new pipeline you'll have to set job name to the name of the existing pipeline or else the old job will not be replaced this tells dataflow that you're updating the job rather than deploying a new pipeline second if you added removed or changed any transform names you'll need to tell dataflow about these changes by providing a transform name mapping the replacement job will preserve any intermediate state data from the prior job note however that changing the windowing or triggering strategies will not affect data that's already buffered or already being processed by the pipeline. In-flight data will still be processed by the transforms in your new pipeline. Additional transforms that you add in your replacement pipeline code may or may not take effect depending on where the records are buffered. Updates can also be triggered via the API. This can enable continuous deployment contingent on other tests passing. When you update your job, the Dataflow service performs a compatibility check between your currently running job and your potential replacement job the compatibility

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 426.86-529.82s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=426s
ID: `85847f399104af2d` | Provenance: `whisper_hq`

check ensures that things like intermediate state information and buffer data can be transferred from your prior job to your replacement job this means that some changes are not possible with streaming update let's review the most common compatibility breaks modifying your pipeline without providing a transform mapping will fail the compatibility check when you update a job the The Dataflow service tries to match your transforms from your prior job with your new job so that intermediate state data for each step can be fully processed. If your changes have renamed or removed any steps, you will have to provide a transform mapping so that Dataflow can match the state. Adding or removing side inputs will cause the check to fail. Changing coders. The Dataflow service isn't able to serialize or deserialize records if your updated job uses different data encoding. Running your job with a new zone and a new region will also cause your compatibility check to fail. Your replacement job must run in the same zone in which you ran your prior job. Lastly, removing stateful operations. Dataflow fuses multiple steps together for efficiency, but if you've removed a state-dependent operation from within a fused step, the check will fail. If your pipeline requires any of these changes, we recommend draining your pipeline, then launching a new job with the updated code. Now that we've discussed actions you can take on your streaming pipeline, we'll discuss two ways that you can terminate your pipeline. First, we start with Drain. Selecting Drain will tell the Dataflow service to stop consuming messages from your source and finish processing all buffered data. After the last record is processed, the Dataflow workers are torn down. This action is only applicable to streaming pipelines.

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 529.82-636.98s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=529s
ID: `0a8da9217e3bd40c` | Provenance: `whisper_hq`

Secondly, we can cancel the job. Using the cancel option ceases all data processing and drops any intermediate unprocessed data. We can cancel both batch and streaming jobs. Let's take a closer look at both of these options. We can terminate our job from the UI. When you navigate to the job details page of your job, you'll find a stop button in the menu bar. You'll be prompted between two options stopping your job canceling your job or draining the job let's explore each of these options when we drain the pipeline it will stop pulling data from the source and it will finish processing data that has already been read into the pipeline this provides an advantage from canceling your job outright since no record is dropped when you relaunch your streaming job it'll continue to process unacknowledged messages from your source however when a streaming pipeline is drained, the watermark is moved to infinity which closes all windows. Closing all the windows in this way will result in incomplete aggregations since draining the pipeline will not wait for open windows to be closed before stopping pulling from the source system. Consider the impact of incomplete aggregations on downstream systems when draining your pipelines. BEAM attaches a pain info object that provides information about the pain an element belongs to as every pain is implicitly associated with a window. You can use pane info to identify incomplete windows and choose to write that data elsewhere which can save you the hassle of reconciling incomplete aggregations with your production data set. When you cancel a job, Dataflow will immediately begin shutting down the resources associated with your job. The pipeline will stop pulling and processing

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 636.98-740.16s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=636s
ID: `482876bb8f4f6223` | Provenance: `whisper_hq`

data immediately which means you may lose any data that was still being processed when the pipeline was cancelled. If your use case can tolerate data loss, then cancelling your job will fit your purpose. So, to summarize the lifecycle of a streaming pipeline, let's review our deployment options. First, if it's the first time deploying the pipeline, there's no existing state to consider, so you just deploy the pipeline. If there's an existing pipeline and you want to update it, you should take a snapshot of your pipeline. This ensures that you have a working state you can revert your pipeline to if you observe an issue with your new deployment. Once you've taken a snapshot, you're ready to update your job. You need to account for any changes to the names of the pipeline's transformations by providing the mapping from old names to the new. If the updated pipeline is compatible, the update will succeed and you'll get a new pipeline in place of the old without losing the state of the previous version of the pipeline. If the update is not possible, then you'll need to choose between drain and cancel options if you can replay the source then you can choose to cancel the pipeline which will drop any in-flight data you can then deploy the new pipeline and replay the data from the source note that we cannot use a data flow snapshot if the pipeline modifications are not update compatible but taking a snapshot of the source with a pub sub snapshot you can minimize unnecessary reprocessing if replay is not possible then you can drain the pipeline this will not lose data but you may end up with incomplete aggregations in your output sync your downstream business logic should inform the appropriate approach to handling this once the pipeline has been drained you

### [video_transcript] Video 9dmhnu84iw0
Source: https://www.youtube.com/watch?v=9dmhnu84iw0
Time: 740.16-754.34s | https://www.youtube.com/watch?v=9dmhnu84iw0&t=740s
ID: `70aba3e9d28974f2` | Provenance: `whisper_hq`

can relaunch the pipeline this is the end of the module you should now be able to execute test approaches with your data flow pipeline snapshot and update your data flow pipelines and drain and cancel your data flow pipelines.

## 29. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614247

### [page] Testing and CI/CD - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614247
ID: `3af0495af7272a47` | Provenance: `extracted_page`

# Testing and CI/CD - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614247

### Quiz

Previous

Next

## 30. Serverless Data Processing with Dataflow - Testing with Apache Beam (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/264/labs/614248

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `778535f21f2831d1` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614248

#### Checkpoints

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/package-summary.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `4ba8ed94848782d4` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `b97c3ab829e8f3a5` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `45f024e04457d4fa` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

## Lab part 1. Performing unit tests for DoFns and PTransforms

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/transforms/Create.html) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic.

- When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object:

TestPipeline p = TestPipeline.create();

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `f4882914bd07e462` | Provenance: `extracted_page`

The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

List<String> input = Arrays.asList(testInput);
// Some code to create a TestPipeline p
outputPColl = p.apply(Create.of(input).apply(...);

Finally, we want to check that the output PCollection matches the expected output. We use the `PAssert` class to verify this. For example, we can use the `containsInAnyOrder` method to verify that the output PCollection has the correct elements:

PAssert.that(outputPColl).containsInAnyOrder(expectedOutput);

## Task 1. Explore the main pipeline code

1. Navigate to **8a\_Batch\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherRecord.java**.

This file contains the definition of the `WeatherRecord` class we will use in our pipeline. The `WeatherRecord` class has an associated schema, and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar. However, note that we must override the `equals` method in defining the class.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `eb6002d524887a12` | Provenance: `extracted_page`

@Override
public boolean equals(final Object obj){
if(obj instanceof WeatherRecord){
final WeatherRecord other = (WeatherRecord) obj;
return (locId.equals(other.locId))
&& (Double.compare(lat, other.lat) == 0)
&& (Double.compare(lng, other.lng) == 0)
&& (date.equals(other.date))
&& (Double.compare(lowTemp, other.lowTemp) == 0)
&& (Double.compare(highTemp, other.highTemp) == 0)
&& (Double.compare(precip, other.precip) == 0);
} else{
return false;
}
}

Why is this? `PAssert` will use the `equals` method to verify membership in the output `PCollection`. However, the default equals method for a POJO (Plain Old Java Object) only compares the addresses of the objects. We want to be sure that we are instead comparing the contents of the objects. This is simple to do as shown above.

3. Now open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 65) and `ConvertTempUnits` (starting on line 81). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 103). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 123. This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `e2ea20101b0157e7` | Provenance: `extracted_page`

If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 2. Add dependencies for testing

1. Now open **8a\_Batch\_Testing\_Pipeline/lab/pom.xml**.

We need to add a few dependecies for testing. Any Beam Java code for testing must link in `JUnit` and `Hamcrest`. In Maven, we simply need to update the `pom.xml` file.

2. To complete this task, copy and paste the following XML into the `pom.xml` file where noted in a comment:

<dependency>
<groupId>junit</groupId>
<artifactId>junit</artifactId>
<version>4.13.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-core</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-library</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>

Note that the scope for these dependencies is "test". We will need these packages when we run a test with `mvn test`, but not when executing the main pipeline.

## Task 3. Write first DoFn unit test in Apache Beam

1. Now navigate to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java**.

This file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43).

2. First we create a class for testing our pipeline and create a `TestPipeline` object:

@RunWith(JUnit4.class)
public class WeatherStatisticsPipelineTest {
@Rule
public final transient TestPipeline p = TestPipeline.create();

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `4198dc8b6bae5103` | Provenance: `extracted_page`

We will use this `TestPipeline` object in all of the following tests, though we will not need to worry about side effects of reusing the same object due to the `transient` keyword when creating the object.

3. Now look at the (incomplete) code for our first test:

@Test
@Category(NeedsRunner.class)
public void testConvertCsvToWeatherRecord() throws Exception {
String testInput = "x,31.4,-39.2,2/2/21,4.0,7.5,0.1";
List<String> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(/\* Create PCollection from in-memory object \*/)
.apply(ParDo.of(new ConvertCsvToWeatherRecord()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
// Include PAssert statement to check for correct results
p.run().waitUntilFinish();
}

We annotate the method we will use to test our pipeline with the `@Test` annotation. We create a single test input (`testInput`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a `List` object `input`.

There are a couple of pieces missing in the rest of the code for the test.

4. To complete this task, first add the `Create` transform to convert `input` into a `PCollection`.
5. Second, include a `PAssert` statement using the `containsInAnyOrder` method to compare `input` with `testOutput`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 4. Run first DoFn unit test

1. Create a new terminal in your IDE environment, if you have not already, and paste the following command:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `239389ce5f1cb07d` | Provenance: `extracted_page`

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

Now we're ready to run our test.

2. To do so, simply run the following command in your terminal:

mvn test

If you correctly completed the previous task, you should see the following in your terminal after the test completes (the exact time elapsed will differ):

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 5.479 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]

## Task 5. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the second unit test (around lines 67-80). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

@Test
@Category(NeedsRunner.class)
public void testConvertTempUnits() throws Exception {
WeatherRecord testInput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
List<WeatherRecord> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(Create.of(input))
.apply(ParDo.of(new ConvertTempUnits()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 39.2, 45.5, 0.1);
PAssert.that(output).containsInAnyOrder(testOutput);
p.run().waitUntilFinish();
}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `606d689b21e9281a` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended.

2. Save `WeatherStatisticsPipelineTest.java` and return to your terminal.
3. Once again, execute the follow command to run the tests:

mvn test

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

[ERROR] Failures:
[ERROR] WeatherStatisticsPipelineTest.testConvertTempUnits:76 ParDo(ConvertTempUnits)/ParMultiDo(ConvertTempUnits).output:
Expected: iterable with items [] in any order
but: not matched:

At first glance, this may not seem like the most useful error message. However, we can see that the expected `WeatherRecord` in `testOutput` was not matched. Maybe there is something wrong with how we performed the temperature conversion.

4. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java** and scroll down to the definition of `ConvertTempUnits` (around line 81).
5. To complete this task, find the error in the `DoFn` processing logic and rerun the `mvn test` command to confirm that the test now succeeds. As a reminder, the formula for converting degrees Celsius to Farenheit is given below:

tempF = tempC \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 6. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the final two tests (starting around line 84).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `50e1938ec21f2c34` | Provenance: `extracted_page`

The first test we just uncommented is testing the composit `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

@Test
@Category(NeedsRunner.class)
public void testComputeStatistics() throws Exception {
WeatherRecord[] testInputs = new WeatherRecord[3];
//Define Testing Inputs (Omitted here)
List<WeatherRecord> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new ComputeStatistics());
String testOutputs[] = new String[]{"[\"x\",34.2,45.5,0.4]",
"[\"y\",72.5,82.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `ParDo(new DoFn())`.

The final test is for the end-to-end pipeline. In the pipeline code (**WeatherStatisticsPipeline.java**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`.

2. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead:

@Test
@Category(NeedsRunner.class)
public void testWeatherStatsTransform() throws Exception {
String[] testInputs = new String[] //Define Testing Inputs (Omitted here)
List<String> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new WeatherStatsTransform());
String testOutputs[] = new String[]{"[\"x\",38.3,45.5,0.4]",
"[\"y\",54.5,63.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

3. Now return to your terminal and execute the follow command to run the tests one more time:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `03d94d7abd32c0e4` | Provenance: `extracted_page`

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 13.602 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0
[INFO]

Click **Check my progress** to verify the objective.
Perform unit tests for DoFns and PTransforms

## Lab part 2. Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Use the [`TestStream`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestStream.html) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect in specific windows.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `ce1c959313162c87` | Provenance: `extracted_page`

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. Navigate to **8b\_Stream\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiRide.java**.

This file contains the definition of the `TaxiRide` class we will use in our pipeline. The `TaxiRide` class has an associated schema and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar.

3. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiStreamingPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 94) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 113). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `6f0bb397ef48d26b` | Provenance: `extracted_page`

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.).

4. We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

.apply("FilterForPickups", Filter.<TaxiRide>create().whereFieldName("ride\_status", status -> "pickup".equals(status)))

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

.apply("WindowByMinute", Window.<TaxiRide>into(FixedWindows.of(Duration.standardSeconds(60)))
.triggering(AfterWatermark.pastEndOfWindow()
.withLateFirings(AfterProcessingTime.pastFirstElementInPane()))
.withAllowedLateness(Duration.standardMinutes(1))
.accumulatingFiredPanes())

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 1 minute. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > TaxiStreamingPipelineTest.java**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark.

The code from the first test (starting on line 66) is included below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `769c62e83aebead4` | Provenance: `extracted_page`

TestStream<String> createEvents = TestStream.create(StringUtf8Coder.of())
.advanceWatermarkTo(startTime)
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime),
TimestampedValue.of(json.format(json, "enroute"),
startTime),
TimestampedValue.of(json.format(json, "pickup"),
startTime))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(1))))
.advanceWatermarkTo(startTime.plus(Duration.standardMinutes(1)))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(2))))
.advanceWatermarkToInfinity();

We create a new `TestStream` using the `create` method while also specifying the coder. We will pass in the JSON message as a string, so we can use the `StringUtf8Coder`. What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

- Set the initial watermark to the variable `startTime` (`Instant(0)`).
- Add three elements to the string with an event timestamp of `startTime`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp of one minute after `startTime`.
- Advance the watermark to one minute past `startTime`, triggering the first window.
- Add another "pickup" event, but with an event timestamp of two minutes after `startTime`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

2. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `b836966a261134fc` | Provenance: `extracted_page`

PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
IntervalWindow window2 = new IntervalWindow(startTime.plus(Duration.standardMinutes(1)),
startTime.plus(Duration.standardMinutes(2)));
IntervalWindow window3 = new IntervalWindow(startTime.plus(Duration.standardMinutes(2)),
startTime.plus(Duration.standardMinutes(3)));
PAssert.that(outputCount).inWindow(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inWindow(window2).containsInAnyOrder(1L);
PAssert.that(outputCount).inWindow(window3).containsInAnyOrder(1L);
p.run().waitUntilFinish();

In the above code, we define out output `PCollection` (`outputCount`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `PAssert` with the `inWindow` method to verify results per window.

3. Now return to the termnial in your IDE (or open a new terminal) and run the following commands to relocate to the correct directory and install dependencies:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

4. Now run the test above by executing the following command:

mvn test

You should see the following output after the test (though the elapsed time may differ):

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `338a61a07f80add5` | Provenance: `extracted_page`

[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 31.629 s
[INFO] Finished at: 2021-05-13T12:24:20-04:00
[INFO] ------------------------------------------------------------------------

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java** and scroll down to where the `testTaxiRideLateData` method is commented out (around line 104).
2. Uncomment the code for this test, as we will be completing the code for this task:

@Test
@Category(NeedsRunner.class)
public void testTaxiRideLateData() throws Exception {
Instant startTime = new Instant(0);
String json = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,"
+ "\"longitude\":0.0,\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,"
+ "\"meter\_increment\":0.1,\"ride\_status\":\"%s\",\"passenger\_count\":1}";
TestStream<String> createEvents = /\* CreateTestStream \*/
PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
PAssert.that(outputCount).inOnTimePane(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inFinalPane(window1).containsInAnyOrder(3L);
p.run().waitUntilFinish();
}

The code for the test is complete outside of the creating of the `TestStream`.

3. To complete this task, create a `TestStream` object that performs the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `ddf738e22e8ce237` | Provenance: `extracted_page`

- Advances the watermark to `startTime`.
- Adds two `TimestampedValue`s with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to one minute after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to two minutes after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included. We can check this by using the `inOnTimePane` and `inFinalPane` methods of the `PAssert` class.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8b_Stream_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java).

## Task 4. Run test for late data handling

- Now return to your terminal and execute the following command to run the tests one more time:

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614248
ID: `c32ce7e9d8620abc` | Provenance: `extracted_page`

[INFO] Results:
[INFO]
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 24.849 s
[INFO] Finished at: 2021-05-13T13:10:32-04:00
[INFO] ------------------------------------------------------------------------

Click **Check my progress** to verify the objective.
Test stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 31. Serverless Data Processing with Dataflow - Testing with Apache Beam (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/264/labs/614249

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `d64a65e315622706` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614249

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

#### Before you click the Start Lab button

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `b3e3c962e710fa62` | Provenance: `extracted_page`

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `39d1c2a0e2717bc2` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `b03d53e593e922b3` | Provenance: `extracted_page`

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Performing unit tests for DoFns and PTransforms

## Task 1. Prepare environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `0d8502e4747123b2` | Provenance: `extracted_page`

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.transforms.core.html#apache_beam.transforms.core.Create) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic. When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object. The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

with TestPipeline() as p:
INPUTS = [fake\_input\_1, fake\_input\_2]
test\_output = p | beam.Create(INPUTS) | # Transforms to be tested

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `f5f3a30fb6c6265c` | Provenance: `extracted_page`

Finally, we want to check that the output PCollection matches the expected output. We use the `assert_that` method to verify this. For example, we can use the `equal_to` method to verify that the output PCollection has the correct elements:

assert\_that(test\_output, equal\_to(EXPECTED\_OUTPUTS))

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

4. Finally, create a storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

Click **Check my progress** to verify the objective.
Prepare environment

## Task 2. Explore the main pipeline code

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `46d5c16947e2103a` | Provenance: `extracted_page`

1. In the file explorer, navigate to **8a\_Batch\_Testing\_Pipeline/lab**. This directory contains two files: `weather_statistics_pipeline.py` containing our main pipeline code, and `weather_statistics_pipeline_test.py` containing our testing code.
2. First, open **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py**.

We will explore our pipeline code briefly before working on our unit tests. First we see the `WeatherRecord` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class WeatherRecord(typing.NamedTuple):
loc\_id: str
lat: float
lng: float
date: str
low\_temp: float
high\_temp: float
precip: float

3. Now scroll down to where we start defining our `DoFns` and `PTransforms` (line 17).

The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 17) and `ConvertTempUnits` (starting on line 27). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 41). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 55). This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `d317990b912ba403` | Provenance: `extracted_page`

**Note:** If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 3. Add dependencies for testing

1. Now open the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** in your file explorer.

We need to add a few dependecies for testing. We will be taking advantage of testing utilities included in Apache Beam and the `unittest` package in Python.

2. To complete this task, add the following import statements where prompted at the top of **weather\_statistics\_pipeline\_test.py**:

from apache\_beam.testing.test\_pipeline import TestPipeline
from apache\_beam.testing.util import BeamAssertException
from apache\_beam.testing.util import assert\_that, equal\_to

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 4. Write first DoFn unit test in Apache Beam

Notice that the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

Before exploring our Beam code, note that we have defined a custom `main` method to manage running our tests and writing the test output to a text file. This way we have a record of the tests to refer to after the current terminal session has ended. This could also be managed using the `logging` module, for example.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `150c03cc30ef2acd` | Provenance: `extracted_page`

def main(out = sys.stderr, verbosity = 2):
loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(sys.modules[\_\_name\_\_])
unittest.TextTestRunner(out, verbosity = verbosity).run(suite)
# Testing code omitted
if \_\_name\_\_ == '\_\_main\_\_':
with open('testing.out', 'w') as f:
main(f)

1. We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43). First we create a class for testing our pipeline and create a `TestPipeline` object:

class ConvertToWeatherRecordTest(unittest.TestCase):
def test\_convert\_to\_csv(self):
with TestPipeline() as p:
...

2. Now look at the (incomplete) code for our first test:

LINES = ['x,0.0,0.0,2/2/2021,1.0,2.0,0.1']
EXPECTED\_OUTPUT = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1)]
input\_lines = p | # TASK 4: Create PCollection from LINES
output = input\_lines | beam.ParDo(ConvertCsvToWeatherRecord())
# TASK 4: Write assert\_that statement

We create a single test input (`LINES`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a list. We also define the expected output (`EXPECTED_OUTPUT`) as a list of `WeatherRecords`.

There are a couple of pieces missing in the rest of the code for the test.

3. To complete this task, first add the `Create` transform to convert `LINES` into a `PCollection`.
4. Second, include an `assert_that` statement using the `equal_to` method to compare `output` with `EXPECTED_OUTPUT`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 5. Run first DoFn unit test

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `c9d1f4b55f785d98` | Provenance: `extracted_page`

- Return to your terminal and run the following command:

python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The output from the tests will be written to the `testing.out` file. We can view the contents of this file by executing `cat testing.out` in our terminal. If the previous task was completed correctly, the contents of the `testing.out` file should be the following (the time elapsed may differ):

test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 0.918s
OK
**Note:** The test above could have been run using the command "python3 -m unittest test\_script.py" instead. We ran the python script directly to access the main method, but the approach mentioned here tends to be more common in practice.

## Task 6. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the second unit test (around lines 33-50). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

class ConvertTempUnitsTest(unittest.TestCase):
def test\_convert\_temp\_units(self):
with TestPipeline() as p:
RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', -3.0, -1.0, 0.3)]
EXPECTED\_RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 33.8, 35.6, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', 26.6, 30.2, 0.3)]
input\_records = p | beam.Create(RECORDS)
output = input\_records | beam.ParDo(ConvertTempUnits())
assert\_that(output, equal\_to(EXPECTED\_RECORDS))

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `07346608cb5a3acd` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended. Save **weather\_statistics\_pipeline\_test.py** and return to your terminal.

2. Execute the follow commands to run the tests and view the output:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ERROR
...
apache\_beam.testing.util.BeamAssertException: Failed assert: [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] == [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], unexpected elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], missing elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] [while running 'assert\_that/Match']

Looking a little more closely at the `BeamAssertException`, we can see that the values for `low_temp` and `high_temp` are incorrect. Something is wrong in the processing logic of the `ConvertTempUnits` `DoFn`!

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `f5a1db6844b6155e` | Provenance: `extracted_page`

3. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py** and scroll down to the definition of `ConvertTempUnits` (around line 32). To complete this task, find the error in the `DoFn` processing logic and rerun the following commands to confirm that the test now succeeds:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

As a reminder, the formula for converting degrees Celsius to degrees Farenheit is given below:

temp\_f = temp\_c \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 7. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the final two tests (starting around line 53).

The first test we just uncommented is testing the composite `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

def test\_compute\_statistics(self):
with TestPipeline() as p:
INPUT\_RECORDS = # Test input omitted here
EXPECTED\_STATS = # Expected output omitted here
inputs = p | beam.Create(INPUT\_RECORDS)
output = inputs | ComputeStatistics()
assert\_that(output, equal\_to(EXPECTED\_STATS))

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `beam.ParDo(DoFn())`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `1ad1bd347344c249` | Provenance: `extracted_page`

The final test is for the end-to-end pipeline. In the pipeline code (**weather\_statistics\_pipeline.py**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead.

2. Now return to your terminal and execute the follow command to run the tests one more time:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ok
test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
test\_weather\_stats\_transform (\_\_main\_\_.WeatherStatsTransformTest) ... ok
----------------------------------------------------------------------
Ran 4 tests in 2.295s
OK

3. Now, copy the `testing.out` file to the storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8a\_Batch\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Performing unit tests for DoFns and PTransforms

## Lab part 2: Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `01c900dae27f3529` | Provenance: `extracted_page`

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Use the [`TestStream`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_stream.html#apache_beam.testing.test_stream.TestStream) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. In file explorer, navigate to **8b\_Stream\_Testing\_Pipeline/lab**.

This directory contains two files: `taxi_streaming_pipeline.py` containing our main pipeline code, and `taxi_streaming_pipeline_test.py` containing our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline.py**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `cc40fc26287cd3c1` | Provenance: `extracted_page`

We will explore our pipeline code briefly before working on our unit tests. First we see the `TaxiRide` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class TaxiRide(typing.NamedTuple):
ride\_id: str
point\_idx: int
latitude: float
longitude: float
timestamp: str
meter\_reading: float
meter\_increment: float
ride\_status: str
passenger\_count: int

Next is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 22) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 36). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.). We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

... | "FilterForPickups" >> beam.Filter(lambda x : x.ride\_status == 'pickup')

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

... | "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60),
trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=60,
accumulation\_mode=AccumulationMode.ACCUMULATING)

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `61bcd42b9156e11a` | Provenance: `extracted_page`

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 60 seconds. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark. The code from the first test (starting on line 66) is included below:

test\_stream = TestStream().advance\_watermark\_to(0).add\_elements([
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_enroute, 0),
TimestampedValue(base\_json\_pickup, 60)
]).advance\_watermark\_to(60).advance\_processing\_time(60).add\_elements([
TimestampedValue(base\_json\_pickup, 120)
]).advance\_watermark\_to\_infinity()

2. We create a new `TestStream` object, and then we will pass in the JSON message as a string (named `base_json_pickup` or `base_json_enroute`, depending on the ride status). What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `70a2bfbf5d25b126` | Provenance: `extracted_page`

- Set the initial watermark to time `0` (all timestamps are in seconds).
- Add three elements to the stream via the `add_elements` method with an event timestamp of `0`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp `60`.
- Advance the watermark and processing time to `60`, triggering the first window.
- Add another "pickup" event, but with an event timestamp `120`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

3. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
EXPECTED\_WINDOW\_COUNTS = {IntervalWindow(0,60): [3],
IntervalWindow(60,120): [1],
IntervalWindow(120,180): [1]}
assert\_that(taxi\_counts, equal\_to\_per\_window(EXPECTED\_WINDOW\_COUNTS),
reify\_windows=True)

In the above code, we define our output `PCollection` (`taxi_counts`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `assert_that` with the `equal_to_per_window` method to verify results per window.

4. Save the file, return to your terminal and run the following commands to relocate to the correct directory:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

5. Now run the test above and view the output by executing the following commands:

python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `c2b898f4bbee5f86` | Provenance: `extracted_page`

You should see the following output after the test (though the elapsed time may differ):

test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 1.113s
OK

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py** and scroll down to where the `test_late_data_behavior` method is commented out (around line 60). Uncomment the code for this test, as we will be completing the code for this task.

class TaxiLateDataTest(unittest.TestCase):
def test\_late\_data\_behavior(self):
options = PipelineOptions()
options.view\_as(StandardOptions).streaming = True
with TestPipeline(options=options) as p:
base\_json\_pickup = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,\"longitude\":0.0," \
"\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,\"meter\_increment\":0.1," \
"\"ride\_status\":\"pickup\",\"passenger\_count\":1}"
test\_stream = # TASK 3: Create TestStream Object
EXPECTED\_RESULTS = {IntervalWindow(0,60): [2,3]} #On Time and Late Result
taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
assert\_that(taxi\_counts, equal\_to(EXPECTED\_RESULTS))

Note that `EXPECTED_RESULTS` contains two results for `IntervalWindow(0,60)`. These represent the results from on-time and late triggers for this window.

The code for the test is complete outside of the creating of the `TestStream`.

2. To complete this task, create a `TestStream` object that performs the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `489680d2feb340bb` | Provenance: `extracted_page`

1. Advances the watermark to `0` (all timestamps are in seconds).
   2. Adds two `TimestampedValues` with value `base_json_pickup` and timestamp `0`.
   3. Advances the watermark and processing time to `60`.
   4. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   5. Advances the watermark and processing time to `300`.
   6. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   7. Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8b_Stream_Testing_Pipeline/solution/taxi_streaming_pipeline_test.py).

## Task 4. Run test for late data handling

1. Now return to your terminal and execute the following command to run the tests one more time:

rm testing.out
python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_late\_data\_behavior (\_\_main\_\_.TaxiLateDataTest) ... ok
test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 2 tests in 2.225s
OK

2. Now, copy the `testing.out` file to the storage bucket:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614249
ID: `653a3212326cb94e` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8b\_Stream\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Testing stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 32. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614250

### [page] Testing and CI/CD - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614250
ID: `3e8c9f825d1ef00f` | Provenance: `extracted_page`

# Testing and CI/CD - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614250

Download document

Previous

Next

### [recovered_document] document: 614250
Source: https://www.skills.google/paths/16/course_templates/264/documents/614250
ID: `c27fdc1a1398688f` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Guides
●
Building production-ready data pipelines using Dataﬂow:
developing and testing data
pipelines
●
Building production-ready data pipelines using Dataﬂow:
deploying data pipelines
Reference
●
Beam: Testing Your Pipeline
●
Snapshotting a streaming pipeline
●
Updating a streaming pipeline
●
Stopping a running pipeline

## 33. Introduction to Reliability (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614251, https://www.youtube.com/watch?v=PMhsYU7sYL0

### [page] Reliability - Introduction to Reliability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614251
ID: `2bcff9c9b86b2f1c` | Provenance: `extracted_page`

# Reliability - Introduction to Reliability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614251

Previous

Mark as completed
Next

### [video_transcript] Video PMhsYU7sYL0
Source: https://www.youtube.com/watch?v=PMhsYU7sYL0
Time: 0.59-115.49s | https://www.youtube.com/watch?v=PMhsYU7sYL0&t=0s
ID: `484e21f76e2d3d2a` | Provenance: `whisper_hq`

FEDERICO PATOTA Hi, I'm Federico Patotta, a cloud consultant here at Google. In this module, we will learn how to implement reliability in data flow pipelines. There are different approaches for reliability based on the type of pipeline you are running. Batch jobs are simple. If a batch job does not launch or if it fails during execution, you can always rerun the job. Source data is not lost and partial data written to sinks can be rewritten if it was written at all. all. Streaming jobs, on the other hand, are more complex. Streaming jobs are continuously processing data and behave like a long-lived application. Thus, reliability is of the utmost importance. You must be vigilant for various failure modes and when a failure inevitably occurs, you must act fast to minimize data loss and downtime. Most of the reliability best practices in this specific module are for streaming pipelines. In particular, the second half of this module focuses on disaster recovery and high availability configurations. With that being said, lessons covered in the monitoring and geolocation sections are also relevant for your batch workloads. We can classify the pipeline's failures in two broad categories. Failures related to user code data shapes and failures caused by autoges. Software bugs are a reality of software engineering, including data processing applications. Transient errors and corrupted data can impact your data processing jobs, so it's important to know how to mitigate the adverse effects that can be produced unintentionally by software bugs. Dataflow sits at the center of multiple Google Cloud services. That also means that Dataflow is susceptible to various outage modalities, including service outages, zonal outages, and regional outages.

### [video_transcript] Video PMhsYU7sYL0
Source: https://www.youtube.com/watch?v=PMhsYU7sYL0
Time: 115.49-149.97s | https://www.youtube.com/watch?v=PMhsYU7sYL0&t=115s
ID: `50e486de5cf306e6` | Provenance: `whisper_hq`

If a network service is down, Dataflow will likely be impacted by it. Similarly, if Compute Engine instances are inaccessible in a particular zone or region where Dataflow workers are running, the data processing jobs will be affected. Since Dataflow is often connected between different parts of a customer application running on GCP, users need to be especially vigilant for any service disruptions. In the following modules, we will discuss different strategies to mitigate the risk of these incidents and increase the reliability of your Dataflow workloads.

## 34. Monitoring (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614252, https://www.youtube.com/watch?v=kEdN0I0xlCw

### [page] Reliability - Monitoring | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614252
ID: `b8789fa810662ab7` | Provenance: `extracted_page`

# Reliability - Monitoring | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614252

Previous

Mark as completed
Next

### [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 0.75-108.31s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=0s
ID: `122c4ddadea5dfe0` | Provenance: `whisper_hq`

Now, we will discuss how a good monitoring strategy can improve the reliability of your dataflow workloads. First, we start with a reminder that for batch jobs, tasks with failing items are retried up to four times. After four failures, the job will fail. As mentioned before, a batch job can be rerun with little fear of data loss or interruption of existing services, as long as it is rerun within a user-desired service-level objective, or SLO. For streaming pipelines, failing work items will be retried indefinitely. In the rest of this module, we will discuss techniques to prevent your streaming workloads from being stuck forever. Erroneous records may cause your pipeline to get stuck or fail outright. As described in previous modules, we highly recommend implementing a dead-letter queue and error logging to prevent these failure modes. This can help catch problems in user code or in data shapes. This code snippet shows an example of a pattern written in Java. There are a few things to note here. We wrap user code inside a process element function with a try-catch block. Inside of the catch block, we do not log every error or exception, as it may overwhelm the whole pipeline. Instead, we send the erroneous record to an alternative dead-letter sink. We use tuple tags so that we can write to multiple outputs in the resulting P collection. This helps us ride to downstream P-collections as well as send raw data to a persistent storage medium like BigQuery or Cloud Storage so that we can inspect them offline. To maximize the reliability of your workloads, it is essential to implement a robust monitoring and alerting strategy. Monitoring and alerting policies can help you catch issues with your data processing before they bring down production systems.

### [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 108.31-216.87s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=108s
ID: `c000a147bc2ed3b5` | Provenance: `whisper_hq`

It lets you combine different types of metrics and observe important service level indicators or SLIs of pipeline performance. If you are comparing those SLIs against acceptable threshold, monitoring can give you critical insights for early detection of potential issues. Dataflow provides a web-based monitoring interface that can be used to view and manage jobs. You can create metrics-based alerts with a couple of clicks. We've covered this in our monitoring module. In addition, Dataflow's integration cloud monitoring provides extensive flexibility for pipeline monitoring. You can collect custom metrics that point to health conditions that are relevant for your use case, like the number of erroneous records that have been detected. The possibilities are endless with data flows monitoring integration. For batch workloads, you might be interested in the overall runtime of your job. If the job runs on a recurring schedule, you might want to ensure that the job completes successfully within a given period of time some variance in pipeline execution time is expected across runs due to a variety of factors but if they are violating your service level objectives or slos you need to be notified right away with cloud monitoring you can track the elapsed time for a job and create an alert that goes off if the elapsed time exceeds a threshold that is equivalent to your slo this can be entirely done using its integration with dataflow For streaming pipelines, you want steady and sustained data processing. Datablo provides standard metrics like data freshness and system latency that make it easy to track whether your pipeline is falling behind. You can create an alert with a couple of clicks from the Dataflow monitoring UI that will

### [video_transcript] Video kEdN0I0xlCw
Source: https://www.youtube.com/watch?v=kEdN0I0xlCw
Time: 216.87-236.91s | https://www.youtube.com/watch?v=kEdN0I0xlCw&t=216s
ID: `430ec2c037de972d` | Provenance: `whisper_hq`

be triggered if these selected metrics fall behind a specified threshold. This is an example of a simple alerting policy. You can combine it with custom metrics or with other statistics to determine the failure condition that matters to your workload. These alerts are essential for improving the reliability posture of your dataflow pipelines.

## 35. Geolocation (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614253, https://www.youtube.com/watch?v=QbAVtgKptJo

### [page] Reliability - Geolocation | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614253
ID: `4464d30c05160957` | Provenance: `extracted_page`

# Reliability - Geolocation | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614253

Previous

Mark as completed
Next

### [video_transcript] Video QbAVtgKptJo
Source: https://www.youtube.com/watch?v=QbAVtgKptJo
Time: 0.18-113.22s | https://www.youtube.com/watch?v=QbAVtgKptJo&t=0s
ID: `9e99da9a035acd54` | Provenance: `whisper_hq`

In this section we'll talk about how selecting the location of your Dataflow processing can impact the reliability of your pipeline. Dataflow is a regional service. When a user submits a job to a regional endpoint without explicitly specifying a zone, the Dataflow service routes the job to a zone in a despecified region based on resource availability. In other words, Dataflow will pick the best zone for the job based on available capacity. If you explicitly specify a zone, you will not get this benefit. If a job submission fails due to a zone issue, retrying without explicitly specifying a zone will usually fix the issue. This is a helpful technique in the event of a zonal outage. Note that you cannot change the location of a job after it has started. If it is a streaming job, you will have to drain or cancel the pipeline first before launching it again. This applies to when you relaunch a job in the same region without the zone specified or if you choose to relaunch a job in an entirely different region. When thinking about the locations of your dataflow job, there are three elements to be aware. Your sources, your processing, and your sinks. You should always locate your resources in the same region. For an additional layer of reliability, you can also elect to use multi-regional sources and sinks. Services like Google Cloud Storage, BigQuery and PubSub provide geo-reductant options that make your data seamlessly accessible in multiple regions. Data flow processing can only occur in one region, but in the event of a regional outage, using multi-regional sources and sinks allows you to move your data processing to a different region without suffering from performance penalties. You should try to avoid any configurations that have critical cross-region dependencies.

### [video_transcript] Video QbAVtgKptJo
Source: https://www.youtube.com/watch?v=QbAVtgKptJo
Time: 113.22-135.22s | https://www.youtube.com/watch?v=QbAVtgKptJo&t=113s
ID: `dea319aa99fe701b` | Provenance: `whisper_hq`

If you have a pipeline that has a critical dependency on services from multiple regions, your pipeline is likely to be affected by a failure in any of those regions. For example, a pipeline that is reading from a cloud storage bucket in US central 1 and writing to a BigQuery table in US east 4 could go down if either one of those two regions are down.

## 36. Disaster Recovery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614254, https://www.youtube.com/watch?v=9vg-UbBnB3w

### [page] Reliability - Disaster Recovery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614254
ID: `d28793b27c2e30b4` | Provenance: `extracted_page`

# Reliability - Disaster Recovery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614254

Previous

Mark as completed
Next

### [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 0.56-105.28s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=0s
ID: `b4d1bbb616e81a98` | Provenance: `whisper_hq`

In this video we will look at disaster recovery methods with Dataflow. These methods only apply to streaming pipelines. Data is your most prized asset, which is why it is essential to have a disaster recovery strategy in place for your production systems. One way is to take snapshots of your data source. This capability is supported in many popular relational databases and data warehouses, but what if you are using a messaging application? PubSub offers this capability. You can implement a disaster recovery strategies with two features, PubSub Snapshots, which allows you to capture the message acknowledgement state of a subscription, and PubSub SIG, which allows you to alter the acknowledgement state of messages in bulk. If you are using this strategy, you will have to reprocess messages in the event of a pipeline failure. This means you will have to consider how to reconcile this in your data sync and duplicate some records that have been written twice. Let's go over what we need to do to use PubSub Snapshot to support our disaster recovery requirements. First, you should take snapshots of the PubSub subscription. To do this, you can use the command line interface, CLI in short, or the cloud console. After your PubSub snapshot has been created, you can stop and drain your dataflow pipeline. You can do this using the command line interface or in the job details page of the Dataflow UI. Once your pipeline has stopped processing messages, you can use PubSub's SIG functionality to revert the acknowledgement of messages in your subscription. Again, you can achieve this using the command line tool. Finally, you are ready to resubmit your pipeline. You can launch your pipeline using any of the ways that you use to deploy

### [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 105.28-210.8s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=105s
ID: `db24e0d7e860498c` | Provenance: `whisper_hq`

your Dataflow job, either directly from the development environment or by using the command line tool to launch a template. The example on this slide shows a sample command for a templated job that has been launched with the command line interface. An important caveat to consider is that PubSub messages have a maximum data retention of seven days. This means that after seven days, a PubSub snapshot no longer has any use for your stream processing. If you choose to use PubSub snapshots for your disaster recovery, we recommend that you take snapshots weekly, at a minimum, to ensure that you do not lose any data in the event of a pipeline failure. Using PubSub Snapshots in conjunction with SIG is a good starting point. But when you are using PubSub and Dataflow for your streaming analytics, there are important things to consider. When you use PubSub SIG to restart your data pipeline from a PubSub Snapshot, messages will be reprocessed. This creates a few challenges. First, you might observe duplicate records in your sync. The amount of duplication depends on how many messages were processed between the time of when the snapshot was taken and the time the project line was terminated. In addition to that, data that has been read by your pipeline but yet to be processed and written to sync will need to be processed over again. Remember that Dataflow acknowledges a message from PubSub when it has read the message, not when the record has been written to the sync. This presents a challenge for pipelines with complex transformation logic. For example, if your pipeline is processing millions of messages per second and goes through multiple processing steps, having to reprocess the data represents a significant amount of lost compute.

### [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 212.08-316.96s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=212s
ID: `51910e46472125a5` | Provenance: `whisper_hq`

Lastly, if your pipeline has implemented exactly once processing, windowing logic will be interrupted when you drain and restart your pipeline. Since you have to lose the buffered state when you drain your pipeline, you must conduct a tedious reconciliation exercise if exactly once processing is a requirement for your use case. Luckily, Dataflow also has snapshot capabilities. If you recall, we introduced Dataflow Snapshots as a useful tool for testing and rolling back updates to streaming pipelines in our Testing and CI-CD module. Dataflow Snapshots can also be used over disaster recovery scenarios. Since Dataflow Snapshots save streaming pipeline state, we can restart a pipeline without with processing and flight data. This saves you money whenever you have to restart your pipeline. Moreover, you can restore your pipeline much faster than using the PubSub snapshots in SIG Strategy. This ensures that you have minimal downtime. Datablo snapshots can be created with a corresponding PubSub source snapshot. This helps you coordinate the snapshot of your pipeline with your source. In other words, you can pick up your processing where you left off when you restarted the pipeline. This saves you the hassle of having to manage PubSub snapshots. Let's take a look at how we can use Dataflow snapshots for disaster recovery scenarios. Our first step involves creating the snapshot of the Dataflow pipeline. We can do this directly in the UI with the create snapshot button in the menu bar. You will be prompted to create a snapshot with or without sources. If your pipeline is using PubSub, we recommend that you select the with sources option. you can also create a snapshot using the command line interface next we need to stop and drain your dataflow pipeline

### [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 316.96-401.68s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=316s
ID: `13645ba3adfd1479` | Provenance: `whisper_hq`

this is also possible in both the ui and using the command line interface lastly we create a new job from the snapshot this is accomplished by passing in the snapshot id into a parameter when you deploy your job from your deployment environment since dataflow snapshots like its pub sub counterpart has a maximum retention of seven days, we recommend scheduling a coordinated Dataflow and PubSub snapshot at least once a week. This means that if your pipeline goes down, you have a point in time in the past seven days from which you can restart processing, ensuring you can almost always avoid any data loss scenario. You can use Cloud Composer or Cloud Scheduler to schedule this weekly snapshot. Snapshots are located in the region of their origin job. create a job from a snapshot you must launch the job in the same region. This is useful for zonal outages. If a zone goes down you can relaunch the job from a snapshot in a different zone in the same region. This protects your workloads against zonal outages. However, dataflow snapshots cannot help you migrate in a different region in the event of a regional outage. The best action to take in that event is to wait for the region to come back online or to relaunch the job in a new region without a snapshot if you've taken a snapshot though you can ensure that your data is not lost

## 37. High Availability (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614255, https://www.youtube.com/watch?v=bPt-DWtFzr4

### [page] Reliability - High Availability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614255
ID: `9bd067a6a9bb7be0` | Provenance: `extracted_page`

# Reliability - High Availability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614255

Previous

Mark as completed
Next

### [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 0.21-103.77s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=0s
ID: `4a76353ed6073658` | Provenance: `whisper_hq`

In this final section, we will look at different high availability configurations for your data flow pipelines. This section only applies to streaming pipelines. High availability is a hard requirement for some use cases. If you are processing financial transactions or identifying cybersecurity threats in an event stream, there are very real external risks if your pipeline goes down. Your specific needs should be assessed when considering how to implement a highly available architecture of your own. when considering high availability you need to take three factors into considerations first downtime how much downtime can your application tolerate without breaking business continuity many organizations define recovery time objectives or rtos to articulate these upper levels second data loss how much of your data can your application afford to lose in the event of an outage et managers will often use the term recovery point objectives or rpos to describe this requirement third cost running in a highly available configuration doesn't come for free and it is important to consider how much your business is willing to pay to ensure that their data pipelines reach sufficient reliability standards now that we've discussed the consideration let's look at a couple of possible configurations on dataflow you can choose to make redundant sources that are available in multiple regions in this example architecture you can maintain two independent subscriptions in two different regions that are reading from the same topic. If a regional outage occurs, you can start a replacement pipeline in the second region and have the pipeline consume data from the backup subscription. If a region goes offline, you can

### [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 103.77-204.89s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=103s
ID: `ec0995a0b12554a1` | Provenance: `whisper_hq`

start a new pipeline in a different region immediately to continue processing. Your application might drop data in the process as the intermediate data in the original pipeline will be dropped. However, you can replay the backup subscription to an appropriate time to keep data loss at a minimum if you are coordinating PubSub snapshots between the two subscriptions. Using a multi-regional sync can also ensure that your new pipeline will be able to write to the sync without degraded latency. Downframe applications must know how to switch to the running pipeline's output. Since only the source data is duplicated, it is more cost-efficient than other alternative high-availability configurations. If your application cannot tolerate data loss, run duplicate pipelines in parallel in two different regions. Your pipelines will consume the same data from two different subscriptions, process data using workers in different regions, and write to multi-regional sinks in each location. This architecture provides geographical redundancy and fault tolerance. We have already discussed how PubSub's global architecture makes setting up redundant subscriptions in different regions really easy. Dataflow workers can only work in one zone per job. By running parallel pipelines in separate Google Cloud regions, you can isolate your jobs from failures that affect a single region. Using multi-regional storage locations for your data sinks is not a requirement, but provides you one extra degree of fault tolerance. Applications that read from the processed datasets must have a way to switch to the running pipeline's output. In the example above, we are running pipelines in two different continents, America and Europe.

### [video_transcript] Video bPt-DWtFzr4
Source: https://www.youtube.com/watch?v=bPt-DWtFzr4
Time: 204.89-245.49s | https://www.youtube.com/watch?v=bPt-DWtFzr4&t=204s
ID: `54c35cfe648d2723` | Provenance: `whisper_hq`

However, this would be the approach if you were running on the same continent but in different regions. For example, running redundant pipelines in US Central 1 and US East 1. This architecture basically offers you zero downtime, given you will have multiple instances of your pipeline running. Similarly, as your data is being processed in multiple regions, data loss is extremely unlikely. However, since you are duplicating resources across the entire stack, this approach is the most expensive high availability configuration. This is the end of this module. You should now be able to take snapshots of your data flow pipeline for disaster recovery requirements.

## 38. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614256

### [page] Reliability - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614256
ID: `2dafcb399171862c` | Provenance: `extracted_page`

# Reliability - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614256

### Quiz

Previous

Next

## 39. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614257

### [page] Reliability - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614257
ID: `70fb0c3844164e99` | Provenance: `extracted_page`

# Reliability - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614257

Download document

Previous

Next

### [recovered_document] document: 614257
Source: https://www.skills.google/paths/16/course_templates/264/documents/614257
ID: `844beeacc4e6e8f8` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Guides
●
Building production-ready data pipelines using Dataﬂow:
deploying data pipelines
>
Pipeline reliability best practices

## 40. Classic templates (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614258, https://www.youtube.com/watch?v=aCH_aKTeZds

### [page] Flex Templates - Classic templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614258
ID: `f88a6d5b91adc8e2` | Provenance: `extracted_page`

# Flex Templates - Classic templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614258

Previous

Mark as completed
Next

### [video_transcript] Video aCH_aKTeZds
Source: https://www.youtube.com/watch?v=aCH_aKTeZds
Time: 0.02-101.36s | https://www.youtube.com/watch?v=aCH_aKTeZds&t=0s
ID: `4dda1bc65ccfb3cc` | Provenance: `whisper_hq`

Hi, my name is Prathap. I'm a cloud data engineer at Google. Welcome to Dataflow Flex Templates module. In this module, we will cover review of Dataflow templates, what are Flex Templates, how to create a Flex Template, and Google provided templates. Let's start with classic templates. You might already know about Dataflow templates and why are they required, as covered in our earlier course, Serverless Data Processing with Dataflow. Let us do a quick recap. In normal cases, when a developer executes a Beam pipeline, the SDK stages all the pipeline dependencies on Google Cloud Storage and calls the Dataflow Jobs API to create a job by passing a job request object. To launch a pipeline, this workflow requires runtime dependencies to be installed, which can be challenging for non-technical users. This dependency also limits using cloud-native services like Cloud Scheduler for scheduling. Dataflow templates enables the separation of development activities and the execution activities. The initial version of templates are now referred to as classic templates. With classic templates, the developer stages the pipeline as a template file on Google Cloud Storage. Now, users can launch the pipeline referring to the template file without need for any runtime dependencies. This new approach facilitates more opportunities for automation and reusability of pipelines across the teams.

## 41. Flex templates (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614259, https://www.youtube.com/watch?v=DInHnQ17-x4

### [page] Flex Templates - Flex templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614259
ID: `b34dd887d6e1326b` | Provenance: `extracted_page`

# Flex Templates - Flex templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614259

Previous

Mark as completed
Next

### [video_transcript] Video DInHnQ17-x4
Source: https://www.youtube.com/watch?v=DInHnQ17-x4
Time: 0.11-121.47s | https://www.youtube.com/watch?v=DInHnQ17-x4&t=0s
ID: `2fc7e05e83362e83` | Provenance: `whisper_hq`

Classic templates have couple of challenges, value provider support for Beam IOTransforms and lack of support for dynamic DAC. Let us check each of them in detail. Pipeline options or compile time parameters. To make these options available to users while launching templates, pipeline options have to be converted to runtime parameters. The value provider interface allows the templates to accept runtime parameter values provided by end users. Value provided interface support has been added for several Google and non-Google IOs. But there are few open source IOs that lack value provided support, which means that pipelines developed using these IOs cannot be converted to classic templates. In classic templates, the pipeline graph gets built when the developer converts the pipeline into a template. Due to this, the shape of the graph cannot be changed based on user-provided options. An example would be if you developed a pipeline that consumes events from PubServe and would like to load these events either to BigQuery or Cloud Storage, depending on the user's choice at runtime. With classic templates, since the dynamic selection of sync node at template launch time is not possible, you need to create two separate variations of this template, one for writing to BigQuery and the other for Cloud Storage. To address these challenges, Google has built the next generation of templates referred to as Flex Templates. With Flex Templates, the pipeline developer packages the pipeline artifacts into Docker image and stages the image on Google Container Registry. In addition, the developer creates a metadata specification file on Cloud Storage. Users can launch a template referring to a metadata spec file stored on cloud storage by passing appropriate parameter values.

### [video_transcript] Video DInHnQ17-x4
Source: https://www.youtube.com/watch?v=DInHnQ17-x4
Time: 121.47-148.25s | https://www.youtube.com/watch?v=DInHnQ17-x4&t=121s
ID: `4f2058972c60adc4` | Provenance: `whisper_hq`

Behind the scenes, the template launcher service reads the metadata spec file, downloads the Docker image, and invokes the pipeline using user-supplied values. It's important to note that with Flex Templates, the job graph is generated when the end user launches the templates, whereas with classic templates, the graph is generated when the templates are created. This distinction makes flex templates more flexible than classic templates.

## 42. Using flex templates (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614260, https://www.youtube.com/watch?v=Qko94OJcEgU

### [page] Flex Templates - Using flex templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614260
ID: `7196805b6c18d930` | Provenance: `extracted_page`

# Flex Templates - Using flex templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614260

Previous

Mark as completed
Next

### [video_transcript] Video Qko94OJcEgU
Source: https://www.youtube.com/watch?v=Qko94OJcEgU
Time: 0.5-116.86s | https://www.youtube.com/watch?v=Qko94OJcEgU&t=0s
ID: `97e3fd701f891c47` | Provenance: `whisper_hq`

Now, let us check out how to create a FlexTemplate and run the Dataflow job from a FlexTemplate. Turning a Dataflow pipeline into a FlexTemplate is easy and straightforward. First, create a metadata file indicating the pipeline parameters. Next, run the FlexTemplate build gcloud command. Let us cover these steps in detail. Create a metadata.json file with details like the pipeline name, description, and parameter details. You can also specify regexes for any parameters that need to be validated against user-supplied values before the template is launched. This fail-fast approach avoids the overhead of launching a job that may potentially fail due to incorrect parameter values. The gcloud-dataflow-flex-template-build command can be used to build a flex template. In this command, you will provide the paths to store the Docker image and template specification file. Refer to the metadata file created in previous step, specify the artifact details such as .jar file in this example and entry point for execution. Executing this command will package the pipeline artifacts into a Docker image, pushes the image into Google container registry, create a template spec file on cloud storage containing the image URL and parameter details. For detailed instructions, check out our public documentation. Flex templates can be launched through several channels like Google Cloud Console, G Cloud, Rust API, or Cloud Scheduler. To launch a flex template from the Google Cloud Console, select the custom template from dataflow template dropdown, enter the cloud storage path referring to a template specification file, provide the pipeline options, and run the job. To launch a Flex Template from gcloud, use the flex-template run command by referring

### [video_transcript] Video Qko94OJcEgU
Source: https://www.youtube.com/watch?v=Qko94OJcEgU
Time: 116.86-156.14s | https://www.youtube.com/watch?v=Qko94OJcEgU&t=116s
ID: `304583a8e1f97368` | Provenance: `whisper_hq`

to the template specification file and passing the template parameters as required by the pipeline. Alternatively, you can also run the template with a REST API request. Remember that classic templates and flex templates use different endpoints. Flex templates can also be scheduled using the native cloud scheduler. In this example, the template has been scheduled to run every 30 minutes. This table provides the detailed comparison of classic and flex templates. Google recommends using flex templates for any data flow pipeline that you would like years

## 43. Google-provided templates (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614261, https://www.youtube.com/watch?v=0aathYy7cmo

### [page] Flex Templates - Google-provided templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614261
ID: `630aef544bb7a40e` | Provenance: `extracted_page`

# Flex Templates - Google-provided templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614261

Previous

Mark as completed
Next

### [video_transcript] Video 0aathYy7cmo
Source: https://www.youtube.com/watch?v=0aathYy7cmo
Time: 0.05-135.89s | https://www.youtube.com/watch?v=0aathYy7cmo&t=0s
ID: `36dd5b2a2d2b3c9a` | Provenance: `whisper_hq`

We have reached the final section of our module, Google Provided Templates. Google readily provides a large collection of templates to Dataflow users. The good news is that you can use them without writing a single line of code. These templates can be used for transferring data between different systems. You can also add simple transformations through a JavaScript user-defined function. Google has also open-sourced all the templates with the full code available on GitHub. This repository also serves as a starting point for Dataflow developers to learn best practices for writing and testing Beam pipelines. With active community support, we encourage you to contribute either new templates or enhancements to existing templates. Similar to user-developed templates, Google-provided templates can be launched through console, G Cloud, REST API, or scheduler. You can create a job using one of the templates by clicking on create job from template option on the data flow job screen. Choose the appropriate template, provide the pipeline options, and run the job. You can also find usage instructions in the information pane on the right-hand side by clicking on open tutorial. When you select a template, you can also view the graph on the right hand side for all classic templates. For flex templates, the graph is not rendered as the final graph might change based on the user options. Based on whether graph is displayed or not, you can also determine if the template is a classic template or a flex template. Google provided templates are classified into streaming, batch, and utility templates. The list provided here represents a sample of available templates. Some of the popular streaming templates are PubSub to BigQuery and data masking using DLP.

### [video_transcript] Video 0aathYy7cmo
Source: https://www.youtube.com/watch?v=0aathYy7cmo
Time: 135.89-167.47s | https://www.youtube.com/watch?v=0aathYy7cmo&t=135s
ID: `ba2aca489dab29fd` | Provenance: `whisper_hq`

Whereas in batch, the templates like BigQuery export to Parquet and Spanner export to Cloud Storage are widely used. Utility templates like streaming data generator are helpful to generate synthetic records used during proof of concept or for evaluating performance benchmarks. You reached the end of Flex Templates module. Now you're ready to convert any data flow pipeline into a Flex Template and share with others.

## 44. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/264/quizzes/614262

### [page] Flex Templates - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/quizzes/614262
ID: `0378fb5d427714e7` | Provenance: `extracted_page`

# Flex Templates - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/quizzes/614262

### Quiz

Previous

Next

## 45. Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/264/labs/614263

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `accc41ed669ee30f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614263

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

There are many Dataflow templates that have already been created as part of Google Cloud Platform, which you can explore in the [Get started with Google documentation](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates). But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `69357a996f439048` | Provenance: `extracted_page`

Converting a pipeline into a custom Dataflow Flex Template requires the use of an Uber JAR to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

### Prerequisites

Basic familiarity with Java.

### What you learn

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `10581c67c691f502` | Provenance: `extracted_page`

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `34d40082ef0e7f06` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `84a75af7d5251533` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Set up the data environment

### Update your pipeline code

- Update the `MyPipeline.java` in your IDE by using the solution file, which can be found in `2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline`:

cp /home/project/training-data-analyst/quests/dataflow/2\_Branching\_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java $BASE\_DIR/src/main/java/com/mypackage/pipeline/

## Task 2. Create a custom Dataflow Flex Template container image

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `18e2c00b9b046ab1` | Provenance: `extracted_page`

1. To complete this task, first add the following [plugin](https://maven.apache.org/plugins/maven-shade-plugin/) in your `pom.xml` file to enable building an Uber JAR. First add this in the properties tag:

<maven-shade-plugin.version>3.2.3</maven-shade-plugin.version>

2. Then add this in the build plugins tag:

<plugin>
<groupId>org.apache.maven.plugins</groupId>
<artifactId>maven-shade-plugin</artifactId>
<version>${maven-shade-plugin.version}</version>
<executions>
<execution>
<phase>package</phase>
<goals>
<goal>shade</goal>
</goals>
<configuration>
<transformers>
<transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
</transformers>
<filters>
<filter>
<artifact>\*:\*</artifact>
<excludes>
<exclude>META-INF/\*.SF</exclude>
<exclude>META-INF/\*.DSA</exclude>
<exclude>META-INF/\*.RSA</exclude>
</excludes>
</filter>
</filters>
</configuration>
</execution>
</executions>
</plugin>

3. Now you can build an Uber JAR file using this command:

cd $BASE\_DIR
mvn clean package

Note the size. This Uber JAR file has all the dependencies embedded in it.

4. You can run this file as a standalone application with no external dependencies on other libraries:

ls -lh target/\*.jar

5. In the same directory as your `pom.xml` file, create a file named `Dockerfile` with the following text. Be sure to set `FLEX_TEMPLATE_JAVA_MAIN_CLASS` to your full class name and `YOUR_JAR_HERE` to the Uber JAR that you've created.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `bba13cea8c84b0d6` | Provenance: `extracted_page`

FROM gcr.io/dataflow-templates-base/java11-template-launcher-base:latest
# Define the Java command options required by Dataflow Flex Templates.
ENV FLEX\_TEMPLATE\_JAVA\_MAIN\_CLASS="YOUR-CLASS-HERE"
ENV FLEX\_TEMPLATE\_JAVA\_CLASSPATH="/template/pipeline.jar"
# Make sure to package as an uber-jar including all dependencies.
COPY target/YOUR-JAR-HERE.jar ${FLEX\_TEMPLATE\_JAVA\_CLASSPATH}

6. You will then use [Cloud Build](https://cloud.google.com/cloud-build/docs/quickstart-build) to offload the building of this container for you, rather than building it locally. First, turn the caching on to speed up future builds:

gcloud config set builds/use\_kaniko True

7. Then execute the actual build. This will `tar` up the entire directory including the `Dockerfile` with instructions on what to actually build, upload it to the service, build a container, and push that container to Artifact Registry in your project for future use.

export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/my-pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

You can also monitor the build status from the [Cloud Build UI](https://console.cloud.google.com/cloud-build/builds). You can also see that the resulting container has been uploaded to [Artifact Registry](https://console.cloud.google.com/artifacts).

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the Flex Template

To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

1. To complete this task, create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `e9c1b25fff4963cc` | Provenance: `extracted_page`

Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputSubscription",
"label": "Pub/Sub input subscription.",
"helpText": "Pub/Sub subscription to read from.",
"regexes": [
"[-\_.a-zA-Z0-9]+"
]
},
{
"name": "outputTable",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "JAVA" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `4a9ac1ecb5d5b939` | Provenance: `extracted_page`

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **Create job from template**.
3. Enter a valid job name in the **Job name** field.
4. Select **Custom template** from the **Dataflow template** drop-down menu.
5. Enter the Cloud Storage path to your template file in the template Cloud Storage path field.
6. Input the appropriate items under **Required parameters**.
7. Click **Run job**.

**Note:** You don't need to specify a staging bucket; DataFlow will create a private one in your project using your project number, similar to `gs://dataflow-staging--/staging`.

8. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `a3a35473f2a1a953` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.default\_region | Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 46. Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/264/labs/614264

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `b675ada1f9f77072` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614264

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

Prerequisites:

- Basic familiarity with Python.

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `ad91fa42c08353b5` | Provenance: `extracted_page`

There are many Dataflow templates that have already been created as part of Google Cloud Platform, to learn more, explore the [Get started with Google-provided templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates) guide. But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

Converting a pipeline into a custom Dataflow Flex Template requires the use of a Docker container to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

## Setup and requirements

### Lab setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `aa0062a6bb8a73a3` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Launch Vertex AI Workbench instance

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `b6cf10d1d4d46a4f` | Provenance: `extracted_page`

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `30f7b0252be425fb` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

- In the terminal in your jupyterlab environment, run the following commands:

cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Go back to the terminal you previously opened in your IDE environment, then create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

- Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

### Update your pipeline code

- Update the `my_pipeline.py` file in your IDE by using the solution file, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/solution/`:

cp /home/jupyter/training-data-analyst/quests/dataflow\_python/2\_Branching\_Pipelines/solution/my\_pipeline.py $BASE\_DIR

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `4a7747f5ed84a369` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Create a custom Dataflow Flex Template container image

1. First, enable Kaniko cache use by default. Kaniko caches container build artifacts, so using this option speeds up subsequent builds. We will also use `pip3 freeze` to record the packages and their versions being used in our environment.

gcloud config set builds/use\_kaniko True

2. Next, we will create our **Dockerfile**. This will specify the code and the dependencies we need to use.

a. To complete this task, create a New File in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create New File, click on **File >> New >> Text File**.

c. Rename the file name as `Dockerfile`, to rename the file name right click on it.

d. Open `Dockerfile` file in the editor panel, click on the file to open it.

e. Copy the below code to the `Dockerfile` file and save it:

FROM gcr.io/dataflow-templates-base/python3-template-launcher-base
ARG WORKDIR=/dataflow/template
RUN mkdir -p ${WORKDIR}
WORKDIR ${WORKDIR}
RUN apt-get update && apt-get install -y libffi-dev && rm -rf /var/lib/apt/lists/\*
COPY my\_pipeline.py .
ENV FLEX\_TEMPLATE\_PYTHON\_PY\_FILE="${WORKDIR}/my\_pipeline.py"
RUN python3 -m pip install apache-beam[gcp]==2.60.0

3. Finally, use Cloud Build to build the container image:

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/dataflow/my\_pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

This will take a few minutes to build and push the container.

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the flex template

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `2e83d60e66eb2903` | Provenance: `extracted_page`

1. To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

a. Create a **New File** in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create **New File**, click on **File >> New >> Text File**.

c. Rename the file name as `metadata.json`, to rename the file name right click on it.

d. Open `metadata.json` file in the editor panel. To open the file right click on the `metadata.json` file then select **open With >> Editor**.

e. To complete this task, we need to create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects. Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputPath",
"label": "Input file path.",
"helpText": "Path to events.json file.",
"regexes": [
".\*\\.json"
]
},
{
"name": "outputPath",
"label": "Output file location",
"helpText": "GCS Coldline Bucket location for raw data",
"regexes": [
"gs:\\/\\/[a-zA-z0-9\\-\\\_\\/]+"
]
},
{
"name": "tableName",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `5a4254ab4479252a` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "PYTHON" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a valid job name in the **Job name** field.
4. Set the **Regional endpoint** to .
5. Select **Custom template** from the **Dataflow template** drop-down menu.
6. Enter the Cloud Storage path to your **template file** in the template Cloud Storage path field.
7. Input the appropriate items under **Required parameter**

a. For **Input file path**, enter

b. For **Output file location**, enter

c. For **BigQuery output table**, enter
8. Scroll down to the **Worker region** field and set it to the lab specified region.
9. Uncheck the **Use default machine type** checkbox.
10. Under the machine configurations that appear, update the following:

- **Series**: Select **E2**.
    - **Machine type**: Select **e2-standard-2**.
11. Click **Run job**.

**Note:** You don't need to specify a staging bucket; Dataflow will create a private one in your project using your project number, similar to

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `e3218fac2b5bc0f3` | Provenance: `extracted_page`

12. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/template\_output/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--worker-machine-type e2-standard-2 \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `8a26e20536621b6c` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 47. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/264/documents/614265

### [page] Flex Templates - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/documents/614265
ID: `ab98dbc97780c129` | Provenance: `extracted_page`

# Flex Templates - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/documents/614265

Download document

Previous

Next

### [recovered_document] document: 614265
Source: https://www.skills.google/paths/16/course_templates/264/documents/614265
ID: `99ec1b24345972b8` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
Reference
●
Dataﬂow templates overview
●
Using Flex Templates
●
Google-provided templates

## 48. Course Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/264/video/614266, https://www.youtube.com/watch?v=I5KljnQo2Ok

### [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614266
ID: `5f51a4d3a380b8e5` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614266

Previous

Mark as completed
Next

### [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 0.75-109.61s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=0s
ID: `f256aef1be7f41e4` | Provenance: `whisper_hq`

Congratulations! You've made it to the end of the operations course and the final installment of the Dataflow series. You're ready to build a modern data platform now. Before we do that, let's summarize the main concepts we covered in each of the modules in the operations course. We started this course with the walkthrough of the Dataflow monitoring experience. We learned how to use the jobs list page to filter for jobs that we wanted to monitor or investigate. We We looked at how the Job Graph, Job Info, and Job Metrics tabs collectively provide a comprehensive summary of your Dataflow job. Lastly, we learned how we can use Dataflow's integration with Metrics Explorer for creating alerting policies for Dataflow metrics. We explored two important integrations in the Dataflow operational toolkit, logging and error reporting. The Logging panel helps you sift through job and worker logs and provides a Diagnostics tab that surfaces errors. You can click through to the error reporting interface to investigate the frequency of these errors and examine the full stack traces of these errors. We use the monitoring, logging, and error reporting capabilities and incorporated them into our recommended troubleshooting workflow, which leverages Dataflow's integrated error reporting and jobs metrics tab. We then reviewed four common modes of failure for Dataflow, failure to build the pipeline, failure to start the pipeline on Dataflow, failure during pipeline execution, and performance issues. Performance is a key consideration for any data engineer operating a data processing system. In this module, we review how pipeline design can impact your performance. The topology, coders, windows, and logging that you implement can have adverse impacts on your pipeline performance

### [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 109.61-214.63s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=109s
ID: `1f9408cfcf9b3b82` | Provenance: `whisper_hq`

if not taken into careful consideration. The shape of your data, specifically if your key space is skewed, can cause worker imbalances and cause underutilization for your pipeline. Your Dataflow pipeline will interact with sources, sinks, and external systems. A well-tuned pipeline will take the limitations and constraints of these pieces into account. Lastly, Shuffle and Streaming Engine can help offload data storage from worker-attached disks onto a highly scalable backend that will deliver performance benefits to your pipeline. As your data requirements evolve, so do your Dataflow pipelines. A robust Dataflow architecture implements testing at various abstraction layers, starting with the do functions at the lowest level, then P transforms, then pipelines, and finally, for entire end-to-end systems. Dataflow's continuous integration, continuous deployment model requires using the direct runner to validate your pipeline in a local environment, followed by testing it on a production runner before it is pushed to production. Beam provides helpful functions like P assert, test pipeline, and test stream to help implement this testing architecture. Dataflow offers features such as update, drain, snapshots, and cancel so that you can adjust the deployment of your streaming pipelines as needed. Next, we discussed how to implement reliability best practices for your Dataflow pipelines. Monitoring dashboards and alerts can help notify you when your system is encountering a bottleneck. And using dead letter queues and error logging can prevent pipelines from going down when corrupted data enters the pipeline. Protecting your pipelines from zonal and regional outages require thoughtfulness about how you specify the location of your sources, sinks, and Dataflow job.

### [video_transcript] Video I5KljnQo2Ok
Source: https://www.youtube.com/watch?v=I5KljnQo2Ok
Time: 214.63-277.45s | https://www.youtube.com/watch?v=I5KljnQo2Ok&t=214s
ID: `7cc96ea694769864` | Provenance: `whisper_hq`

But data loss can be mitigated with PubSub and Dataflow snapshots. High availability can be implemented by running redundant pipelines in different zones or regions. Our last module covers flex templates, which makes it easy to share and standardize Dataflow pipelines for your organization. Templates allow you to call Dataflow pipelines by making an API call without the fuss of installing runtime dependencies in your development environment. Google offers a variety of templates directly in Cloud Console, which allows you to launch Dataflow jobs without writing a single line of code. Flex Templates offers advantages over classic Dataflow templates and are encouraged for all templating needs. To conclude, Dataflow offers a whole suite of features that makes it easy to manage your data processing system. This operational toolkit will help you focus your efforts on insights, not infrastructure, and ensure that you can spend your time creating value for your customers, not keeping the lights on. We're excited to see what your organization builds on Dataflow.

