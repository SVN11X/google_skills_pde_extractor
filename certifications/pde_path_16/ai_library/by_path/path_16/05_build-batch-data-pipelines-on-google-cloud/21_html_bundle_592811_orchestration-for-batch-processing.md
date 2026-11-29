# Orchestration for batch processing

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592811` (kind: `html_bundle`, order: 21)
- Chunks: 16 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811

## [page] Orchestrate and monitor batch data pipelines - Orchestration for batch processing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `647a28598f49c543` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Orchestration for batch processing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `d63a5dcea27ae9be` | Provenance: `recovered_local_resource`

## Orchestration for batch processing

Orchestration for batch processing

Orchestrate and monitor batch data pipelines

The well-designed and quality-controlled pipelines for Cymbal Superstore are effective, but they still exist as separate, isolated components.

For the business to rely on them for daily financial operations, they cannot be triggered manually.

The true enterprise challenge lies in weaving these individual jobs into a single, cohesive, and automated workflow that runs reliably on a schedule, handles failures gracefully, and provides clear visibility into its operations.

This module is where you will build that operational framework. You will move far beyond the conceptual mention of DAGs and learn to develop and deploy them in Cloud Composer to automate your complex data processing lifecycle.

By the end of this module, you will have the skills to graduate your pipelines from individual components to a fully orchestrated, observable, and production-ready data system.

Watch the video below for an overview of the topics you'll cover in this lesson.

Click the play button to watch the video.

Transcript

Workflow orchestration

Cymbal Superstore's financial operations, including daily revenue reconciliation and customer invoicing, depend on a complex web of interconnected batch data pipelines.

•

Before sales data can be aggregated for reporting, it must first be ingested from point-of-sale systems, validated, and joined with product catalogs from a separate system.

•

Each of these steps is a distinct batch job, and they must execute in a specific order.

•

Manually triggering each job, waiting for it to complete, and then starting the next is an unreliable approach that is prone to failure.

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `0931df3bb8545ae4` | Provenance: `recovered_local_resource`

This manual approach inevitably leads to delayed data availability, missed reporting deadlines, and significant operational overhead as the data team is forced to constantly address urgent problems reactively instead of building value.

In batch data processing, orchestration ensures that data moves seamlessly through its entire lifecycle with minimal human intervention.

Principles of orchestration

Click each button to expand the 5 items and learn more about key principles.

Dependency Management
Scheduling
Error Handling and Retries
Monitoring and Alerting
Idempotency

As data workloads scale and become more complex, orchestration becomes crucial for managing tasks, dependencies, and handling failures. It's important to understand that orchestration supports and coordinates services that process data, rather than processing the data directly.

Orchestration tools

Google Cloud provides several services for orchestration, each suited for different use cases:

Click each tab to learn more.

CLOUD SCHEDULER
WORKFLOWS
CLOUD COMPOSER 3

Cloud Scheduler is designed for schedule-driven single-service orchestration, allowing you to trigger HTTP-based services at defined intervals using cron scheduling.

It's ideal for simple, recurring tasks.

While both Workflows and Cloud Composer can orchestrate multiple services and handle long-running workflows, they have distinct strengths:

Feature

Workflows

Cloud Composer 3

Primary use case

Ideal for service orchestration (chaining together APIs)

The go-to for complex, batch data pipelines (ETL/ELT).

Programming model

Uses a declarative approach with YAML/JSON, which is simple for straightforward sequences.

Uses Python, a full-fledged programming language, offering immense flexibility for dynamic and complex logic.

Latency

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `d22cead4654c4beb` | Provenance: `recovered_local_resource`

Designed for quick, event-driven execution with low startup overhead.

Its architecture, which relies on a scheduler and workers, introduces a few seconds of latency between tasks, making it appropriate for non-time-sensitive tasks.

Error handling/ retries

Built-in exception handling, automated HTTP call retries. Retry from a step is not possible.

Sophisticated task management, built-in scheduling, and features for unexpected behavior (e.g., sending email on failure). Allows retry from a step.

Logs and UI

Provides execution visualizations in the Google Cloud Console and integrates with Cloud Logging.

The Airflow UI provided by Composer is a purpose-built, rich interface designed specifically for debugging and managing data workflows, offering superior visibility with its graph views, task-specific logs, and operational tools.

The choice between the two services comes down to the specific use case:

•

Cloud Workflows: for lightweight, event-driven service orchestration with low latency requirements.

•

Cloud Composer: for robust, complex, and high-volume batch data processing pipelines where operational control and maintainability are critical.

Orchestration versus data processing engines

It's crucial to understand that orchestration tools and data processing engines are very different.

•

Orchestration tools are used for scheduling, managing, and monitoring complex data workflows, such as triggering a batch data pipeline at a specific time or in response to events. They do not directly process or transform big data itself, nor are they designed to pass large amounts of data between tasks. Instead, they make calls to other services like BigQuery or Dataflow to perform these operations.

•

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `ae489f0142baff62` | Provenance: `recovered_local_resource`

Data processing engines (Dataflow or Serverless for Apache Spark) handle ETL, data integration, and analytics with automatic provisioning and scaling of resources. The engines are where you build your actual data pipelines for ingesting, processing, and transforming data, especially big data that requires performant aggregation and scaling.

Review

A data team runs a daily batch pipeline with several dependent steps (e.g., ingest, validate, transform).

What is the primary role of an orchestration tool like Cloud Composer in this process?

Click the button that has the correct response to the question above.

To process and transform the data itself.
To manage the workflow, dependencies, and schedule.
To handle lightweight, event-driven tasks.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Orchestration for batch processing

Orchestrate and monitor batch data pipelines

The well-designed and quality-controlled pipelines for Cymbal Superstore are effective, but they still exist as separate, isolated components.

For the business to rely on them for daily financial operations, they cannot be triggered manually.

The true enterprise challenge lies in weaving these individual jobs into a single, cohesive, and automated workflow that runs reliably on a schedule, handles failures gracefully, and provides clear visibility into its operations.

This module is where you will build that operational framework. You will move far beyond the conceptual mention of DAGs and learn to develop and deploy them in Cloud Composer to automate your complex data processing lifecycle.

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `05ee2499cae47bb7` | Provenance: `recovered_local_resource`

By the end of this module, you will have the skills to graduate your pipelines from individual components to a fully orchestrated, observable, and production-ready data system.

Watch the video below for an overview of the topics you'll cover in this lesson.

Click the play button to watch the video.

Transcript

Workflow orchestration

Cymbal Superstore's financial operations, including daily revenue reconciliation and customer invoicing, depend on a complex web of interconnected batch data pipelines.

•

Before sales data can be aggregated for reporting, it must first be ingested from point-of-sale systems, validated, and joined with product catalogs from a separate system.

•

Each of these steps is a distinct batch job, and they must execute in a specific order.

•

Manually triggering each job, waiting for it to complete, and then starting the next is an unreliable approach that is prone to failure.

This manual approach inevitably leads to delayed data availability, missed reporting deadlines, and significant operational overhead as the data team is forced to constantly address urgent problems reactively instead of building value.

In batch data processing, orchestration ensures that data moves seamlessly through its entire lifecycle with minimal human intervention.

Principles of orchestration

Click each button to expand the 5 items and learn more about key principles.

Dependency Management
Scheduling
Error Handling and Retries
Monitoring and Alerting
Idempotency

As data workloads scale and become more complex, orchestration becomes crucial for managing tasks, dependencies, and handling failures. It's important to understand that orchestration supports and coordinates services that process data, rather than processing the data directly.

Orchestration tools

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `5b8d9f1458d74dd6` | Provenance: `recovered_local_resource`

Google Cloud provides several services for orchestration, each suited for different use cases:

Click each tab to learn more.

CLOUD SCHEDULER
WORKFLOWS
CLOUD COMPOSER 3

Cloud Scheduler is designed for schedule-driven single-service orchestration, allowing you to trigger HTTP-based services at defined intervals using cron scheduling.

It's ideal for simple, recurring tasks.

While both Workflows and Cloud Composer can orchestrate multiple services and handle long-running workflows, they have distinct strengths:

Feature

Workflows

Cloud Composer 3

Primary use case

Ideal for service orchestration (chaining together APIs)

The go-to for complex, batch data pipelines (ETL/ELT).

Programming model

Uses a declarative approach with YAML/JSON, which is simple for straightforward sequences.

Uses Python, a full-fledged programming language, offering immense flexibility for dynamic and complex logic.

Latency

Designed for quick, event-driven execution with low startup overhead.

Its architecture, which relies on a scheduler and workers, introduces a few seconds of latency between tasks, making it appropriate for non-time-sensitive tasks.

Error handling/ retries

Built-in exception handling, automated HTTP call retries. Retry from a step is not possible.

Sophisticated task management, built-in scheduling, and features for unexpected behavior (e.g., sending email on failure). Allows retry from a step.

Logs and UI

Provides execution visualizations in the Google Cloud Console and integrates with Cloud Logging.

The Airflow UI provided by Composer is a purpose-built, rich interface designed specifically for debugging and managing data workflows, offering superior visibility with its graph views, task-specific logs, and operational tools.

## [recovered_html_bundle] html_bundle: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `9fa52e10381a6eec` | Provenance: `recovered_local_resource`

The choice between the two services comes down to the specific use case:

•

Cloud Workflows: for lightweight, event-driven service orchestration with low latency requirements.

•

Cloud Composer: for robust, complex, and high-volume batch data processing pipelines where operational control and maintainability are critical.

Orchestration versus data processing engines

It's crucial to understand that orchestration tools and data processing engines are very different.

•

Orchestration tools are used for scheduling, managing, and monitoring complex data workflows, such as triggering a batch data pipeline at a specific time or in response to events. They do not directly process or transform big data itself, nor are they designed to pass large amounts of data between tasks. Instead, they make calls to other services like BigQuery or Dataflow to perform these operations.

•

Data processing engines (Dataflow or Serverless for Apache Spark) handle ETL, data integration, and analytics with automatic provisioning and scaling of resources. The engines are where you build your actual data pipelines for ingesting, processing, and transforming data, especially big data that requires performant aggregation and scaling.

Review

A data team runs a daily batch pipeline with several dependent steps (e.g., ingest, validate, transform).

What is the primary role of an orchestration tool like Cloud Composer in this process?

Click the button that has the correct response to the question above.

To process and transform the data itself.
To manage the workflow, dependencies, and schedule.
To handle lightweight, event-driven tasks.

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `6bcec9a067180caa` | Provenance: `visible_rise_state_not_full_coverage`

# Orchestration for batch processing

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
Identificador Rise: `Lfsy-Y9fOhZXjIGP_-YHRVOj8ACHMhYm`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7h0pnv02a307jg9w37ea4r`

Orchestrate and monitor batch data pipelines

## Bloque `cmf7h0pnv02a407jg4529856y`

The well-designed and quality-controlled pipelines for Cymbal Superstore are effective, but they still exist as separate, isolated components.

## Bloque `cmf7h0pnv02a507jgft1oav2o`

For the business to rely on them for daily financial operations, they cannot be triggered manually.

The true enterprise challenge lies in weaving these individual jobs into a single, cohesive, and automated workflow that runs reliably on a schedule, handles failures gracefully, and provides clear visibility into its operations.

## Bloque `cmf7h0pnv02a607jgdxqda5xp`

This module is where you will build that operational framework. You will move far beyond the conceptual mention of DAGs and learn to develop and deploy them in Cloud Composer to automate your complex data processing lifecycle.

By the end of this module, you will have the skills to graduate your pipelines from individual components to a fully orchestrated, observable, and production-ready data system.

## Bloque `cmf7h0pnv02a707jgcrywgzx4`

Watch the video below for an overview of the topics you'll cover in this lesson.

Click the play button to watch the video.

## Bloque `cmhp5tb0r075n07i49fitf47b`

*(sin texto visible)*

## Bloque `cmf7h0pb4004e07d95a9ob5cb`

Transcript

### Estado visible: Transcript

Transcript

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `8e9cda0150dfa822` | Provenance: `visible_rise_state_not_full_coverage`

Welcome to module 4, where you'll move from building individual pipelines to managing, automating, and ensuring the reliability of an entire ecosystem of interconnected batch jobs.

In lesson 1, automate batch workflows with orchestration, you'll focus on workflow orchestration, including managing dependencies, scheduling, and retries. And you'll build a production-grade DAG in Cloud Composer using best practices.

In lesson 2, visual data integration and pipeline management, you'll use Cloud Data Fusion, a rapid, low-code pipeline development and you'll track the complete data lifecycle with automated data lineage, a critical capability for auditing, governance, and troubleshooting.

Finally, in lesson 3, monitoring and troubleshooting orchestrated pipelines, you'll learn how to implement observability for your entire pipeline using Cloud Monitoring and Cloud Logging.

By the end of this module, you'll be able to orchestrate complex batch data pipeline workflows for efficient scheduling and lineage tracking, and implement robust error handling, monitoring, and observability for batch data pipelines.

## Bloque `cmf7h1638004p07d8bys638tj`

Workflow orchestration

## Bloque `cmej7i5ng002q07d10x4ibcdt`

Cymbal Superstore's financial operations, including daily revenue reconciliation and customer invoicing, depend on a complex web of interconnected batch data pipelines.

## Bloque `cmej7o8lg00ot07jyhdoh84x9`

•

Before sales data can be aggregated for reporting, it must first be ingested from point-of-sale systems, validated, and joined with product catalogs from a separate system.

•

Each of these steps is a distinct batch job, and they must execute in a specific order.

•

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `a7abde249b964f93` | Provenance: `visible_rise_state_not_full_coverage`

Manually triggering each job, waiting for it to complete, and then starting the next is an unreliable approach that is prone to failure.

## Bloque `cmej7n7tg01fg347ghu5l2hfk`

This manual approach inevitably leads to delayed data availability, missed reporting deadlines, and significant operational overhead as the data team is forced to constantly address urgent problems reactively instead of building value.

## Bloque `cmej7rv2x002b07f9b615a2w6`

In batch data processing, orchestration ensures that data moves seamlessly through its entire lifecycle with minimal human intervention.

## Bloque `cmejec61o001207gx9lso5jfx`

Principles of orchestration

## Bloque `cmej7rdc800tn07j151qtgyrs`

Click each button to expand the 5 items and learn more about key principles.

## Bloque `cmej7rdc800to07j1dfvt2b2d`

Dependency Management
Scheduling
Error Handling and Retries
Monitoring and Alerting
Idempotency

### Estado visible: Dependency Management

Dependency Management

This is the most crucial principle. It means defining the exact order of operations and enforcing the execution order.

For example, a task to transform data should only start after the task to ingest that data has completed successfully.

Scheduling
Error Handling and Retries
Monitoring and Alerting
Idempotency

### Estado visible: Scheduling

Dependency Management
Scheduling

Automatically starting the entire workflow at a specific time (e.g., every day at 2:00 AM) or in response to an event (like a new file landing in a Cloud Storage bucket).

Error Handling and Retries
Monitoring and Alerting
Idempotency

### Estado visible: Error Handling and Retries

Dependency Management
Scheduling
Error Handling and Retries

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `c8f35d1b919a4c06` | Provenance: `visible_rise_state_not_full_coverage`

If a task fails due to a temporary glitch (like a brief network issue), the system should automatically try running it again a few times before giving up and alerting an operator.

Monitoring and Alerting
Idempotency

### Estado visible: Monitoring and Alerting

Dependency Management
Scheduling
Error Handling and Retries
Monitoring and Alerting

A centralized dashboard where you can see the status of all your workflows at a glance. If something fails permanently, the system should automatically send an alert (like an email or Slack message).

Idempotency

### Estado visible: Idempotency

Dependency Management
Scheduling
Error Handling and Retries
Monitoring and Alerting
Idempotency

This is a vital design principle for your actual data jobs. An idempotent task is one that you can run multiple times with the same input, and it will always produce the same final result.

## Bloque `cmf7h7oh3022i07i173ve7v1s`

As data workloads scale and become more complex, orchestration becomes crucial for managing tasks, dependencies, and handling failures. It's important to understand that orchestration supports and coordinates services that process data, rather than processing the data directly.

## Bloque `cmf7h7oh3022j07i1aeqihsxa`

Orchestration tools

Google Cloud provides several services for orchestration, each suited for different use cases:

## Bloque `cmf7h7oh3022k07i1ftdy6iiw`

Click each tab to learn more.

## Bloque `cmf7h7oh3022l07i14bd69bg7`

CLOUD SCHEDULER
WORKFLOWS
CLOUD COMPOSER 3

Cloud Scheduler is designed for schedule-driven single-service orchestration, allowing you to trigger HTTP-based services at defined intervals using cron scheduling.

It's ideal for simple, recurring tasks.

### Estado visible: WORKFLOWS

CLOUD SCHEDULER
WORKFLOWS
CLOUD COMPOSER 3

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `fe015156718e1067` | Provenance: `visible_rise_state_not_full_coverage`

Workflows is a service for orchestrating multiple HTTP-based services into a durable and stateful workflow. Workflows allow sophisticated logic to manage the execution order and handle step failures.

They are serverless, cost-effective (pay-per-use), well-integrated with Google Cloud products and external APIs, support longer-running operations (up to a year), and have built-in error handling.

Workflows are suitable for chaining microservices and automating infrastructure tasks.

### Estado visible: CLOUD COMPOSER 3

CLOUD SCHEDULER
WORKFLOWS
CLOUD COMPOSER 3

Cloud Composer 3 is a fully managed workflow orchestration service built on Apache Airflow, designed specifically for orchestrating data-driven workloads, particularly ETL or ELT pipelines.

It enables you to create, schedule, monitor, and manage workflows that span across clouds and on-premises data centers.

## Bloque `cmf7h7oh3022m07i19ropccjw`

While both Workflows and Cloud Composer can orchestrate multiple services and handle long-running workflows, they have distinct strengths:

## Bloque `cmf7h7oh3022n07i1ac950pek`

Feature

Workflows

Cloud Composer 3

Primary use case

Ideal for service orchestration (chaining together APIs)

The go-to for complex, batch data pipelines (ETL/ELT).

Programming model

Uses a declarative approach with YAML/JSON, which is simple for straightforward sequences.

Uses Python, a full-fledged programming language, offering immense flexibility for dynamic and complex logic.

Latency

Designed for quick, event-driven execution with low startup overhead.

Its architecture, which relies on a scheduler and workers, introduces a few seconds of latency between tasks, making it appropriate for non-time-sensitive tasks.

Error handling/ retries

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `29f11ad112524647` | Provenance: `visible_rise_state_not_full_coverage`

Built-in exception handling, automated HTTP call retries. Retry from a step is not possible.

Sophisticated task management, built-in scheduling, and features for unexpected behavior (e.g., sending email on failure). Allows retry from a step.

Logs and UI

Provides execution visualizations in the Google Cloud Console and integrates with Cloud Logging.

The Airflow UI provided by Composer is a purpose-built, rich interface designed specifically for debugging and managing data workflows, offering superior visibility with its graph views, task-specific logs, and operational tools.

## Bloque `cmf7h7oh3022o07i1crzw5ds3`

The choice between the two services comes down to the specific use case:

## Bloque `cmf7h7oh3022p07i13n0j0xeh`

•

Cloud Workflows: for lightweight, event-driven service orchestration with low latency requirements.

•

Cloud Composer: for robust, complex, and high-volume batch data processing pipelines where operational control and maintainability are critical.

## Bloque `cmf7h7oh3022q07i1dx1x7uhf`

Orchestration versus data processing engines

It's crucial to understand that orchestration tools and data processing engines are very different.

## Bloque `cmf7h7odv004y07bwd2rs575r`

•

Orchestration tools are used for scheduling, managing, and monitoring complex data workflows, such as triggering a batch data pipeline at a specific time or in response to events. They do not directly process or transform big data itself, nor are they designed to pass large amounts of data between tasks. Instead, they make calls to other services like BigQuery or Dataflow to perform these operations.

•

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `ff149a1d2d5eddf1` | Provenance: `visible_rise_state_not_full_coverage`

Data processing engines (Dataflow or Serverless for Apache Spark) handle ETL, data integration, and analytics with automatic provisioning and scaling of resources. The engines are where you build your actual data pipelines for ingesting, processing, and transforming data, especially big data that requires performant aggregation and scaling.

## Bloque `cmej7i3o8002608f13r0t53iw`

*(sin texto visible)*

## Bloque `cmfx2132l008v07mdb68k0d5p`

Review

A data team runs a daily batch pipeline with several dependent steps (e.g., ingest, validate, transform).

What is the primary role of an orchestration tool like Cloud Composer in this process?

Click the button that has the correct response to the question above.

## Bloque `cmfx212yn000d07bm23bchsne`

To process and transform the data itself.
To manage the workflow, dependencies, and schedule.
To handle lightweight, event-driven tasks.

### Estado visible: To process and transform the data itself.

To process and transform the data itself.

This is incorrect because orchestration tools are not designed to perform large-scale data transformations. That is the job of a data processing engine like Dataflow or Spark, which the orchestration tool calls upon to execute the work. Think of the orchestrator as the project manager, not the worker doing the heavy lifting.

To manage the workflow, dependencies, and schedule.
To handle lightweight, event-driven tasks.

### Estado visible: To manage the workflow, dependencies, and schedule.

To process and transform the data itself.
To manage the workflow, dependencies, and schedule.

## [rise_deep_observation] Observación: 592811
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `d658c376bacb8e24` | Provenance: `visible_rise_state_not_full_coverage`

Correct.  The primary function of an orchestration tool is to act as the "manager" of the entire data pipeline. In this scenario, it would be responsible for triggering the pipeline at its scheduled time, ensuring that the "validate" step only begins after the "ingest" step has successfully completed, and alerting the team if any part of the workflow fails. It coordinates the work but does not perform the heavy data processing itself.

To handle lightweight, event-driven tasks.

### Estado visible: To handle lightweight, event-driven tasks.

To process and transform the data itself.
To manage the workflow, dependencies, and schedule.
To handle lightweight, event-driven tasks.

This is incorrect because this describes the ideal use case for a different type of service, like Cloud Workflows
(opens in a new tab)
. While both are orchestrators, Cloud Composer is specifically built for complex, high-volume batch data pipelines that are not sensitive to a few seconds of latency between tasks. Lightweight, event-driven orchestration is better suited for services that require low latency and quick, event-based execution.

Imagen visible: `images/c5b70842b1899003.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

