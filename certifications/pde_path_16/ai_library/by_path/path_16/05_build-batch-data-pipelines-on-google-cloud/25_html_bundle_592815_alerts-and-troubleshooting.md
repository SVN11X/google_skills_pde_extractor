# Alerts and troubleshooting

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592815` (kind: `html_bundle`, order: 25)
- Chunks: 20 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815

## [page] Orchestrate and monitor batch data pipelines - Alerts and troubleshooting | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `fe7234e1d998ddfd` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Alerts and troubleshooting | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `f6629b84b9af4e82` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `27f740e19be38295` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `97e79bca17137f34` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `331abb023a39320d` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `d5cb0623509b42c4` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `1eb6e73f7743c1d4` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `4a6cd0e319249fdd` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `56b08e583ccc0c0e` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `67075d61d7b9ebda` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `6b4a46386be297ff` | Provenance: `visible_rise_state_not_full_coverage`

# Alerts and troubleshooting

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
Identificador Rise: `bmTsDdP5HobYFZ5KtDSKHCAyaQSgUOTL`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `Rrz2Gb5ZyT4byFvL15yBz-TLYRWYFK5J`

Get notified early

## Bloque `dh-vjAqmz-bdemWhIFEBBsFoShucB9QU`

Proactive alerting allows you to respond to issues automatically. In Google Cloud, while the logs are stored and managed in Cloud Logging, the alerting functionality itself is handled by Cloud Monitoring.

In Cloud Monitoring, you create alert policies based on time series metrics. These metrics come from two primary sources, which are ideal for different scenarios.

System metric based alerting: This is the most common type of alert, ideal for monitoring the overall health of your pipeline infrastructure.

Log based alerting: For more nuanced, business logic specific issues, you can create log-based alerts to monitor for data quality problems.

## Bloque `F11bDg_ac17mPr5GpRZVCwcE6gHUp7-6`

Alerts on system metrics

A robust monitoring strategy for your orchestrated workflows involves alerting on different kinds of failure modes, not just a simple "failed" state. You should monitor for outright failures, performance degradation, and issues that prevent your DAG from even starting.

System metrics are standard, built-in metrics that the Cloud Composer service automatically provides to Cloud Monitoring. They measure the operational health of your DAGs and the Composer environment itself, such as run status, duration, and parsing errors, without you needing to inspect the contents of log files.

## Bloque `cmezei1jq01zs347g75f6fomz`

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `bed9eb390bff115b` | Provenance: `visible_rise_state_not_full_coverage`

Click the 3 buttons below to learn more on implementing system metric alerts.

## Bloque `fPi8caAwFhvJLv74ztlHrNSxIgXtXkRk`

Alerting on DAG Run Failures (Critical Alert)
Alerting on Performance Degradation (Slow Runs)
Alerting on DAG Parsing Errors

### Estado visible: Alerting on DAG Run Failures (Critical Alert)

Alerting on DAG Run Failures (Critical Alert)

This is the most fundamental alert to ensure you are notified immediately if a DAG run fails.

From the Cloud Logging or Cloud Monitoring main page, in the left-side menu, navigate to Alerting and click Create Policy.

Select a metric: Search for the Cloud Composer metric DAG runs (composer.googleapis.com/dag/run/count).

Filter the data:  For example, add two filters: dag_id = "cymbal_financial_daily_processing" and state = "failed".

Configure the trigger: Set the condition to fire if the metric is above a threshold of 0 for 1 minute.

Configure notifications: Choose a notification channel (like email or Slack) to notify you and/or your team.

Alerting on Performance Degradation (Slow Runs)
Alerting on DAG Parsing Errors

### Estado visible: Alerting on Performance Degradation (Slow Runs)

Alerting on DAG Run Failures (Critical Alert)
Alerting on Performance Degradation (Slow Runs)

A DAG that succeeds but takes 10 times longer than usual can be a sign of a serious problem. This alert helps you catch performance regressions.

Select a metric: Search for the Cloud Composer metric DAG run duration (composer.googleapis.com/dag/run/duration).

Filter the data: For example, filter for dag_id = "cymbal_financial_daily_processing".

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `13963df36e24a4e7` | Provenance: `visible_rise_state_not_full_coverage`

Configure the trigger: Set the condition to fire if the metric is above a threshold that represents your Service Level Objective (SLO), for example, 90 minutes, for an alignment period of 5 minutes.

Alerting on DAG Parsing Errors

### Estado visible: Alerting on DAG Parsing Errors

Alerting on DAG Run Failures (Critical Alert)
Alerting on Performance Degradation (Slow Runs)
Alerting on DAG Parsing Errors

Sometimes, a syntax error or import issue can prevent Composer from even loading your DAG file. This alert notifies you if your DAG code itself is broken.

Select a metric: Search for the Composer metric Unhealthy DAG files (composer.googleapis.com/dag_processing/unhealthy_dag_file_count).

Configure the trigger: Set the condition to fire if the metric is above a threshold of 0 for 5 minutes.

## Bloque `lsqydjEN-sjCXhscFIyMaZKV4FQOGAcb`

Alerts on log based metrics

For more nuanced, business-logic-specific issues, a more powerful approach is to create a log-based metric. This lets you turn the contents of your logs into a custom time series metric that you can monitor and alert on just like a standard system metric. This is ideal for tracking the rate of specific business-level events, like data quality failures, and is a two-step process.

## Bloque `Ia-omOKpWyEsJSiN5t7mPwr9bjRAllej`

Click the 2 buttons below to learn more on implementing log based metric alerts.

## Bloque `Oy7aaw5aCnSLM8EW9LwzVp0gTp8kn6r6`

Create the Log-based Metric
Create the Alerting Policy

### Estado visible: Create the Log-based Metric

Create the Log-based Metric

Navigate to Logs-based Metrics in Cloud Logging and click Create Metric.

Metric type: Choose Counter, since you want to count the number of errors.

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `e0e083a24ac3af40` | Provenance: `visible_rise_state_not_full_coverage`

Details: Give the metric a name, like transaction_validation_errors, for example.

Filter: Use a query to isolate the specific error logs, for example: resource.type="dataflow_job" AND jsonPayload.pipeline_stage="validation" AND severity="ERROR"

Click Create Metric. Cloud Logging will now count every new log entry that matches this filter and expose it as a new custom metric.

Create the Alerting Policy

### Estado visible: Create the Alerting Policy

Create the Log-based Metric
Create the Alerting Policy

Navigate to Alerting and click Create Policy.

Select a metric: Search for your new custom metric, for example: logging/user/transaction_validation_errors.

Configure the trigger: Set the condition to fire if the delta value (the rate of change) of the metric is above a threshold of 100 for an alignment period of 15 minutes.

Configure notifications: As before, choose your preferred notification channel.

With this policy, you are not just alerting on a raw count of logs, but on the rate of errors, which is a much more robust way to detect a sudden data quality issue.

## Bloque `alfuSXmPqHU4o3g20LK_-doooGPnZm5b`

The following table summarizes the metric types and when to use them.

## Bloque `wk4bvACsEpM9QRLN_MO0RuhdppO1nIit`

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

## Bloque `FPp25vSKSV1hLytdOLYZu71o84ctlc-_`

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `f6ebf9e3f45d1496` | Provenance: `visible_rise_state_not_full_coverage`

Watch the video below for a quick overview on creating alerts via the Google Cloud console.

Click the play button to watch the video.

## Bloque `JNipRavujD6o5Bwf4z8bLtxFbqFVqZ_u`

*(sin texto visible)*

## Bloque `cmezemyek001m07cwgbpqfgjf`

Additional resources

## Bloque `cmezemq7z00bc07hnh7fl4f76`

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

## Bloque `F6tTfmaDMW7NBMXDSmxGRslCA3NTuJ7I`

For more information on creating alerts, check out the official documentation on metric descriptions
(opens in a new tab)
  and configuring notifications for log-based metrics
(opens in a new tab)
.

## Bloque `cmf7hkjr6005707bq4jkx4fb0`

Fixing orchestrated batch pipelines

## Bloque `cmf7hkbbm023r07i17ua28auk`

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `9433215965dd7253` | Provenance: `visible_rise_state_not_full_coverage`

When a data pipeline doesn't run as expected on Google Cloud, it can disrupt your entire workflow and delay critical insights. As a data engineer, knowing how to efficiently diagnose and fix these issues is a key skill.

Here, you'll walk through a systematic approach to troubleshooting DAGs in Cloud Composer, so you can quickly get your batch data pipelines flowing smoothly again.

## Bloque `cmf7hkbbm023s07i15w2hcydt`

Where to start

When a DAG fails, it's easy to feel overwhelmed. Instead of guessing, follow a clear, methodical approach to pinpoint the root cause. This starts by observing the different components of your Google Cloud environment to understand what went wrong.

## Bloque `cmf7hkbbm023t07i1b7pk7uiq`

1

Use the  Airflow UI in Cloud Composer
(opens in a new tab)
, to visually inspect the DAG run. Look for any tasks with a failed or stuck state to quickly narrow down the problem. You can change the graph view orientation to better navigate large DAGs.

2

View the Airflow logs
(opens in a new tab)
, which you can access in the Google Cloud console. You can increase the verbosity of the logs to get more detailed messages by overriding the logging level to DEBUG. Remember to set it back to INFO after you're done to manage costs. You can also use Cloud Monitoring to review environment metrics and proactively detect issues.

## Bloque `cmf7hkbbm023u07i13b0u94p4`

Click each flashcard to learn more .

## Bloque `cmf7hkbbm023v07i12rae0xxs`

Click to flip

DAG Visualizer

Click to flip

Visually inspect your DAG to identify where a task failed or got stuck within your workflow using the Airflow UI.

Click to flip

Logs

Click to flip

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `6fc8a8f9c5802b86` | Provenance: `visible_rise_state_not_full_coverage`

Analyze the details and dive into task-specific logs to find explicit error messages and understand the root cause of the failure.

Click to flip

Cloud Monitoring

Click to flip

Check environment health and use Cloud Monitoring to look at metrics like CPU and memory usage to diagnose performance issues and other bottlenecks.

### Estado visible: control 0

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

### Estado visible: control 1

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

### Estado visible: control 2

Click to flip

DAG Visualizer

Click to flip

Visually inspect your DAG to identify where a task failed or got stuck within your workflow using the Airflow UI.

Click to flip

Logs

Click to flip

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `75761235bfe3f4f4` | Provenance: `visible_rise_state_not_full_coverage`

Analyze the details and dive into task-specific logs to find explicit error messages and understand the root cause of the failure.

Click to flip

Cloud Monitoring

Click to flip

Check environment health and use Cloud Monitoring to look at metrics like CPU and memory usage to diagnose performance issues and other bottlenecks.

### Estado visible: control 3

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

### Estado visible: control 4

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

### Estado visible: control 5

Click to flip

DAG Visualizer

Click to flip

Visually inspect your DAG to identify where a task failed or got stuck within your workflow using the Airflow UI.

Click to flip

Logs

Click to flip

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `19bedee7ddeb9308` | Provenance: `visible_rise_state_not_full_coverage`

Analyze the details and dive into task-specific logs to find explicit error messages and understand the root cause of the failure.

Click to flip

Cloud Monitoring

Click to flip

Check environment health and use Cloud Monitoring to look at metrics like CPU and memory usage to diagnose performance issues and other bottlenecks.

## Bloque `cmf7hkbbm023w07i1hplo3qws`

Common troubleshooting scenarios

Here are some common issues you might encounter and the high-level strategies you can use to address them.

## Bloque `cmf7hkbbm023x07i11lm77n2f`

Click each button to expand the 3 items and learn more.

## Bloque `cmf7hkbbm023y07i1gre2guwr`

Task Execution Issues
Scheduling Issues
Performance Bottlenecks

### Estado visible: Task Execution Issues

Task Execution Issues

If your tasks fail, it could be due to a bug in your code, or a resource-related issue. A common problem is an Airflow worker running out of memory.

You can fix this by optimizing your code or upgrading to a larger environment size.

Scheduling Issues
Performance Bottlenecks

### Estado visible: Scheduling Issues

Task Execution Issues
Scheduling Issues

If your DAGs are not running on schedule or tasks get stuck in queued or running states, it could be due to issues with the DAG processor or scheduler.

This could be preventing your batch jobs from starting at all, or from moving on to the next step after a previous task is completed. This is a critical issue because it directly impacts the timeliness of your data delivery.

## [rise_deep_observation] Observación: 592815
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `3baf0e3a788cb8fa` | Provenance: `visible_rise_state_not_full_coverage`

A common cause is a mismatch between the DAG's execution_date and start_date. You can also improve scheduling performance by optimizing the Airflow database
(opens in a new tab)
, which ensures the core of your orchestration system is healthy and can handle the demands of your batch workflows, thus improving reliability and performance.

Performance Bottlenecks

### Estado visible: Performance Bottlenecks

Task Execution Issues
Scheduling Issues
Performance Bottlenecks

Performance issues are often due to inefficient resource utilization or bottlenecks from large shuffle operations or data skew.

You can address these by tuning your environment and optimizing your DAGs.

## Bloque `cmf7hkbbm023z07i1cgha0vqv`

Additional resources

For more detailed information on troubleshooting and optimization, refer to the official Google Cloud documentation.

## Bloque `cmf7hkb2d005607bq33r030gb`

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

## Bloque `VakbSwlF_stZCJKlJ2raVRJVqn5MGIF_`

*(sin texto visible)*

## Bloque `cmfxc7wzz005207djd6aeeeiz`

Next up

On the next page, you'll take a short quiz about what you've learned so far.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

