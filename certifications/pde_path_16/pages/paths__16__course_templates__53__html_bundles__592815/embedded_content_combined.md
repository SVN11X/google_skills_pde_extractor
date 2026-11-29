## Alerts and troubleshooting

Alerts and troubleshooting

Get notified early

Proactive alerting allows you to respond to issues automatically. In Google Cloud, while the logs are stored and managed in Cloud Logging, the alerting functionality itself is handled by Cloud Monitoring.

In Cloud Monitoring, you create alert policies based on time series metrics. These metrics come from two primary sources, which are ideal for different scenarios.

System metric based alerting: This is the most common type of alert, ideal for monitoring the overall health of your pipeline infrastructure.

Log based alerting: For more nuanced, business logic specific issues, you can create log-based alerts to monitor for data quality problems.

Alerts on system metrics

A robust monitoring strategy for your orchestrated workflows involves alerting on different kinds of failure modes, not just a simple "failed" state. You should monitor for outright failures, performance degradation, and issues that prevent your DAG from even starting.

System metrics are standard, built-in metrics that the Cloud Composer service automatically provides to Cloud Monitoring. They measure the operational health of your DAGs and the Composer environment itself, such as run status, duration, and parsing errors, without you needing to inspect the contents of log files.

Click the 3 buttons below to learn more on implementing system metric alerts.

Alerting on DAG Run Failures (Critical Alert)
Alerting on Performance Degradation (Slow Runs)
Alerting on DAG Parsing Errors

Alerts on log based metrics

For more nuanced, business-logic-specific issues, a more powerful approach is to create a log-based metric. This lets you turn the contents of your logs into a custom time series metric that you can monitor and alert on just like a standard system metric. This is ideal for tracking the rate of specific business-level events, like data quality failures, and is a two-step process.

Click the 2 buttons below to learn more on implementing log based metric alerts.

Create the Log-based Metric
Create the Alerting Policy

The following table summarizes the metric types and when to use them.

Metric type

	

Source

	

Use case

	

Example question it answers.




System metrics

	

Standard metrics provided by Google Cloud services (Composer, Dataflow, etc.).

	

Monitoring the health of your pipeline infrastructure.

	

"Did my daily DAG run fail?"




	

	

	




Log-based metrics

	

Custom metrics you create from a query on your application logs in Cloud Logging.

	

Monitoring application-specific events and business logic.

	

"Is there a spike in transaction validation errors?"

Watch the video below for a quick overview on creating alerts via the Google Cloud console.

Click the play button to watch the video.

Additional resources

This document describes how you can get notified when your application fails or when the performance of an application doesn't meet defined criteria. Click Alerts to learn more.

ALERTS

This document describes how to use the Google Cloud console to create a metric-based alerting policy that sends notifications when values of a metric are more than, or less than, the threshold for a specific retest window.  Click Alerting Policy to learn more.

ALERTING POLICY

This document describes how to edit, list, and view your alerting policies by using the Google Cloud console.  Click Manage Alert to learn more.

MANAGE ALERTS

This page describes how to access and use the monitoring dashboard for a Cloud Composer environment. Click Monitor DAGs to learn more.

MONITOR DAGS

This document explains how to configure notifications when a log-based metric matches criteria that you specify.  Click Log Metric to learn more.

ALERTS ON LOGS

For more information on creating alerts, check out the official documentation on metric descriptions
(opens in a new tab)
  and configuring notifications for log-based metrics
(opens in a new tab)
.

Fixing orchestrated batch pipelines

When a data pipeline doesn't run as expected on Google Cloud, it can disrupt your entire workflow and delay critical insights. As a data engineer, knowing how to efficiently diagnose and fix these issues is a key skill.

Here, you'll walk through a systematic approach to troubleshooting DAGs in Cloud Composer, so you can quickly get your batch data pipelines flowing smoothly again.

Where to start

When a DAG fails, it's easy to feel overwhelmed. Instead of guessing, follow a clear, methodical approach to pinpoint the root cause. This starts by observing the different components of your Google Cloud environment to understand what went wrong.

1

Use the  Airflow UI in Cloud Composer
(opens in a new tab)
, to visually inspect the DAG run. Look for any tasks with a failed or stuck state to quickly narrow down the problem. You can change the graph view orientation to better navigate large DAGs.

2

View the Airflow logs
(opens in a new tab)
, which you can access in the Google Cloud console. You can increase the verbosity of the logs to get more detailed messages by overriding the logging level to DEBUG. Remember to set it back to INFO after you're done to manage costs. You can also use Cloud Monitoring to review environment metrics and proactively detect issues.

Click each flashcard to learn more .

Click to flip

DAG Visualizer

Click to flip

Visually inspect your DAG to identify where a task failed or got stuck within your workflow using the Airflow UI.

Click to flip

Logs

Click to flip

Analyze the details and dive into task-specific logs to find explicit error messages and understand the root cause of the failure.

Click to flip

Cloud Monitoring

Click to flip

Check environment health and use Cloud Monitoring to look at metrics like CPU and memory usage to diagnose performance issues and other bottlenecks.

Common troubleshooting scenarios

Here are some common issues you might encounter and the high-level strategies you can use to address them.

Click each button to expand the 3 items and learn more.

Task Execution Issues
Scheduling Issues
Performance Bottlenecks

Additional resources

For more detailed information on troubleshooting and optimization, refer to the official Google Cloud documentation.

Troubleshooting DAGs: 

This is a guide to debugging common workflow problems and their solutions. Click DAGs to learn more.

DAGS

Debug Task Scheduling:

Learn how to identify and resolve issues that prevent DAGs and tasks from running on their intended schedule. Click Tasks to learn more.

TASKS

Optimize Environments:

Discover how to improve the performance and cost-effectiveness of your Cloud Composer environment. Click Environments for more information.

ENVIRONMENTS

Troubleshooting Scheduling:

An in-depth guide to resolving issues related to the Airflow scheduler and DAG processor. Click Scheduling to learn more.

SCHEDULING

Next up

On the next page, you'll take a short quiz about what you've learned so far.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Alerts and troubleshooting

Get notified early

Proactive alerting allows you to respond to issues automatically. In Google Cloud, while the logs are stored and managed in Cloud Logging, the alerting functionality itself is handled by Cloud Monitoring.

In Cloud Monitoring, you create alert policies based on time series metrics. These metrics come from two primary sources, which are ideal for different scenarios.

System metric based alerting: This is the most common type of alert, ideal for monitoring the overall health of your pipeline infrastructure.

Log based alerting: For more nuanced, business logic specific issues, you can create log-based alerts to monitor for data quality problems.

Alerts on system metrics

A robust monitoring strategy for your orchestrated workflows involves alerting on different kinds of failure modes, not just a simple "failed" state. You should monitor for outright failures, performance degradation, and issues that prevent your DAG from even starting.

System metrics are standard, built-in metrics that the Cloud Composer service automatically provides to Cloud Monitoring. They measure the operational health of your DAGs and the Composer environment itself, such as run status, duration, and parsing errors, without you needing to inspect the contents of log files.

Click the 3 buttons below to learn more on implementing system metric alerts.

Alerting on DAG Run Failures (Critical Alert)
Alerting on Performance Degradation (Slow Runs)
Alerting on DAG Parsing Errors

Alerts on log based metrics

For more nuanced, business-logic-specific issues, a more powerful approach is to create a log-based metric. This lets you turn the contents of your logs into a custom time series metric that you can monitor and alert on just like a standard system metric. This is ideal for tracking the rate of specific business-level events, like data quality failures, and is a two-step process.

Click the 2 buttons below to learn more on implementing log based metric alerts.

Create the Log-based Metric
Create the Alerting Policy

The following table summarizes the metric types and when to use them.

Metric type

	

Source

	

Use case

	

Example question it answers.




System metrics

	

Standard metrics provided by Google Cloud services (Composer, Dataflow, etc.).

	

Monitoring the health of your pipeline infrastructure.

	

"Did my daily DAG run fail?"




	

	

	




Log-based metrics

	

Custom metrics you create from a query on your application logs in Cloud Logging.

	

Monitoring application-specific events and business logic.

	

"Is there a spike in transaction validation errors?"

Watch the video below for a quick overview on creating alerts via the Google Cloud console.

Click the play button to watch the video.

Additional resources

This document describes how you can get notified when your application fails or when the performance of an application doesn't meet defined criteria. Click Alerts to learn more.

ALERTS

This document describes how to use the Google Cloud console to create a metric-based alerting policy that sends notifications when values of a metric are more than, or less than, the threshold for a specific retest window.  Click Alerting Policy to learn more.

ALERTING POLICY

This document describes how to edit, list, and view your alerting policies by using the Google Cloud console.  Click Manage Alert to learn more.

MANAGE ALERTS

This page describes how to access and use the monitoring dashboard for a Cloud Composer environment. Click Monitor DAGs to learn more.

MONITOR DAGS

This document explains how to configure notifications when a log-based metric matches criteria that you specify.  Click Log Metric to learn more.

ALERTS ON LOGS

For more information on creating alerts, check out the official documentation on metric descriptions
(opens in a new tab)
  and configuring notifications for log-based metrics
(opens in a new tab)
.

Fixing orchestrated batch pipelines

When a data pipeline doesn't run as expected on Google Cloud, it can disrupt your entire workflow and delay critical insights. As a data engineer, knowing how to efficiently diagnose and fix these issues is a key skill.

Here, you'll walk through a systematic approach to troubleshooting DAGs in Cloud Composer, so you can quickly get your batch data pipelines flowing smoothly again.

Where to start

When a DAG fails, it's easy to feel overwhelmed. Instead of guessing, follow a clear, methodical approach to pinpoint the root cause. This starts by observing the different components of your Google Cloud environment to understand what went wrong.

1

Use the  Airflow UI in Cloud Composer
(opens in a new tab)
, to visually inspect the DAG run. Look for any tasks with a failed or stuck state to quickly narrow down the problem. You can change the graph view orientation to better navigate large DAGs.

2

View the Airflow logs
(opens in a new tab)
, which you can access in the Google Cloud console. You can increase the verbosity of the logs to get more detailed messages by overriding the logging level to DEBUG. Remember to set it back to INFO after you're done to manage costs. You can also use Cloud Monitoring to review environment metrics and proactively detect issues.

Click each flashcard to learn more .

Click to flip

DAG Visualizer

Click to flip

Visually inspect your DAG to identify where a task failed or got stuck within your workflow using the Airflow UI.

Click to flip

Logs

Click to flip

Analyze the details and dive into task-specific logs to find explicit error messages and understand the root cause of the failure.

Click to flip

Cloud Monitoring

Click to flip

Check environment health and use Cloud Monitoring to look at metrics like CPU and memory usage to diagnose performance issues and other bottlenecks.

Common troubleshooting scenarios

Here are some common issues you might encounter and the high-level strategies you can use to address them.

Click each button to expand the 3 items and learn more.

Task Execution Issues
Scheduling Issues
Performance Bottlenecks

Additional resources

For more detailed information on troubleshooting and optimization, refer to the official Google Cloud documentation.

Troubleshooting DAGs: 

This is a guide to debugging common workflow problems and their solutions. Click DAGs to learn more.

DAGS

Debug Task Scheduling:

Learn how to identify and resolve issues that prevent DAGs and tasks from running on their intended schedule. Click Tasks to learn more.

TASKS

Optimize Environments:

Discover how to improve the performance and cost-effectiveness of your Cloud Composer environment. Click Environments for more information.

ENVIRONMENTS

Troubleshooting Scheduling:

An in-depth guide to resolving issues related to the Airflow scheduler and DAG processor. Click Scheduling to learn more.

SCHEDULING

Next up

On the next page, you'll take a short quiz about what you've learned so far.