# Unified observability

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592814` (kind: `html_bundle`, order: 24)
- Chunks: 16 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814

## [page] Orchestrate and monitor batch data pipelines - Unified observability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `29dfe48b8760a640` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Unified observability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `2cd3ab37517d7e02` | Provenance: `recovered_local_resource`

## Unified observability

Unified observability

Designing pipeline solutions

Welcome to this lesson on monitoring and troubleshooting orchestrated pipelines. You've learned now to orchestrate your complex batch workflows with Cloud Composer. But building and deploying is only half the battle.

Production systems are dynamic and
issues will arise.

For Cymbal Superstore, a "successful" DAG run isn't enough.

What if it succeeded but took ten hours instead of one?

What if it processed zero records?

This lesson is about achieving true operational excellence. You will focus on

Implementing unified observability, to create a single, clear view of your pipeline's health.

Configuring proactive alerting, to warn you about issues before your users do.

Employing systematic troubleshooting strategies to ensure the long-term health and reliability of your data pipelines.

Fragmented monitoring strategies

The daily financial report at Cymbal Superstore is late. The executive team wants to know why and your data engineering team needs to find the root cause immediately.

Is the issue in the Composer DAG scheduler?

Did the Dataflow ingestion job hang?

Did the Serverless for Apache Spark aggregation job fail?

To figure out why, you have to dig through separate logs for Composer, Dataflow, and Spark. Hunting for clues in different places while the clock is ticking is stressful and slow.

In a complex, orchestrated system, looking at each component's logs and metrics in isolation is slow and inefficient. It is difficult to understand the overall workflow when focused on individual components. This is why a fragmented monitoring strategy is a liability.

Unified observability

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `8e8a66fc8dbad7c2` | Provenance: `recovered_local_resource`

The modern solution is unified observability - having a single place or view, where you can correlate signals from across your entire system. It’s not just about collecting logs and metrics; it’s about seeing how a performance spike in one service relates to an error message in another.

On Google Cloud, this is achieved through the tight integration of Cloud Monitoring
(opens in a new tab)
 and Cloud Logging
(opens in a new tab)
. All Google Cloud services, including Composer, Dataflow, and Serverless for Apache Spark, automatically send their metrics and logs to these central services.

This allows you to build a holistic view of your entire orchestrated workflow—from the Composer task status down to the performance of an individual Dataflow worker—all in one place. This ability to correlate a metric spike in a Monitoring dashboard directly to the relevant error logs in Logging is what transforms troubleshooting from a reactive chore into a proactive science.

Proactive monitoring

Effective monitoring allows you to detect performance regressions, spot data quality issues, and debug failures quickly. To assess pipeline health, you will track key metrics that provide a holistic view of performance and reliability. These include:

Click each button to expand the 3 items and learn more.

Workflow Health
Data Health
Performance and Cost

Instead of just looking at these metrics individually, the best practice is to assemble them into a dedicated custom dashboard in Cloud Monitoring.  For more details, check out the official documentation
(opens in a new tab)
 on creating custom dashboards in Cloud Monitoring

Transcript

Structured logs

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `32b6e509d233725e` | Provenance: `recovered_local_resource`

Your dashboards are excellent for spotting trends, but when a pipeline job fails at 3 AM or performance slowly degrades over a week, you need to find the specific error log entry—the "needle in the haystack."

Manually searching through potentially terabytes of log files from thousands of distributed workers is impossible. Furthermore, you shouldn't have to stare at a dashboard all day. Your system should actively inform you when something goes wrong, from infrastructure failures to subtle data quality issues.

This is where you move from passive monitoring to active, actionable insights.

Concepts for deep observability

On Google Cloud, you can achieve deep observability by leveraging two core capabilities of the Cloud Logging suite:

Centralized log analysis: Cloud Logging is a fully managed service that automatically ingests, stores, and analyzes log data from every component in your pipeline—Composer, Dataflow, and Serverless for Apache Spark. By writing structured logs (machine-readable JSON), you transform your logs from simple text into a powerful, queryable database to pinpoint the root cause of any issue.

Proactive alerting: You can create policies that automatically notify you when specific conditions are met. This includes not only system-level metrics (like a job failure) but also alerts based on the content of the logs themselves (a log-based alert), such as a sudden spike in data validation errors.

Batch pipeline logging

STEP 1: STRUCTURED LOGS
STEP 2: LOG EXPLORER
STEP 3: ANALYSIS WITH SQL

The foundation of all advanced analysis is emitting high-quality, structured logs from your Dataflow or Spark code.

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `4518e7f8a1aa18a3` | Provenance: `recovered_local_resource`

By logging a JSON payload, you are adding critical, queryable context to your log entries, such as the specific business transaction that failed and the unique ID of the orchestrated workflow it belonged to.

The following is an example of Python code used in a DAG for structured logging in for Dataflow or Apache Spark workloads.

Code for structured logs

Watch the following video which covers structured logging and other Cloud Logging best practices.

Additional resources

Google Cloud's Well-Architected Framework: Operational excellence. Click Observability to learn more.

OBSERVABILITY

Cloud Logging's log buckets are a feature that allows you to store and organize your log entries for analysis and retention. Click Log Buckets to learn more.

LOG BUCKETS

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Unified observability

Designing pipeline solutions

Welcome to this lesson on monitoring and troubleshooting orchestrated pipelines. You've learned now to orchestrate your complex batch workflows with Cloud Composer. But building and deploying is only half the battle.

Production systems are dynamic and
issues will arise.

For Cymbal Superstore, a "successful" DAG run isn't enough.

What if it succeeded but took ten hours instead of one?

What if it processed zero records?

This lesson is about achieving true operational excellence. You will focus on

Implementing unified observability, to create a single, clear view of your pipeline's health.

Configuring proactive alerting, to warn you about issues before your users do.

Employing systematic troubleshooting strategies to ensure the long-term health and reliability of your data pipelines.

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `21b4ee9c0d03ad29` | Provenance: `recovered_local_resource`

Fragmented monitoring strategies

The daily financial report at Cymbal Superstore is late. The executive team wants to know why and your data engineering team needs to find the root cause immediately.

Is the issue in the Composer DAG scheduler?

Did the Dataflow ingestion job hang?

Did the Serverless for Apache Spark aggregation job fail?

To figure out why, you have to dig through separate logs for Composer, Dataflow, and Spark. Hunting for clues in different places while the clock is ticking is stressful and slow.

In a complex, orchestrated system, looking at each component's logs and metrics in isolation is slow and inefficient. It is difficult to understand the overall workflow when focused on individual components. This is why a fragmented monitoring strategy is a liability.

Unified observability

The modern solution is unified observability - having a single place or view, where you can correlate signals from across your entire system. It’s not just about collecting logs and metrics; it’s about seeing how a performance spike in one service relates to an error message in another.

On Google Cloud, this is achieved through the tight integration of Cloud Monitoring
(opens in a new tab)
 and Cloud Logging
(opens in a new tab)
. All Google Cloud services, including Composer, Dataflow, and Serverless for Apache Spark, automatically send their metrics and logs to these central services.

This allows you to build a holistic view of your entire orchestrated workflow—from the Composer task status down to the performance of an individual Dataflow worker—all in one place. This ability to correlate a metric spike in a Monitoring dashboard directly to the relevant error logs in Logging is what transforms troubleshooting from a reactive chore into a proactive science.

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `37ba272f6595036c` | Provenance: `recovered_local_resource`

Proactive monitoring

Effective monitoring allows you to detect performance regressions, spot data quality issues, and debug failures quickly. To assess pipeline health, you will track key metrics that provide a holistic view of performance and reliability. These include:

Click each button to expand the 3 items and learn more.

Workflow Health
Data Health
Performance and Cost

Instead of just looking at these metrics individually, the best practice is to assemble them into a dedicated custom dashboard in Cloud Monitoring.  For more details, check out the official documentation
(opens in a new tab)
 on creating custom dashboards in Cloud Monitoring

Transcript

Structured logs

Your dashboards are excellent for spotting trends, but when a pipeline job fails at 3 AM or performance slowly degrades over a week, you need to find the specific error log entry—the "needle in the haystack."

Manually searching through potentially terabytes of log files from thousands of distributed workers is impossible. Furthermore, you shouldn't have to stare at a dashboard all day. Your system should actively inform you when something goes wrong, from infrastructure failures to subtle data quality issues.

This is where you move from passive monitoring to active, actionable insights.

Concepts for deep observability

On Google Cloud, you can achieve deep observability by leveraging two core capabilities of the Cloud Logging suite:

## [recovered_html_bundle] html_bundle: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `ac45eec156c7ebfb` | Provenance: `recovered_local_resource`

Centralized log analysis: Cloud Logging is a fully managed service that automatically ingests, stores, and analyzes log data from every component in your pipeline—Composer, Dataflow, and Serverless for Apache Spark. By writing structured logs (machine-readable JSON), you transform your logs from simple text into a powerful, queryable database to pinpoint the root cause of any issue.

Proactive alerting: You can create policies that automatically notify you when specific conditions are met. This includes not only system-level metrics (like a job failure) but also alerts based on the content of the logs themselves (a log-based alert), such as a sudden spike in data validation errors.

Batch pipeline logging

STEP 1: STRUCTURED LOGS
STEP 2: LOG EXPLORER
STEP 3: ANALYSIS WITH SQL

The foundation of all advanced analysis is emitting high-quality, structured logs from your Dataflow or Spark code.

By logging a JSON payload, you are adding critical, queryable context to your log entries, such as the specific business transaction that failed and the unique ID of the orchestrated workflow it belonged to.

The following is an example of Python code used in a DAG for structured logging in for Dataflow or Apache Spark workloads.

Code for structured logs

Watch the following video which covers structured logging and other Cloud Logging best practices.

Additional resources

Google Cloud's Well-Architected Framework: Operational excellence. Click Observability to learn more.

OBSERVABILITY

Cloud Logging's log buckets are a feature that allows you to store and organize your log entries for analysis and retention. Click Log Buckets to learn more.

LOG BUCKETS

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `38937f1b0347f475` | Provenance: `visible_rise_state_not_full_coverage`

# Unified observability

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
Identificador Rise: `3akoXtEONG9xdZqz_NAfRA2YRyiaPhvW`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmex3fiha08ux07ja5jys0mgw`

Designing pipeline solutions

## Bloque `cmex424vh00g707dgdq7p6iws`

Welcome to this lesson on monitoring and troubleshooting orchestrated pipelines. You've learned now to orchestrate your complex batch workflows with Cloud Composer. But building and deploying is only half the battle.

## Bloque `cmez3xj3n000a07ge9vm04dn1`

Production systems are dynamic and
issues will arise.

## Bloque `cmez3x24801o6347hurbskotg`

For Cymbal Superstore, a "successful" DAG run isn't enough.

What if it succeeded but took ten hours instead of one?

What if it processed zero records?

This lesson is about achieving true operational excellence. You will focus on

## Bloque `cmez46gse000d07dd23ape2by`

Implementing unified observability, to create a single, clear view of your pipeline's health.

Configuring proactive alerting, to warn you about issues before your users do.

Employing systematic troubleshooting strategies to ensure the long-term health and reliability of your data pipelines.

## Bloque `cmez4davt000d07ex1had4q0x`

Fragmented monitoring strategies

## Bloque `cmez4c87o01r1347h6xfsrv5i`

The daily financial report at Cymbal Superstore is late. The executive team wants to know why and your data engineering team needs to find the root cause immediately.

## Bloque `cmex3fiha08uy07ja9eyq8igh`

Is the issue in the Composer DAG scheduler?

Did the Dataflow ingestion job hang?

Did the Serverless for Apache Spark aggregation job fail?

## Bloque `cmex3fiha08v007ja3xmacvgj`

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `e51b813a913836a4` | Provenance: `visible_rise_state_not_full_coverage`

To figure out why, you have to dig through separate logs for Composer, Dataflow, and Spark. Hunting for clues in different places while the clock is ticking is stressful and slow.

In a complex, orchestrated system, looking at each component's logs and metrics in isolation is slow and inefficient. It is difficult to understand the overall workflow when focused on individual components. This is why a fragmented monitoring strategy is a liability.

## Bloque `cmex3fiha08uz07jah5bpbwuh`

Unified observability

## Bloque `cmez4gals01uf347hqu8m71fl`

The modern solution is unified observability - having a single place or view, where you can correlate signals from across your entire system. It’s not just about collecting logs and metrics; it’s about seeing how a performance spike in one service relates to an error message in another.

On Google Cloud, this is achieved through the tight integration of Cloud Monitoring
(opens in a new tab)
 and Cloud Logging
(opens in a new tab)
. All Google Cloud services, including Composer, Dataflow, and Serverless for Apache Spark, automatically send their metrics and logs to these central services.

This allows you to build a holistic view of your entire orchestrated workflow—from the Composer task status down to the performance of an individual Dataflow worker—all in one place. This ability to correlate a metric spike in a Monitoring dashboard directly to the relevant error logs in Logging is what transforms troubleshooting from a reactive chore into a proactive science.

## Bloque `cmex3fiha08v107ja5x3r6v11`

Proactive monitoring

## Bloque `cmex3fiha08v207ja33r9f0il`

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `812bc60d6f7b89f3` | Provenance: `visible_rise_state_not_full_coverage`

Effective monitoring allows you to detect performance regressions, spot data quality issues, and debug failures quickly. To assess pipeline health, you will track key metrics that provide a holistic view of performance and reliability. These include:

## Bloque `cmez572ij003p07lpeus27l65`

Click each button to expand the 3 items and learn more.

## Bloque `cmez572ij003q07lp6oko8gqv`

Workflow Health
Data Health
Performance and Cost

### Estado visible: Workflow Health

Workflow Health

DAG run duration

Task success/failure rate

Task retry count

Data Health
Performance and Cost

### Estado visible: Data Health

Workflow Health
Data Health

Data freshness/lag (how late is the data?)

Processed record count

Dead letter queue (DLQ) count

Performance and Cost

### Estado visible: Performance and Cost

Workflow Health
Data Health
Performance and Cost

Resource utilization (Dataflow vCPU, Spark executor memory)

BigQuery slot usage

## Bloque `cmez5dguh01x4347hv7mt1u40`

Instead of just looking at these metrics individually, the best practice is to assemble them into a dedicated custom dashboard in Cloud Monitoring.  For more details, check out the official documentation
(opens in a new tab)
 on creating custom dashboards in Cloud Monitoring

## Bloque `cmez5il4a003u07lp1ayg1tu5`

*(sin texto visible)*

## Bloque `cmg7ah1dp00zn07f14uk59rmq`

Transcript

### Estado visible: Transcript

Transcript

Give me one minute, and I'll show you

how Cloud Monitoring can help you monitor, troubleshoot,

and improve your infrastructure and applications performance.

Cloud Monitoring is a critical component

of Google Cloud's observability offerings

and provides visibility across your apps and infrastructure,

regardless of whether your app is running

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `9ca15d2080823c37` | Provenance: `visible_rise_state_not_full_coverage`

in Google Cloud, On-Premises, or in other clouds.

It automatically captures metrics

and allows you to define custom metrics

unique to your application and business use cases.

Using the Metrics Explorer and Monitoring Query Language,

you can analyze these metrics on the fly,

identifying correlations,

and easily add the corresponding charts

to a dashboard.

Cloud Monitoring provides a consolidated view

of the health and performance of your apps and infrastructure,

making it easy to spot anomalies

using Google's data visualization tools,

out-of-the-box dashboards,

where you can easily create your own custom dashboards.

But we know you can't sit around all day looking at dashboards,

so Cloud Monitoring provides alerting where you can create policies

to alert on performance metrics, uptime, and service level objectives.

Using Cloud Monitoring is simple,

you can access it on the Google Cloud Console

or using the APIs.

If you're using GKE,

Monitoring is enabled by default for your clusters.

For VM, simply install our agent to get started.

For all GCP services,

Cloud Monitoring is pre-configured to automatically collect metrics.

It is free to monitor all your GCP metrics

and comes with a very generous free tier for custom metrics.

This makes it easier to get started and affordable pricing thereafter.

So next time you're looking to monitor your applications and services,

take a minute to look at Cloud Monitoring.

To learn more, check out cloud.google.com/monitoring.

## Bloque `cmf7hfp3l004u07f82048gpxx`

Structured logs

## Bloque `cmf7hf9iy023607i1fw1ebysr`

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `7be19bceb13c6ccf` | Provenance: `visible_rise_state_not_full_coverage`

Your dashboards are excellent for spotting trends, but when a pipeline job fails at 3 AM or performance slowly degrades over a week, you need to find the specific error log entry—the "needle in the haystack."

Manually searching through potentially terabytes of log files from thousands of distributed workers is impossible. Furthermore, you shouldn't have to stare at a dashboard all day. Your system should actively inform you when something goes wrong, from infrastructure failures to subtle data quality issues.

This is where you move from passive monitoring to active, actionable insights.

## Bloque `cmf7hf9iy023707i13g9e37d2`

Concepts for deep observability

## Bloque `cmf7hf9iy023807i1ckdc0qro`

On Google Cloud, you can achieve deep observability by leveraging two core capabilities of the Cloud Logging suite:

Centralized log analysis: Cloud Logging is a fully managed service that automatically ingests, stores, and analyzes log data from every component in your pipeline—Composer, Dataflow, and Serverless for Apache Spark. By writing structured logs (machine-readable JSON), you transform your logs from simple text into a powerful, queryable database to pinpoint the root cause of any issue.

Proactive alerting: You can create policies that automatically notify you when specific conditions are met. This includes not only system-level metrics (like a job failure) but also alerts based on the content of the logs themselves (a log-based alert), such as a sudden spike in data validation errors.

## Bloque `cmf7hf9iy023907i179wd6s96`

Batch pipeline logging

## Bloque `cmf7hf9iy023a07i12ldk7ek7`

STEP 1: STRUCTURED LOGS
STEP 2: LOG EXPLORER
STEP 3: ANALYSIS WITH SQL

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `c521fa639b75b9c0` | Provenance: `visible_rise_state_not_full_coverage`

The foundation of all advanced analysis is emitting high-quality, structured logs from your Dataflow or Spark code.

By logging a JSON payload, you are adding critical, queryable context to your log entries, such as the specific business transaction that failed and the unique ID of the orchestrated workflow it belonged to.

### Estado visible: STEP 2: LOG EXPLORER

STEP 1: STRUCTURED LOGS
STEP 2: LOG EXPLORER
STEP 3: ANALYSIS WITH SQL

When a problem occurs, your primary tool for investigation is the Logs Explorer
(opens in a new tab)
 in the Google Cloud console. Imagine your Spark Executor CPU Utilization chart shows a sudden drop to zero, indicating a job crash. Here's how you'd troubleshoot:

Scope Your Search: You'd start by filtering for the correct resource, for example, resource.type="cloud_dataproc_batch".

Build a Query: Using the query-builder interface, you'd add filters for your structured payload fields. To find the exact moment of failure for a specific workflow, you can query the correlation ID you logged: jsonPayload.correlation_id="scheduled__2025-08-29T14:00:00+00:00".

Analyze Results: The main results pane will show you all log entries for that specific run. You can then add severity="ERROR" to your query to instantly find the root cause, such as a "permission denied" error when writing to a BigQuery table or a null pointer exception in your transformation logic.

### Estado visible: STEP 3: ANALYSIS WITH SQL

STEP 1: STRUCTURED LOGS
STEP 2: LOG EXPLORER
STEP 3: ANALYSIS WITH SQL

For deeper analysis of your pipeline's operational history, you can upgrade your log bucket to use Log Analytics
(opens in a new tab)
.

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `27c2377b61487aee` | Provenance: `visible_rise_state_not_full_coverage`

This makes your logs available for querying directly through the BigQuery interface using familiar SQL. For example, you could run a query to find the top 10 transaction IDs that have failed validation most often in the past month.

## Bloque `cmf7hf9iy023b07i1djzi8wjq`

The following is an example of Python code used in a DAG for structured logging in for Dataflow or Apache Spark workloads.

## Bloque `cmf7hf9iy023c07i10hzd5a55`

Code for structured logs

### Estado visible: Code for structured logs

Code for structured logs

# This function could be part of a Dataflow DoFn or a Spark map function.

def process_transaction(element):

# In a real application, the client is often initialized once per worker.

from google.cloud import logging as gcp_logging

log_client = gcp_logging.Client()

logger = log_client.logger("financial_pipeline_logs")

# The correlation_id would be passed in as a pipeline argument from

# the Cloud Composer DAG, e.g., using context variables like dag_run.run_id

correlation_id = "scheduled__2025-08-29T14:00:00+00:00"

try:

# Business logic to validate the transaction

amount = element.get("amount")

# CORRECTED: Check for None first to avoid a TypeError

if amount is None or not isinstance(amount, (int, float)) or amount < 0:

raise ValueError("Invalid or missing transaction amount.") # Using ValueError is more specific here

#... more validation...

except Exception as e:

# Log a structured payload for actionable, queryable insights

error_payload = {

"message": f"Transaction validation failed: {str(e)}",

"severity": "ERROR",

"transaction_id": element.get("transaction_id"),

"pipeline_stage": "validation",

"correlation_id": correlation_id

}

logger.log_struct(error_payload)

## [rise_deep_observation] Observación: 592814
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `5fff250e04342a31` | Provenance: `visible_rise_state_not_full_coverage`

# Optionally, you would then yield this element to a Dead Letter Queue.

return  # Stop processing this record

#... continue processing valid record...

## Bloque `cmf7hf9iy023d07i1hbqn2r5i`

Watch the following video which covers structured logging and other Cloud Logging best practices.

## Bloque `cmf7hf9iy023e07i14y0w7fq5`

*(sin texto visible)*

## Bloque `cmf7hf9iy023f07i1bb2aacf4`

Additional resources

## Bloque `cmf7hf99r004t07f845ai1mxj`

Google Cloud's Well-Architected Framework: Operational excellence. Click Observability to learn more.

OBSERVABILITY

Cloud Logging's log buckets are a feature that allows you to store and organize your log entries for analysis and retention. Click Log Buckets to learn more.

LOG BUCKETS

## Bloque `cmf7hey2b004w07a9amfgho88`

*(sin texto visible)*

Imagen visible: `images/6af1f89a95ead811.png`
Descripción:

Imagen visible: `images/72fd53bc1102e6b0.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

