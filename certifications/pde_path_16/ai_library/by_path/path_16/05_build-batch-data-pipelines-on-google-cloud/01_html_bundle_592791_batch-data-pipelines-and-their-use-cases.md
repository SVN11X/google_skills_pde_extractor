# Batch data pipelines and their use cases

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592791` (kind: `html_bundle`, order: 1)
- Chunks: 26 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791

## [page] When to choose batch data pipelines - Batch data pipelines and their use cases | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `5bbb87f671c0d6fa` | Provenance: `extracted_page`

# When to choose batch data pipelines - Batch data pipelines and their use cases | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `d3c98eaf18abac23` | Provenance: `recovered_local_resource`

## Batch data pipelines and their use cases

Batch data pipelines and their use cases

Welcome to batch data pipelines

As a data engineer, the core of your role is to build reliable pathways for data to move from raw sources to valuable insights. This course is laser-focused on one of the most fundamental of these pathways: the batch data pipeline. These pipelines are the backbone of enterprise data strategy, responsible for processing large, finite datasets that are critical for everything from daily financial reconciliation to strategic business analytics.

Throughout this course, you'll follow a fictional retail company whose existing processes for handling daily transaction data are failing. Their problem isn't just about moving data; it's about processing it at massive scale, reliably, and cost-effectively.

For a course overview, click the play button to watch the video.

Transcript

In this course, you’ll explore

Determine whether batch data pipelines are the correct choice for your business use case.

Design and build scalable batch data pipelines for high-volume ingestion and transformation.

Implement data quality controls within batch pipelines to ensure data integrity.

Orchestrate, manage, and monitor batch data pipeline workflows, implementing error handling and observability using logging and monitoring tools.

When to choose a batch data pipeline

As a data engineer, your first task is to correctly diagnose a business problem and select the right architectural pattern to solve it. This module focuses on that critical initial decision, exploring the fundamental question of when a batch data pipeline is the correct choice.

Before any solution can be built, you must first analyze the problem's characteristics to justify an architectural approach.

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `7232d95d30ca7994` | Provenance: `recovered_local_resource`

Let's break down the common challenges you'll face with batch processing, such as data volume, quality, and reliability.  This will empower you to be able to analyze business use cases and confidently determine why a batch data pipeline is the most effective solution, or not.

Click the play button to watch an overview of this section.

Transcript

What are batch data pipelines

A batch data pipeline is a sequence of processes on one or more sets of data, designed to ingest, transform, and sink that data, in large, discrete chunks, or "batches," at scheduled intervals.

A person standing next to a a picture of jackets on hangers at a retail store
The data engineer's challenge

Imagine you are a data engineer at Cymbal Superstore, a rapidly expanding retail giant.

CONTINUE

Unlike real-time streaming systems, which process data as it arrives (often used for immediate alerts or live dashboards), batch pipelines are optimized for throughput and efficiency over large volumes of historical or accumulated data.

This makes batch data pipelines ideal for the use cases shown below.

Click each flashcard to learn more.

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

Batch pipeline components and stages

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `78a55dd5309e6ef9` | Provenance: `recovered_local_resource`

To truly unlock the value of data, organizations like Cymbal Superstore rely on batch data pipelines. These pipelines systematically ingest, process, and deliver data for various uses. Understanding their essential components and the lifecycle stages is crucial for anyone learning to build them.

A batch data pipeline typically involves the following key components and progresses through distinct stages:

Click each button to expand the six items and learn more.

Data sources
Data Ingestion
Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

In this video, we take what we've learned about the batch data pipeline components, and apply that to Cymbal Superstore.

Click the play button to watch the video below.

Transcript

Initial data ingestion

For batch data pipelines, the first step is collecting large volumes of raw data, like Cymbal Superstore's daily sales transactions. You can automate this process to land all those CSVs and JSONs directly into Google Cloud Storage, which acts as a central staging area for batch processing.

Importantly, Google Cloud also supports multi-cloud environments, allowing you to directly ingest and process data residing on other cloud platforms without needing to make costly copies or store duplicate data.

Ingesting data programmatically

While large companies automate this data transfer from their systems, the following Python code snippet shows a basic way to programmatically upload a file to Google Cloud Storage. This means this action can be done using code, rather than manually or through a user interface.

Understanding this basic upload process is fundamental, as Cloud Storage acts as a central ingestion point for raw data in real-world batch pipelines, regardless of the data's original source.

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `2f6db6c68d9ddce2` | Provenance: `recovered_local_resource`

# Import the Cloud Storage library
from google.cloud import storage

# Function to upload a file to a bucket
def upload_blob(bucket_name, source_file_name, destination_blob_name):

# Create a client to interact with Storage
    storage_client = storage.Client()

# Get the specific bucket
    bucket = storage_client.bucket(bucket_name)

# Define the file's path and name in the bucket
    blob = bucket.blob(destination_blob_name)

# Upload the file from your computer
    blob.upload_from_filename(source_file_name)

# Confirm the upload
    print(f"File {source_file_name} uploaded to {destination_blob_name} in bucket {bucket_name}.")

How this links to batch pipelines

Once a batch is loaded to a Cloud Storage bucket, other Google Cloud services, like Serverless for Apache Spark or Dataflow, can then pick up this collected data for the next stage of batch processing, such as cleaning, transforming, and preparing the data for analysis.

Click each button to expand each item and learn more.

Initial Ingestion is Key
Use Cloud Storage as a Central Hub
Automation of Tasks is Essential
Database Ingestion can be Direct

Review

A company needs to generate complex financial reports and update its data warehouse. The process must run daily after business hours, processing all of the day's transactions at once. This job is optimized for throughput, and immediate, real-time results are not required.

Which architectural pattern is the best fit?

Click the button that has the correct response to the question above.

Real-time streaming
Batch processing
A transactional database (OLTP)

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Batch data pipelines and their use cases

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `dd148db9782a7060` | Provenance: `recovered_local_resource`

Welcome to batch data pipelines

As a data engineer, the core of your role is to build reliable pathways for data to move from raw sources to valuable insights. This course is laser-focused on one of the most fundamental of these pathways: the batch data pipeline. These pipelines are the backbone of enterprise data strategy, responsible for processing large, finite datasets that are critical for everything from daily financial reconciliation to strategic business analytics.

Throughout this course, you'll follow a fictional retail company whose existing processes for handling daily transaction data are failing. Their problem isn't just about moving data; it's about processing it at massive scale, reliably, and cost-effectively.

For a course overview, click the play button to watch the video.

Transcript

In this course, you’ll explore

Determine whether batch data pipelines are the correct choice for your business use case.

Design and build scalable batch data pipelines for high-volume ingestion and transformation.

Implement data quality controls within batch pipelines to ensure data integrity.

Orchestrate, manage, and monitor batch data pipeline workflows, implementing error handling and observability using logging and monitoring tools.

When to choose a batch data pipeline

As a data engineer, your first task is to correctly diagnose a business problem and select the right architectural pattern to solve it. This module focuses on that critical initial decision, exploring the fundamental question of when a batch data pipeline is the correct choice.

Before any solution can be built, you must first analyze the problem's characteristics to justify an architectural approach.

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `45c5fcf640c1d282` | Provenance: `recovered_local_resource`

Let's break down the common challenges you'll face with batch processing, such as data volume, quality, and reliability.  This will empower you to be able to analyze business use cases and confidently determine why a batch data pipeline is the most effective solution, or not.

Click the play button to watch an overview of this section.

Transcript

What are batch data pipelines

A batch data pipeline is a sequence of processes on one or more sets of data, designed to ingest, transform, and sink that data, in large, discrete chunks, or "batches," at scheduled intervals.

A person standing next to a a picture of jackets on hangers at a retail store
The data engineer's challenge

Imagine you are a data engineer at Cymbal Superstore, a rapidly expanding retail giant.

CONTINUE

Unlike real-time streaming systems, which process data as it arrives (often used for immediate alerts or live dashboards), batch pipelines are optimized for throughput and efficiency over large volumes of historical or accumulated data.

This makes batch data pipelines ideal for the use cases shown below.

Click each flashcard to learn more.

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

Batch pipeline components and stages

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `5b0cd905304d669f` | Provenance: `recovered_local_resource`

To truly unlock the value of data, organizations like Cymbal Superstore rely on batch data pipelines. These pipelines systematically ingest, process, and deliver data for various uses. Understanding their essential components and the lifecycle stages is crucial for anyone learning to build them.

A batch data pipeline typically involves the following key components and progresses through distinct stages:

Click each button to expand the six items and learn more.

Data sources
Data Ingestion
Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

In this video, we take what we've learned about the batch data pipeline components, and apply that to Cymbal Superstore.

Click the play button to watch the video below.

Transcript

Initial data ingestion

For batch data pipelines, the first step is collecting large volumes of raw data, like Cymbal Superstore's daily sales transactions. You can automate this process to land all those CSVs and JSONs directly into Google Cloud Storage, which acts as a central staging area for batch processing.

Importantly, Google Cloud also supports multi-cloud environments, allowing you to directly ingest and process data residing on other cloud platforms without needing to make costly copies or store duplicate data.

Ingesting data programmatically

While large companies automate this data transfer from their systems, the following Python code snippet shows a basic way to programmatically upload a file to Google Cloud Storage. This means this action can be done using code, rather than manually or through a user interface.

Understanding this basic upload process is fundamental, as Cloud Storage acts as a central ingestion point for raw data in real-world batch pipelines, regardless of the data's original source.

## [recovered_html_bundle] html_bundle: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `695878f8ae5c6ffa` | Provenance: `recovered_local_resource`

# Import the Cloud Storage library
from google.cloud import storage

# Function to upload a file to a bucket
def upload_blob(bucket_name, source_file_name, destination_blob_name):

# Create a client to interact with Storage
    storage_client = storage.Client()

# Get the specific bucket
    bucket = storage_client.bucket(bucket_name)

# Define the file's path and name in the bucket
    blob = bucket.blob(destination_blob_name)

# Upload the file from your computer
    blob.upload_from_filename(source_file_name)

# Confirm the upload
    print(f"File {source_file_name} uploaded to {destination_blob_name} in bucket {bucket_name}.")

How this links to batch pipelines

Once a batch is loaded to a Cloud Storage bucket, other Google Cloud services, like Serverless for Apache Spark or Dataflow, can then pick up this collected data for the next stage of batch processing, such as cleaning, transforming, and preparing the data for analysis.

Click each button to expand each item and learn more.

Initial Ingestion is Key
Use Cloud Storage as a Central Hub
Automation of Tasks is Essential
Database Ingestion can be Direct

Review

A company needs to generate complex financial reports and update its data warehouse. The process must run daily after business hours, processing all of the day's transactions at once. This job is optimized for throughput, and immediate, real-time results are not required.

Which architectural pattern is the best fit?

Click the button that has the correct response to the question above.

Real-time streaming
Batch processing
A transactional database (OLTP)

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `c060393f1ed8e3db` | Provenance: `visible_rise_state_not_full_coverage`

# Batch data pipelines and their use cases

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
Identificador Rise: `n7CQUScvzDGB-sR_PU28GHLCWSReKaSc`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7dvktv01m007hnh71ggovg`

Welcome to batch data pipelines

## Bloque `cmf7dvktv01m107hn9g652b20`

As a data engineer, the core of your role is to build reliable pathways for data to move from raw sources to valuable insights. This course is laser-focused on one of the most fundamental of these pathways: the batch data pipeline. These pipelines are the backbone of enterprise data strategy, responsible for processing large, finite datasets that are critical for everything from daily financial reconciliation to strategic business analytics.

Throughout this course, you'll follow a fictional retail company whose existing processes for handling daily transaction data are failing. Their problem isn't just about moving data; it's about processing it at massive scale, reliably, and cost-effectively.

For a course overview, click the play button to watch the video.

## Bloque `cmhozvfg7036w08er158u96y8`

*(sin texto visible)*

## Bloque `cmf7dvkfl002t069xccm9cfu9`

Transcript

### Estado visible: Transcript

Transcript

Hello, and welcome to Build Batch Data Pipelines on Google Cloud. In this course, you'll learn the key concepts and skills needed to design, build, and manage batch data pipelines on Google Cloud.

In module 1, When to Choose Batch Data Pipelines, you'll be introduced to batch data pipelines, their core components, and common challenges with batch processing.

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `69a68bb0a000d71c` | Provenance: `visible_rise_state_not_full_coverage`

In module 2, Design and Build Scalable Batch Data Pipelines, you'll focus on designing and building batch pipelines for high-volume data ingestion and transformation using Dataflow for Apache Beam or Serverless for Apache Spark.

In module 3, Control Data Quality in Batch Data Pipelines, you'll develop data validation rules and cleansing logic, and manage schema evolution and data deduplication to ensure data quality within batch pipelines.

Finally, in module 4, Orchestrate and Monitor Batch Data Pipelines, you'll orchestrate a batch pipeline workflow for efficient scheduling and lineage tracking and implement error handling, monitoring, and observability using logging and monitoring tools.

By the end of this course, you will be able to determine whether batch data pipelines are the correct choice for your business use case, design and build scalable batch data pipelines for high-volume ingestion and transformation, implement data quality controls within batch pipelines to ensure data integrity, and orchestrate, monitor, and troubleshoot complex batch data pipeline workflows for efficient pipeline management.

You'll build on your existing knowledge, so for this course, you should have a solid understanding of:

Google Cloud and data engineering fundamentals, such as data warehousing and ETL.

In some instances, you'll be building programmatically, so familiarity with languages like SQL and Python is recommended, and

Knowing how to use command-line interfaces would be helpful.

In addition to course readings, you'll interact with videos, quizzes, and hands-on labs to move beyond fundamental data handling to explore large-scale data transformations and efficient workflow orchestration.

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `0f13f35fa0ca3752` | Provenance: `visible_rise_state_not_full_coverage`

For a real-world use case, you'll follow Cymbal Superstore, a fictional retail store, as they build and mature their data processing capabilities, progressively tackling challenges like scaling, data quality, orchestration, and resilience.

Get started and build batch data pipelines on Google Cloud.

## Bloque `cmhp000j500aj07avdf5k6yxs`

In this course, you’ll explore

## Bloque `cmg731y1f00i307fr46vaek8l`

Determine whether batch data pipelines are the correct choice for your business use case.

Design and build scalable batch data pipelines for high-volume ingestion and transformation.

Implement data quality controls within batch pipelines to ensure data integrity.

Orchestrate, manage, and monitor batch data pipeline workflows, implementing error handling and observability using logging and monitoring tools.

## Bloque `cmhp00ek800h23b7gaw9kgmen`

When to choose a batch data pipeline

## Bloque `cmfplp7d5002o07fh5inm89pi`

As a data engineer, your first task is to correctly diagnose a business problem and select the right architectural pattern to solve it. This module focuses on that critical initial decision, exploring the fundamental question of when a batch data pipeline is the correct choice.

## Bloque `cmf7dc02b01k607hngm140l63`

Before any solution can be built, you must first analyze the problem's characteristics to justify an architectural approach.

## Bloque `cmf7dc02b01k707hnbidv19vw`

Let's break down the common challenges you'll face with batch processing, such as data volume, quality, and reliability.  This will empower you to be able to analyze business use cases and confidently determine why a batch data pipeline is the most effective solution, or not.

## Bloque `cmf7dc02b01k807hn7mqf7bbh`

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `bdc8e4ff5f9817df` | Provenance: `visible_rise_state_not_full_coverage`

Click the play button to watch an overview of this section.

## Bloque `cmhp02vbn00ii3b7gog4qr6cc`

*(sin texto visible)*

## Bloque `cmf7dbzrh002i07bc9g6tdczm`

Transcript

### Estado visible: Transcript

Transcript

Welcome to this module where you'll explore when to choose batch data pipelines for your business use case. For this module, you'll learn to identify batch data pipelines and their use cases. You'll explore the key components of a batch pipeline through the lens of our fictional retailer, Cymbal Superstore, and you'll learn about data processing from a pipeline perspective. You'll then consider common batch pipeline challenges data engineers face.

By the end of this module, you will be able to:

Explain the critical role of a data engineer in developing and maintaining batch data pipelines;

Describe the core components of batch data pipelines from ingestion to downstream uses; and,

Analyze common challenges in batch data processing, such as data volume, quality, complexity, and reliability, and identify key Google Cloud services that can address them.

## Bloque `cmf7djc2t003807dn08332pss`

What are batch data pipelines

## Bloque `cmdvyqjjh006y07ch7y5rbmeb`

A batch data pipeline is a sequence of processes on one or more sets of data, designed to ingest, transform, and sink that data, in large, discrete chunks, or "batches," at scheduled intervals.

## Bloque `KjTS3X6SdI-Jdui8gauM7jFmek20UxlK`

A person standing next to a a picture of jackets on hangers at a retail store
The data engineer's challenge

Imagine you are a data engineer at Cymbal Superstore, a rapidly expanding retail giant.

CONTINUE

## Bloque `cmc9s5xk9008607asfswy8viz`

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `5337e2af9c96304a` | Provenance: `visible_rise_state_not_full_coverage`

Unlike real-time streaming systems, which process data as it arrives (often used for immediate alerts or live dashboards), batch pipelines are optimized for throughput and efficiency over large volumes of historical or accumulated data.

This makes batch data pipelines ideal for the use cases shown below.

Click each flashcard to learn more.

## Bloque `i7HTvHj1W0ueh70NAP0gYbz6I87Z8ndk`

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 0

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 1

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `392525ef93e3320c` | Provenance: `visible_rise_state_not_full_coverage`

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 2

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 3

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 4

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `cdd5e68738ea7f79` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 5

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 6

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `91ec7c8179421a15` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 7

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 8

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

### Estado visible: control 9

Click to flip

Periodic reporting

Click to flip

For scheduled reports and analytics on historical data.

Click to flip

Large scale transformations

Click to flip

For massive datasets that require cleaning, aggregation, and transformation.

Click to flip

Data warehousing

Click to flip

For loading and updating data warehouses from various sources.

Click to flip

Data migration

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `1b582a67c9916468` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

For moving large volumes of data between systems or from on-prem to cloud.

Click to flip

Scheduled backups

Click to flip

For creating regular, large-scale data backups for disaster recovery or archival.

## Bloque `cmf7diphf002k07ek3qkt3meo`

Batch pipeline components and stages

## Bloque `cmf7dh6d401kt07hn4m99c7gr`

To truly unlock the value of data, organizations like Cymbal Superstore rely on batch data pipelines. These pipelines systematically ingest, process, and deliver data for various uses. Understanding their essential components and the lifecycle stages is crucial for anyone learning to build them.

A batch data pipeline typically involves the following key components and progresses through distinct stages:

Click each button to expand the six items and learn more.

## Bloque `cmf7dh6d401ku07hn0f6o1igc`

Data sources
Data Ingestion
Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

### Estado visible: Data sources

Data sources

Every pipeline begins with data sources. These are the origins of your raw data, which can come in various formats (e.g., CSV, JSON, database tables, log files).

Data Ingestion
Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

### Estado visible: Data Ingestion

Data sources
Data Ingestion

The first stage of the pipeline is data ingestion. This is the process of acquiring raw data from its sources and transferring it into a central, temporary storage area, often called a 'landing zone' or 'staging area.'  This process is frequently automated and the data is often directly transformed and landed in the final sink.

Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

### Estado visible: Data Transformation

Data sources
Data Ingestion
Data Transformation

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `21a1788552c0117f` | Provenance: `visible_rise_state_not_full_coverage`

Ingested data may be cleaned, validated, enriched, mapped, and/or restructured into a consistent and standardized format, before landing in the destination sink.

This stage can involve various processing steps, such as filtering out irrelevant data, aggregating information, joining data from different sources, mapping, or applying business logic.

Data Sink
Downstream Uses
Orchestrate and Monitor

### Estado visible: Data Sink

Data sources
Data Ingestion
Data Transformation
Data Sink

Throughout the pipeline, data needs to be stored. This includes:

Intermediate storage: Often part of the ingestion or transformation stages, this holds data temporarily as it moves through the pipeline (e.g., the landing zone in Cloud Storage).

Final storage: After transformation, the clean, structured data is loaded into a destination optimized for its intended use. The final destination is frequently a data warehouse (like BigQuery), a data lake (like Cloud Storage with formats like Apache Iceberg), or other analytical data stores.

Downstream Uses
Orchestrate and Monitor

### Estado visible: Downstream Uses

Data sources
Data Ingestion
Data Transformation
Data Sink
Downstream Uses

While not part of the pipeline, this step is about the downstream uses of the processed data.

The value of the pipeline is realized when it is consumed by various applications and appropriate stakeholders.

Orchestrate and Monitor

### Estado visible: Orchestrate and Monitor

Data sources
Data Ingestion
Data Transformation
Data Sink
Downstream Uses
Orchestrate and Monitor

Orchestration and monitoring are essential components that wrap around the entire pipeline.

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `0abab33ecce8690e` | Provenance: `visible_rise_state_not_full_coverage`

Orchestration involves scheduling, managing, and coordinating the various tasks within the pipeline, ensuring they run in the correct order and handle dependencies.

Monitoring: This involves tracking the health, performance, and data quality of the pipeline, alerting on errors, and ensuring data integrity.

## Bloque `cmf7dh6d401kv07hn27mk4sci`

In this video, we take what we've learned about the batch data pipeline components, and apply that to Cymbal Superstore.

Click the play button to watch the video below.

## Bloque `cmhp05x2704zs07i4hhcz28w7`

*(sin texto visible)*

## Bloque `cmf7dh6d401kx07hnfxzoa92w`

Transcript

### Estado visible: Transcript

Transcript

In this lesson on batch data pipeline components, you'll break down the essential components that make up a functional batch data pipeline, understanding how each piece contributes to transforming raw data into valuable insights. As Cymbal Superstore grows and scales, it processes millions of daily billing transactions from diverse data sources with different file and data formats, which makes accurate financial reporting and timely invoicing a challenge. Batch pipelines are perfect for high-volume, scheduled tasks like financial reconciliation. Let's see how Cymbal's billing data flows through each essential pipeline stage.

It all starts with Cymbal's scattered and high-volume billing data arriving in various formats like CSVs and JSONs from different sources. The pipeline ingests all that scattered data automatically and lands it directly into Cloud Storage, which acts as our central staging area for all raw data.

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `50b65f3a99084a72` | Provenance: `visible_rise_state_not_full_coverage`

Next is data transformation, where you clean and structure the data using services like Dataflow for Apache Beam or Serverless for Apache Spark. You'll read the raw CSVs and JSONs from Cloud Storage. The goal is clean, consistent, structured data.

After transformation, the processed and structured data needs a final home. Cymbal's chosen BigQuery as its data sink and analytical data warehouse because it's optimized for fast queries on massive datasets.

Downstream use is about how the processed and ready-to-use data unlocks value and is used by different parts of the business. At Cymbal, the cleaned sales data is loaded into BigQuery for financial reporting, the historical data powers interactive business dashboards, and it's fed into machine learning models to predict future sales.

As a data engineer, you design and maintain these systems, or pipelines, that collect, process, and make this data accessible. But your job extends beyond building. You're responsible for the pipeline's consistent and reliable operation. Using tools like Cloud Composer, you'll schedule pipeline jobs to run automatically, known as orchestration, and you'll actively monitor the pipeline's health and data quality to ensure reliability for critical business operations.

On Google Cloud, services like Cloud Storage, Serverless for Apache Spark, and Dataflow for Apache Beam make it much easier and more efficient to run large data processing jobs because they take care of all the setup, scaling, and tear-down of job resources.

## Bloque `cmf7dh6d401ky07hn72vsa9tq`

Initial data ingestion

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `714b26787346e5b9` | Provenance: `visible_rise_state_not_full_coverage`

For batch data pipelines, the first step is collecting large volumes of raw data, like Cymbal Superstore's daily sales transactions. You can automate this process to land all those CSVs and JSONs directly into Google Cloud Storage, which acts as a central staging area for batch processing.

Importantly, Google Cloud also supports multi-cloud environments, allowing you to directly ingest and process data residing on other cloud platforms without needing to make costly copies or store duplicate data.

## Bloque `cmf7dh6d401kz07hnf16ubhjr`

Ingesting data programmatically

While large companies automate this data transfer from their systems, the following Python code snippet shows a basic way to programmatically upload a file to Google Cloud Storage. This means this action can be done using code, rather than manually or through a user interface.

Understanding this basic upload process is fundamental, as Cloud Storage acts as a central ingestion point for raw data in real-world batch pipelines, regardless of the data's original source.

## Bloque `cmf7dh6d401l007hng0ycecvd`

# Import the Cloud Storage library
from google.cloud import storage

# Function to upload a file to a bucket
def upload_blob(bucket_name, source_file_name, destination_blob_name):

# Create a client to interact with Storage
 storage_client = storage.Client()

# Get the specific bucket
 bucket = storage_client.bucket(bucket_name)

# Define the file's path and name in the bucket
 blob = bucket.blob(destination_blob_name)

# Upload the file from your computer
 blob.upload_from_filename(source_file_name)

# Confirm the upload
 print(f"File {source_file_name} uploaded to {destination_blob_name} in bucket {bucket_name}.")

## Bloque `cmf7dh6d401l107hnh6178mpe`

How this links to batch pipelines

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `8359401f7571b3fc` | Provenance: `visible_rise_state_not_full_coverage`

Once a batch is loaded to a Cloud Storage bucket, other Google Cloud services, like Serverless for Apache Spark or Dataflow, can then pick up this collected data for the next stage of batch processing, such as cleaning, transforming, and preparing the data for analysis.

Click each button to expand each item and learn more.

## Bloque `cmf7dh5yv003407d8ax2gge1e`

Initial Ingestion is Key
Use Cloud Storage as a Central Hub
Automation of Tasks is Essential
Database Ingestion can be Direct

### Estado visible: Initial Ingestion is Key

Initial Ingestion is Key

The very first step in any batch data pipeline is to get your raw data into a cloud system that can handle large amounts of information. This is called "Initial Ingestion."

For Cymbal Superstore, this means moving all their daily sales data from various systems and sources into Google Cloud.

Use Cloud Storage as a Central Hub
Automation of Tasks is Essential
Database Ingestion can be Direct

### Estado visible: Use Cloud Storage as a Central Hub

Initial Ingestion is Key
Use Cloud Storage as a Central Hub

Cloud Storage is like a big, organized digital warehouse where raw data from different sources, including other cloud providers, is ingested for your batch pipelines.

It's scalable and reliable, making it the perfect place to gather data from a variety of sources, for a specific batch (like a full day's sales), before you start processing it.

Automation of Tasks is Essential
Database Ingestion can be Direct

### Estado visible: Automation of Tasks is Essential

Initial Ingestion is Key
Use Cloud Storage as a Central Hub
Automation of Tasks is Essential

While the code example above showed a basic file upload, in real-world batch pipelines, this process is highly automated.

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `05d72ce801477aa6` | Provenance: `visible_rise_state_not_full_coverage`

There are many other libraries and tools that can be used to automate. For example, Python libraries allow you to write scripts that automatically move data from its source to Cloud Storage, ensuring a smooth and efficient start to your data processing workflow.

Database Ingestion can be Direct

### Estado visible: Database Ingestion can be Direct

Initial Ingestion is Key
Use Cloud Storage as a Central Hub
Automation of Tasks is Essential
Database Ingestion can be Direct

It's important to note that, if the data is in an accessible database, there is a high likelihood that you will pull the data directly into the pipeline and not create a file in Cloud Storage.

## Bloque `cmcmkb0gh002o07bl8d3t1pnl`

*(sin texto visible)*

## Bloque `cmfpm7u9b01c007k1dul1cvhq`

Review

A company needs to generate complex financial reports and update its data warehouse. The process must run daily after business hours, processing all of the day's transactions at once. This job is optimized for throughput, and immediate, real-time results are not required.

Which architectural pattern is the best fit?

Click the button that has the correct response to the question above.

## Bloque `cmfpm7u51002y07cy5f4egib7`

Real-time streaming
Batch processing
A transactional database (OLTP)

### Estado visible: Real-time streaming

Real-time streaming

Not quite. A streaming pipeline is for unbounded, continuous data (e.g., credit card fraud detection) where low-latency results are critical.

Batch processing
A transactional database (OLTP)

### Estado visible: Batch processing

Real-time streaming
Batch processing

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `4d125ebb5190b58e` | Provenance: `visible_rise_state_not_full_coverage`

Correct. Batch processing is designed for large, finite datasets processed at scheduled intervals (like end-of-day). It prioritizes high throughput (processing large volumes) over low latency, which fits this reporting scenario.

A transactional database (OLTP)

### Estado visible: A transactional database (OLTP)

Real-time streaming
Batch processing
A transactional database (OLTP)

Try again. A transactional database is designed to handle many small, fast transactions (like a purchase), not to process millions of them in a single analytical job.

Imagen visible: `images/de153a1774da59e3.png`
Descripción:

Imagen visible: `images/4bfa2799dc487e59.jpg`
Descripción:

Imagen visible: `images/215a5ac5f411fb79.jpg`
Descripción:

Imagen visible: `images/2ee982a27aa4b60a.png`
Descripción:

Imagen visible: `images/90e9ed8df1d7a0a5.png`
Descripción:

Imagen visible: `images/fe13f944b7787991.png`
Descripción:

Imagen visible: `images/eb519317cba048da.png`
Descripción:

Imagen visible: `images/d753d34c892968b1.png`
Descripción:

Imagen visible: `images/3b2b92921ef5f6ce.png`
Descripción:

Imagen visible: `images/487808e2827d8225.png`
Descripción:

Imagen visible: `images/e9504770359479e3.png`
Descripción:

Imagen visible: `images/75fd9b17ae3655ca.png`
Descripción:

Imagen visible: `images/4b62dca7931ecb6d.png`
Descripción:

Imagen visible: `images/183a99f28c070a63.png`
Descripción:

Imagen visible: `images/afc5ae12b659bba1.png`
Descripción:

Imagen visible: `images/6266e8095aa391c5.png`
Descripción:

Imagen visible: `images/f33d8a5e67edacd3.png`
Descripción:

Imagen visible: `images/333473b0d920f56f.png`
Descripción:

Imagen visible: `images/479931d7f802bc3d.png`
Descripción:

Imagen visible: `images/a98e877633a408c9.png`
Descripción:

## [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `a7535971d8d7f5d5` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

