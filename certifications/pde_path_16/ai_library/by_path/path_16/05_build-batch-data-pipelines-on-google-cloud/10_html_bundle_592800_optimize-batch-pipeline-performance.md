# Optimize batch pipeline performance

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592800` (kind: `html_bundle`, order: 10)
- Chunks: 33 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800

## [page] Design and build batch data pipelines - Optimize batch pipeline performance | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `9a3264cfb3cc6fa0` | Provenance: `extracted_page`

# Design and build batch data pipelines - Optimize batch pipeline performance | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c718a9b7cacfc98c` | Provenance: `recovered_local_resource`

## Optimize batch pipeline performance

Optimize batch pipeline performance

Optimization

Building on your work designing scalable pipelines and managing complex transformations, in this part of the course, you will learn to optimize batch pipeline performance.

While initial design and robust transformation are crucial, optimization is key to unlocking the full potential of your data infrastructure. Unoptimized pipelines can lead to excessive costs, delayed reports, and missed business opportunities.

This lesson will cover essential techniques for analyzing and improving pipeline performance, identifying common bottlenecks, and strategies for high-throughput data loading. By the end, you'll be equipped to optimize your batch pipelines for efficiency and cost-effectiveness.

Analyzing and improving performance

Pipeline performance directly impacts Cymbal Superstore's operational efficiency and financial health.

Slow pipelines delay critical financial reporting, potentially causing compliance issues and hindering timely business decisions.

High-performing pipelines ensure timely insights, reduce cloud infrastructure costs, and free up valuable compute resources for other tasks.

Analyzing pipeline performance involves understanding resource utilization, processing time, and identifying limiting factors. Key techniques are shown below.

Click each flashcard to learn more.

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `37e22bbf8e364bcd` | Provenance: `recovered_local_resource`

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

What Google Cloud can do for you

Google Cloud provides a suite of tools specifically designed for analyzing Dataflow and Serverless for Apache Spark pipelines.

In Dataflow, the job monitoring interface
(opens in a new tab)
 offers an execution graph that highlights "hot spots" and inefficiencies. The monitoring interface provides detailed metrics, and Dataflow Insights 
(opens in a new tab)
offers automatic detection of performance issues with recommendations.

In Serverless for Apache Spark, the Spark History Server (SSUI) provides detailed execution graphs and metrics, while Cloud Logging and Cloud Monitoring enable custom dashboards and alerts. Check out this article for more detailed information on monitoring and troubleshooting for Apache Spark batch workloads
(opens in a new tab)
.

What are bottlenecks

Bottlenecks inevitably emerge as data volumes grow or processing logic becomes more complex, delaying crucial reporting and impacting operational integrity. Resolving these is critical for ensuring smooth data flow, maintaining operational efficiency, and guaranteeing data reliability.

A bottleneck is any factor that limits the overall throughput or speed of a batch pipeline.

Common types include: I/O bottlenecks, CPU bottlenecks, memory bottlenecks, data skew bottlenecks, network bottlenecks, and serialization/deserialization (Ser/De) bottlenecks.

Resolve bottlenecks

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `03278c491f201d71` | Provenance: `recovered_local_resource`

Both Dataflow and Serverless for Apache Spark offer robust strategies to resolve these bottlenecks.

Bottleneck
Type

Dataflow (templates and Job Builder UI)

Serverless for Apache Spark (templates)

Resource Tuning

Configure worker machine types and auto-scaling limits via UI/template parameters.

Adjust Spark properties (e.g., executor memory/cores, num-executors) in the template.

Code Optimization

Optimize custom UDFs/transforms in templates. Template developers optimize Beam logic.

Optimize your Spark application code (DataFrames, SQL, joins, repartitioning).

Data Skew Resolution

Pre-process data to mitigate skew. For advanced templates, use Beam's re-partitioning.

Implement Spark strategies in code: key salting, custom partitioning, pre-aggregation.

I/O Optimization

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

Modern performance analysis

A Dataflow job that finishes successfully isn't always an efficient one. To build robust and cost-effective batch pipelines, you need to know how to analyze their performance.

Below is a guide for a modern, streamlined workflow for diagnosing failures and optimizing slow jobs, using Dataflow's most powerful visual and AI-driven tools.

Dataflow UI

The Dataflow UI serves as a central hub for analyzing batch pipeline performance. Core analysis tools—the job graph, job logs, job metrics, and Dataflow Insights—are available as tabs directly within the Dataflow job details UI.

Tuning with Dataflow Insights

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `95217b7ff259591d` | Provenance: `recovered_local_resource`

The most modern feature for optimizing your pipelines is Dataflow Insights
(opens in a new tab)
. It moves you from manual, reactive troubleshooting to an automated, proactive approach, by leveraging AI to analyze the performance metrics and execution details of your job runs.

It automatically detects common anti-patterns and performance issues without you needing to manually sift through metrics and logs.  When you click the Dataflow Insights tab, you may see several types of recommendations:

Click each button to expand the 2 items and learn more.

Hot Key Detection
Performance Recommendations

By checking this tab first, you can often get a direct, actionable solution that saves you significant investigation time.

Visually diagnosing bottlenecks

After checking Insights, your next step is to use the Dataflow job graph
(opens in a new tab)
 to visually investigate the issue or to manually find bottlenecks. It transforms your complex code into an intuitive, visual workflow.

It is a Directed Acyclic Graph (DAG) where each node represents a PTransform (a step in your pipeline) and the edges show the flow of your PCollections (the data) between transforms.

Using the job graph, you can identify bottlenecks in two key ways:

Click each button to expand the 2 items and learn more.

Look for Slow Steps
Inspect Step Details

By visually identifying the slowest step, you can focus your optimization efforts where they will have the most impact.

Correlate with detailed metrics

To get more context on how the bottleneck affected system resources, use the job metrics
(opens in a new tab)
 tab. This view provides time-series charts for key metrics like CPU utilization and throughput.

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `3d7ab8e133eef5a2` | Provenance: `recovered_local_resource`

This allows you to see if the bottleneck transform you identified in the job graph was also causing a CPU spike or a drop in throughput, helping you confirm the impact of the performance issue.

Review logs

If your job failed or you need to see specific error messages, the logs tab provides the most granular detail. Use the filters to narrow your search by pipeline step (to see logs only from your bottleneck transform) and by severity (to quickly find the root cause of an error).

A modern analysis workflow

Click each flashcard to learn more.

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

Spark UI and Gemini Insights

You've successfully run a Spark batch job, and it succeeded. But what happens when a job fails or runs slower than expected? In this demo, you'll learn how to investigate, debug, and optimize your Serverless for Apache Spark jobs, using the following three tools:

Click each flashcard to learn more.

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `e8347c599f77b9f9` | Provenance: `recovered_local_resource`

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

Click the play button to watch the video below.

Transcript

The Spark UI (SSUI)

The Spark UI (SSUI) is an essential tool that provides a detailed, granular view of how your Spark application executed. It breaks down the job into its core components, allowing you to pinpoint the exact source of failures or performance bottlenecks.

Click each button to expand the 5 items and learn more.

Jobs
Stages
Executors
Environment
SQL/Dataframe

Custom analysis with Metrics Explorer

While the Dataproc UI and Spark UI are great, sometimes you need to create your own charts to correlate different metrics. Cloud Monitoring's Metrics Explorer
(opens in a new tab)
 is the tool for this. You can plot any of the hundreds of available Spark metrics to create custom dashboards. Serverless for Apache Spark collects Spark driver and executor metrics by default.

For more information on Spark metrics, check out the official documentation
(opens in a new tab)
 for Serverless for Apache Spark.

Next up: Quiz and hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple batch data pipeline using either Serverless for Apache Spark or Dataflow.  Choose the best tool that works for your use case or get practice with both.  As a data engineer, it's your choice!

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Optimize batch pipeline performance

Optimization

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `1ffbfce6e3872dbc` | Provenance: `recovered_local_resource`

Building on your work designing scalable pipelines and managing complex transformations, in this part of the course, you will learn to optimize batch pipeline performance.

While initial design and robust transformation are crucial, optimization is key to unlocking the full potential of your data infrastructure. Unoptimized pipelines can lead to excessive costs, delayed reports, and missed business opportunities.

This lesson will cover essential techniques for analyzing and improving pipeline performance, identifying common bottlenecks, and strategies for high-throughput data loading. By the end, you'll be equipped to optimize your batch pipelines for efficiency and cost-effectiveness.

Analyzing and improving performance

Pipeline performance directly impacts Cymbal Superstore's operational efficiency and financial health.

Slow pipelines delay critical financial reporting, potentially causing compliance issues and hindering timely business decisions.

High-performing pipelines ensure timely insights, reduce cloud infrastructure costs, and free up valuable compute resources for other tasks.

Analyzing pipeline performance involves understanding resource utilization, processing time, and identifying limiting factors. Key techniques are shown below.

Click each flashcard to learn more.

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `68f46b7ed9a98482` | Provenance: `recovered_local_resource`

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

What Google Cloud can do for you

Google Cloud provides a suite of tools specifically designed for analyzing Dataflow and Serverless for Apache Spark pipelines.

In Dataflow, the job monitoring interface
(opens in a new tab)
 offers an execution graph that highlights "hot spots" and inefficiencies. The monitoring interface provides detailed metrics, and Dataflow Insights 
(opens in a new tab)
offers automatic detection of performance issues with recommendations.

In Serverless for Apache Spark, the Spark History Server (SSUI) provides detailed execution graphs and metrics, while Cloud Logging and Cloud Monitoring enable custom dashboards and alerts. Check out this article for more detailed information on monitoring and troubleshooting for Apache Spark batch workloads
(opens in a new tab)
.

What are bottlenecks

Bottlenecks inevitably emerge as data volumes grow or processing logic becomes more complex, delaying crucial reporting and impacting operational integrity. Resolving these is critical for ensuring smooth data flow, maintaining operational efficiency, and guaranteeing data reliability.

A bottleneck is any factor that limits the overall throughput or speed of a batch pipeline.

Common types include: I/O bottlenecks, CPU bottlenecks, memory bottlenecks, data skew bottlenecks, network bottlenecks, and serialization/deserialization (Ser/De) bottlenecks.

Resolve bottlenecks

Both Dataflow and Serverless for Apache Spark offer robust strategies to resolve these bottlenecks.

Bottleneck
Type

Dataflow (templates and Job Builder UI)

Serverless for Apache Spark (templates)

Resource Tuning

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `a30bf6aae50ac59a` | Provenance: `recovered_local_resource`

Configure worker machine types and auto-scaling limits via UI/template parameters.

Adjust Spark properties (e.g., executor memory/cores, num-executors) in the template.

Code Optimization

Optimize custom UDFs/transforms in templates. Template developers optimize Beam logic.

Optimize your Spark application code (DataFrames, SQL, joins, repartitioning).

Data Skew Resolution

Pre-process data to mitigate skew. For advanced templates, use Beam's re-partitioning.

Implement Spark strategies in code: key salting, custom partitioning, pre-aggregation.

I/O Optimization

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

Modern performance analysis

A Dataflow job that finishes successfully isn't always an efficient one. To build robust and cost-effective batch pipelines, you need to know how to analyze their performance.

Below is a guide for a modern, streamlined workflow for diagnosing failures and optimizing slow jobs, using Dataflow's most powerful visual and AI-driven tools.

Dataflow UI

The Dataflow UI serves as a central hub for analyzing batch pipeline performance. Core analysis tools—the job graph, job logs, job metrics, and Dataflow Insights—are available as tabs directly within the Dataflow job details UI.

Tuning with Dataflow Insights

The most modern feature for optimizing your pipelines is Dataflow Insights
(opens in a new tab)
. It moves you from manual, reactive troubleshooting to an automated, proactive approach, by leveraging AI to analyze the performance metrics and execution details of your job runs.

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `467954ef982e1d66` | Provenance: `recovered_local_resource`

It automatically detects common anti-patterns and performance issues without you needing to manually sift through metrics and logs.  When you click the Dataflow Insights tab, you may see several types of recommendations:

Click each button to expand the 2 items and learn more.

Hot Key Detection
Performance Recommendations

By checking this tab first, you can often get a direct, actionable solution that saves you significant investigation time.

Visually diagnosing bottlenecks

After checking Insights, your next step is to use the Dataflow job graph
(opens in a new tab)
 to visually investigate the issue or to manually find bottlenecks. It transforms your complex code into an intuitive, visual workflow.

It is a Directed Acyclic Graph (DAG) where each node represents a PTransform (a step in your pipeline) and the edges show the flow of your PCollections (the data) between transforms.

Using the job graph, you can identify bottlenecks in two key ways:

Click each button to expand the 2 items and learn more.

Look for Slow Steps
Inspect Step Details

By visually identifying the slowest step, you can focus your optimization efforts where they will have the most impact.

Correlate with detailed metrics

To get more context on how the bottleneck affected system resources, use the job metrics
(opens in a new tab)
 tab. This view provides time-series charts for key metrics like CPU utilization and throughput.

This allows you to see if the bottleneck transform you identified in the job graph was also causing a CPU spike or a drop in throughput, helping you confirm the impact of the performance issue.

Review logs

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c2e594eba02b3d22` | Provenance: `recovered_local_resource`

If your job failed or you need to see specific error messages, the logs tab provides the most granular detail. Use the filters to narrow your search by pipeline step (to see logs only from your bottleneck transform) and by severity (to quickly find the root cause of an error).

A modern analysis workflow

Click each flashcard to learn more.

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

Spark UI and Gemini Insights

You've successfully run a Spark batch job, and it succeeded. But what happens when a job fails or runs slower than expected? In this demo, you'll learn how to investigate, debug, and optimize your Serverless for Apache Spark jobs, using the following three tools:

Click each flashcard to learn more.

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

## [recovered_html_bundle] html_bundle: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `8c783e6325f9d411` | Provenance: `recovered_local_resource`

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

Click the play button to watch the video below.

Transcript

The Spark UI (SSUI)

The Spark UI (SSUI) is an essential tool that provides a detailed, granular view of how your Spark application executed. It breaks down the job into its core components, allowing you to pinpoint the exact source of failures or performance bottlenecks.

Click each button to expand the 5 items and learn more.

Jobs
Stages
Executors
Environment
SQL/Dataframe

Custom analysis with Metrics Explorer

While the Dataproc UI and Spark UI are great, sometimes you need to create your own charts to correlate different metrics. Cloud Monitoring's Metrics Explorer
(opens in a new tab)
 is the tool for this. You can plot any of the hundreds of available Spark metrics to create custom dashboards. Serverless for Apache Spark collects Spark driver and executor metrics by default.

For more information on Spark metrics, check out the official documentation
(opens in a new tab)
 for Serverless for Apache Spark.

Next up: Quiz and hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple batch data pipeline using either Serverless for Apache Spark or Dataflow.  Choose the best tool that works for your use case or get practice with both.  As a data engineer, it's your choice!

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `539310e6657ab5ca` | Provenance: `visible_rise_state_not_full_coverage`

# Optimize batch pipeline performance

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
Identificador Rise: `RH1iW2xgWoduFyJGl0h-yfZ6EmDbjNMQ`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmd8kekq9022e07hhc35macol`

Optimization

## Bloque `cmd8keko7006o08bz2w5edwgz`

Building on your work designing scalable pipelines and managing complex transformations, in this part of the course, you will learn to optimize batch pipeline performance.

While initial design and robust transformation are crucial, optimization is key to unlocking the full potential of your data infrastructure. Unoptimized pipelines can lead to excessive costs, delayed reports, and missed business opportunities.

This lesson will cover essential techniques for analyzing and improving pipeline performance, identifying common bottlenecks, and strategies for high-throughput data loading. By the end, you'll be equipped to optimize your batch pipelines for efficiency and cost-effectiveness.

## Bloque `cmd8keiy200bj07by8ihz0mkm`

Analyzing and improving performance

Pipeline performance directly impacts Cymbal Superstore's operational efficiency and financial health.

## Bloque `cmd8kpdp1006v08bz6a76blmz`

Slow pipelines delay critical financial reporting, potentially causing compliance issues and hindering timely business decisions.

High-performing pipelines ensure timely insights, reduce cloud infrastructure costs, and free up valuable compute resources for other tasks.

## Bloque `cmd8ljm3404av347ez9x2cq17`

Analyzing pipeline performance involves understanding resource utilization, processing time, and identifying limiting factors. Key techniques are shown below.

## Bloque `cmd8lbc51003507hd2soieord`

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `db6a2d5762dbe47e` | Provenance: `visible_rise_state_not_full_coverage`

Click each flashcard to learn more.

## Bloque `cmd8lbc51003607hdbapu6a7s`

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 0

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 1

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `0e87ec7ab925d39f` | Provenance: `visible_rise_state_not_full_coverage`

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 2

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 3

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 4

Click to flip

Monitor key metrics

Click to flip

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `451eafa15132ef23` | Provenance: `visible_rise_state_not_full_coverage`

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

### Estado visible: control 5

Click to flip

Monitor key metrics

Click to flip

Continuously collect and analyze metrics such as CPU usage, memory consumption, I/O rates (reads/writes), and job completion times to gain insights into pipeline health.

Click to flip

Job profiling / Visualization

Click to flip

Use specialized tools to graphically represent job execution, and identify "hot spots" or stages where processing time is disproportionately high.

Click to flip

Data skew detection

Click to flip

Identify instances where data is unevenly distributed across workers, leading to some workers being overloaded while others are idle.

## Bloque `cmd8lk1ei04be347e2lo4w4lw`

What Google Cloud can do for you

Google Cloud provides a suite of tools specifically designed for analyzing Dataflow and Serverless for Apache Spark pipelines.

In Dataflow, the job monitoring interface
(opens in a new tab)
 offers an execution graph that highlights "hot spots" and inefficiencies. The monitoring interface provides detailed metrics, and Dataflow Insights 
(opens in a new tab)
offers automatic detection of performance issues with recommendations.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `d80b9a69cca13091` | Provenance: `visible_rise_state_not_full_coverage`

In Serverless for Apache Spark, the Spark History Server (SSUI) provides detailed execution graphs and metrics, while Cloud Logging and Cloud Monitoring enable custom dashboards and alerts. Check out this article for more detailed information on monitoring and troubleshooting for Apache Spark batch workloads
(opens in a new tab)
.

## Bloque `cmf7ff2yq003v07bw5oavgsfu`

What are bottlenecks

## Bloque `cmf7fevlj021107jg3vk19jw0`

Bottlenecks inevitably emerge as data volumes grow or processing logic becomes more complex, delaying crucial reporting and impacting operational integrity. Resolving these is critical for ensuring smooth data flow, maintaining operational efficiency, and guaranteeing data reliability.

## Bloque `cmf7fevlj021207jgh0yp2bj9`

A bottleneck is any factor that limits the overall throughput or speed of a batch pipeline.

## Bloque `cmf7fevlj021307jgcqtg3d5q`

Common types include: I/O bottlenecks, CPU bottlenecks, memory bottlenecks, data skew bottlenecks, network bottlenecks, and serialization/deserialization (Ser/De) bottlenecks.

## Bloque `cmf7fevlj021407jggdy9fgjx`

Resolve bottlenecks

Both Dataflow and Serverless for Apache Spark offer robust strategies to resolve these bottlenecks.

## Bloque `cmf7fev8e003u07a9eg2u3mtz`

Bottleneck
Type

Dataflow (templates and Job Builder UI)

Serverless for Apache Spark (templates)

Resource Tuning

Configure worker machine types and auto-scaling limits via UI/template parameters.

Adjust Spark properties (e.g., executor memory/cores, num-executors) in the template.

Code Optimization

Optimize custom UDFs/transforms in templates. Template developers optimize Beam logic.

Optimize your Spark application code (DataFrames, SQL, joins, repartitioning).

Data Skew Resolution

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `358171b7b2109444` | Provenance: `visible_rise_state_not_full_coverage`

Pre-process data to mitigate skew. For advanced templates, use Beam's re-partitioning.

Implement Spark strategies in code: key salting, custom partitioning, pre-aggregation.

I/O Optimization

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

Configure sources/sinks. Focus on file size, compression, and data partitioning in storage.

## Bloque `cmf7fipyu004107d88gat4uqm`

Modern performance analysis

## Bloque `cmf7fic7p01tp07hne8uz1wu6`

A Dataflow job that finishes successfully isn't always an efficient one. To build robust and cost-effective batch pipelines, you need to know how to analyze their performance.

Below is a guide for a modern, streamlined workflow for diagnosing failures and optimizing slow jobs, using Dataflow's most powerful visual and AI-driven tools.

## Bloque `cmf7fic7p01tq07hn460z05uc`

Dataflow UI

The Dataflow UI serves as a central hub for analyzing batch pipeline performance. Core analysis tools—the job graph, job logs, job metrics, and Dataflow Insights—are available as tabs directly within the Dataflow job details UI.

## Bloque `cmf7fic7p01tr07hngfzh5ev0`

Tuning with Dataflow Insights

The most modern feature for optimizing your pipelines is Dataflow Insights
(opens in a new tab)
. It moves you from manual, reactive troubleshooting to an automated, proactive approach, by leveraging AI to analyze the performance metrics and execution details of your job runs.

It automatically detects common anti-patterns and performance issues without you needing to manually sift through metrics and logs.  When you click the Dataflow Insights tab, you may see several types of recommendations:

## Bloque `cmf7fic7p01ts07hn7znodagc`

Click each button to expand the 2 items and learn more.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `0c58584c7b2b7e05` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7fic7p01tt07hn40ae2i2t`

Hot Key Detection
Performance Recommendations

### Estado visible: Hot Key Detection

Hot Key Detection

This is one of the most valuable insights. It alerts you when your data is not evenly distributed, a condition known as data skew.

It will identify the specific key that is causing a "hot spot" and overwhelming a single worker, which is a common cause of slowness in GroupByKey operations.

Performance Recommendations

### Estado visible: Performance Recommendations

Hot Key Detection
Performance Recommendations

For issues other than hot keys, Insights may suggest changes to your pipeline options or code structure to improve throughput or reduce cost.

## Bloque `cmf7fic7p01tu07hnatjk9835`

By checking this tab first, you can often get a direct, actionable solution that saves you significant investigation time.

## Bloque `cmf7fic7p01tv07hn9pk525c4`

Visually diagnosing bottlenecks

After checking Insights, your next step is to use the Dataflow job graph
(opens in a new tab)
 to visually investigate the issue or to manually find bottlenecks. It transforms your complex code into an intuitive, visual workflow.

It is a Directed Acyclic Graph (DAG) where each node represents a PTransform (a step in your pipeline) and the edges show the flow of your PCollections (the data) between transforms.

Using the job graph, you can identify bottlenecks in two key ways:

## Bloque `cmf7fic7p01tw07hngeqhezek`

Click each button to expand the 2 items and learn more.

## Bloque `cmf7fic7p01tx07hn6t547izh`

Look for Slow Steps
Inspect Step Details

### Estado visible: Look for Slow Steps

Look for Slow Steps

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `f46bc68152adfbeb` | Provenance: `visible_rise_state_not_full_coverage`

The graph displays timing information for each step. The most critical metric to watch is "wall time", which is the total elapsed time a transform took to execute. A step with a disproportionately high wall time is your primary bottleneck.

Inspect Step Details

### Estado visible: Inspect Step Details

Look for Slow Steps
Inspect Step Details

Click on any transform in the graph to open a details pane. Here you can see more granular information, including:

Input and output collections: See exactly what data is flowing into and out of the step.

Side inputs: Identify if the step is using additional data sources that might be slowing it down.

Step logs: Directly access the logs for just that specific step to check for errors or warnings.

## Bloque `cmf7fic7p01ty07hn6qvg7fik`

By visually identifying the slowest step, you can focus your optimization efforts where they will have the most impact.

## Bloque `cmf7fic7p01tz07hng32rh5ab`

Correlate with detailed metrics

To get more context on how the bottleneck affected system resources, use the job metrics
(opens in a new tab)
 tab. This view provides time-series charts for key metrics like CPU utilization and throughput.

This allows you to see if the bottleneck transform you identified in the job graph was also causing a CPU spike or a drop in throughput, helping you confirm the impact of the performance issue.

## Bloque `cmf7fic7p01u007hn6qvxapao`

Review logs

If your job failed or you need to see specific error messages, the logs tab provides the most granular detail. Use the filters to narrow your search by pipeline step (to see logs only from your bottleneck transform) and by severity (to quickly find the root cause of an error).

## Bloque `cmf7fic7p01u107hndwl41fd2`

A modern analysis workflow

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `7cf71c07835d0589` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7fic7p01u207hn17px6arl`

Click each flashcard to learn more.

## Bloque `cmf7fic0j003s07d53wiu84h5`

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 0

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `33ac821e5ebb2f4e` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: control 1

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 2

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 3

Click to flip

Start with Dataflow UI

Click to flip

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `cd80938f2e9b0fd3` | Provenance: `visible_rise_state_not_full_coverage`

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 4

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 5

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `110eb43c315bdb3c` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 6

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

### Estado visible: control 7

Click to flip

Start with Dataflow UI

Click to flip

First, review any recommendations.

They often point directly to the root cause of performance issues.

Click to flip

Investigate with job graph

Click to flip

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `378e6cc47e6c71b3` | Provenance: `visible_rise_state_not_full_coverage`

Second, if a bottleneck is identified, locate that step in the job graph.

If not, look for the step with the longest wall time.

Click to flip

Correlate with job metrics

Click to flip

Third, look for patterns that correspond with the bottleneck you found.

For example, a slow GroupByKey step might show high CPU utilization on one worker while others are idle.

Click to flip

Review logs for specifics

Click to flip

Use the pipeline step filter to isolate logs for your bottleneck transform.

This can help you find specific error messages or warnings that explain why the step was slow.

## Bloque `cmf7fv810004407a9fyhk9y6b`

Spark UI and Gemini Insights

## Bloque `cmf7ftwzc022u07jg0r8i4826`

You've successfully run a Spark batch job, and it succeeded. But what happens when a job fails or runs slower than expected? In this demo, you'll learn how to investigate, debug, and optimize your Serverless for Apache Spark jobs, using the following three tools:

## Bloque `cmf7ftwzc022v07jgacsc2yxl`

Click each flashcard to learn more.

## Bloque `cmf7ftwzc022w07jg2jqc8e78`

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

### Estado visible: control 0

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `d93e8f3546a5b36c` | Provenance: `visible_rise_state_not_full_coverage`

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

### Estado visible: control 1

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

### Estado visible: control 2

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

### Estado visible: control 3

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

### Estado visible: control 4

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `33bdc843bf809ca9` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: control 5

Click to flip

Dataproc UI

Click to flip

Use the Dataproc UI to check logs and high-level metrics.

Click to flip

Spark UI

Click to flip

Use Spark UI to analyze jobs, stages, and executors.

Click to flip

Metrics Explorer and Gemini

Click to flip

Use Metrics Explorer to analyze specific performance counters, and Gemini for AI-powered recommendations and actionable insights.

## Bloque `cmf7ftwzc022x07jgf4t73i32`

Click the play button to watch the video below.

## Bloque `cmhp1gna3041808er5nnpazoq`

*(sin texto visible)*

## Bloque `cmf7ftwzc022z07jg9n0bdy0r`

Transcript

### Estado visible: Transcript

Transcript

All right, so we've successfully run a Spark batch job and it looks like it's succeeded, but that's not always going to be the case. Sometimes you might run into hiccups or even failures when you run a job, and it could be because of a known issue or something completely new. The very first thing you'll want to do is check the logs.

The Dataproc UI is great because it gives you all the logs and tells you how severe they are, and you can easily hop in there and review the stack trace of the logs.

And if the logs aren't telling you the whole story, you can get some help from the metrics that are available on the same page. Here are some of the key metrics while a job is running; all the important input and output stats, like how much is being read from or written to disk, are all filtered and displayed right here for this specific job. That makes it super easy to spot if something failed.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c67f2b3cc486619d` | Provenance: `visible_rise_state_not_full_coverage`

In addition, you've also got the Spark UI. It's a handy feature in Dataproc that gives you a really straightforward way to keep an eye on your jobs and debug them. Right now, only one application has been run: 'top 20 items per City'. Last SQL. That's the PySpark job we ran in a previous demo. Click "View Details," which will open different tabs with all the related data. Let's take a quick tour.

First up is the jobs tab. Think of a job as just a high-level task that runs a bunch of commands. Here, it shows that everything worked. If something had failed, you'd see an indication of that, and you could dig into the details right here. For instance, let's check out this job. It was successful. When I click to view the details, it shows me the different stages. Stages are basically the steps inside your job. This one only has one stage. A single job can have several stages, so this is where you could figure out if an error happened in a specific one.

In the Stages tab, you'll see an overview of all the stages from all your jobs to check for any failures.

The Environment tab is where you'll find all the configuration settings and context for the Spark job. These are all the properties that were used to run our job on Dataproc Serverless. It's a good place to double check if your configs are correct. And yeah, there are a lot of them.

You can also review the executors. An executor is pretty much a worker node that's in charge of running a task. It looks like almost 490 executors were used here, and they all worked just fine. So that's good.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `1630017dec767721` | Provenance: `visible_rise_state_not_full_coverage`

Finally, there's the SQL and DataFrame tab. This one tells you about the RDD that was created while the job was running. If we look at one, for example, it shows the logical plan and RDD, which isn't super helpful on its own. Going back to the SQL DataFrame main page, click on "View Details" for the last completed query. Here's where you find the main logic. It's taking data from e-commerce orders, joining it with e-commerce items, and then grabbing the top 20 items per hour. This can be really useful for debugging too.

To view overall metrics beyond a specific batch job, use Metrics Explorer in the Cloud Console. Before you begin, ensure the Cloud Monitoring API is enabled for your project and that you have the required permissions to view metrics.

Inside Metrics Explorer, Dataproc gives you all the standard Spark metrics right out of the box, so everything from driver and executor metrics to system metrics is already enabled by default for any batch job. To find out how much CPU time my executor used, copy the explorer name, create a metric, and then under active resources, go to Dataproc batch and click on "Executor CPU time."

Right now, it'll show the executor CPU time for everything. You can narrow it down to the last 30 minutes. This is the whole executor CPU time.

To filter the metric to a single job, grab the batch ID, add a filter as "batch ID," then paste in the batch ID number. The results show that it took some time, so the executors were definitely working.

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `6724d0da73d09e02` | Provenance: `visible_rise_state_not_full_coverage`

In addition to these metrics, you can leverage AI features through insights by Gemini, which uses Gemini in Google Cloud. This tool has been trained on all sorts of failure scenarios, so if you have an error, you can just click investigate. There's a good chance it will pinpoint the exact problem and even make recommendations on how to fix it.

Remember, there are really two main reasons you'd want to debug a job. The first is obvious: it failed. The second is that it succeeded, but it just felt too slow. That's why even jobs that succeed will have an investigate button.

## Bloque `cmf7ftwzc023007jggqiccu5b`

The Spark UI (SSUI)

The Spark UI (SSUI) is an essential tool that provides a detailed, granular view of how your Spark application executed. It breaks down the job into its core components, allowing you to pinpoint the exact source of failures or performance bottlenecks.

## Bloque `cmf7ftwzc023107jg0qxn33bl`

Click each button to expand the 5 items and learn more.

## Bloque `cmf7ftwzc023207jgax9e1u4w`

Jobs
Stages
Executors
Environment
SQL/Dataframe

### Estado visible: Jobs

Jobs

A Spark job represents a high-level action in your code (like writing data to a file).  This tab shows you a list of all jobs, their duration, and status. If a job failed, this is where you start to see which part of your code triggered the error.

Stages
Executors
Environment
SQL/Dataframe

### Estado visible: Stages

Jobs
Stages

Each Spark job is broken down into stages. A stage is a set of tasks that can be executed in parallel without shuffling data.  Looking at the duration of each stage can help you identify which transformations (like a large groupBy or join) are taking the most time.

Executors
Environment
SQL/Dataframe

### Estado visible: Executors

Jobs
Stages
Executors

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `640f889412c7199e` | Provenance: `visible_rise_state_not_full_coverage`

Executors are the worker processes that run your tasks and perform data processing.  This tab shows how many executors were used, their memory and disk usage, and the number of tasks they completed. It's crucial for diagnosing resource-related issues like out-of-memory errors.

Environment
SQL/Dataframe

### Estado visible: Environment

Jobs
Stages
Executors
Environment

The environment tab details all the Spark configuration properties that were active during the job run.  This is invaluable for verifying that your job ran with the correct settings for memory, parallelism, and other performance-tuning parameters.

SQL/Dataframe

### Estado visible: SQL/Dataframe

Jobs
Stages
Executors
Environment
SQL/Dataframe

If your job uses Spark SQL, this tab shows the query plans (both logical and physical).  You can analyze the Directed Acyclic Graph (DAG) to understand how Spark is executing your queries and identify opportunities for optimization.

## Bloque `cmf7ftwzc023307jg5ms99nbp`

Custom analysis with Metrics Explorer

While the Dataproc UI and Spark UI are great, sometimes you need to create your own charts to correlate different metrics. Cloud Monitoring's Metrics Explorer
(opens in a new tab)
 is the tool for this. You can plot any of the hundreds of available Spark metrics to create custom dashboards. Serverless for Apache Spark collects Spark driver and executor metrics by default.

For more information on Spark metrics, check out the official documentation
(opens in a new tab)
 for Serverless for Apache Spark.

## Bloque `cmd8keg0a003207e69opg9a3e`

*(sin texto visible)*

## Bloque `cmfxaaayb001407cl64ffejb6`

Next up: Quiz and hands on practice

## [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c319944939055ef7` | Provenance: `visible_rise_state_not_full_coverage`

Coming up next, you'll get hands-on practice applying what you've learned by building a simple batch data pipeline using either Serverless for Apache Spark or Dataflow.  Choose the best tool that works for your use case or get practice with both.  As a data engineer, it's your choice!

Imagen visible: `images/28b7d7352a5359bd.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

