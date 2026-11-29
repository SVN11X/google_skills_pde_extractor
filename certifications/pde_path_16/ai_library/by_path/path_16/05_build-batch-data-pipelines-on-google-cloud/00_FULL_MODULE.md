# 05. Build Batch Data Pipelines on Google Cloud

- Path: `16` | Module ID: `course_templates_53`
- Submodules: 31 | Total chunks: 513

## Tabla de contenidos

- 00. Build Batch Data Pipelines on Google Cloud (`overview`, 1 chunks)
- 01. Batch data pipelines and their use cases (`html_bundle`, 26 chunks)
- 02. Processing and common challenges (`html_bundle`, 17 chunks)
- 03. Module 1 Quiz: When to choose batch data pipelines (`quiz`, 1 chunks)
- 04. Design batch pipelines (`html_bundle`, 21 chunks)
- 05. Large scale data transformations (`html_bundle`, 31 chunks)
- 06. Dataflow and Serverless for Apache Spark (`html_bundle`, 47 chunks)
- 07. Module 2 Quiz: Design and transformations (`quiz`, 1 chunks)
- 08. Data connections and orchestration (`html_bundle`, 29 chunks)
- 09. Execute an Apache Spark pipeline (`html_bundle`, 24 chunks)
- 10. Optimize batch pipeline performance (`html_bundle`, 33 chunks)
- 11. Use Serverless for Apache Spark to Load BigQuery (`lab`, 7 chunks)
- 12. Build a Simple Batch Pipeline with Dataflow Job Builder UI (`lab`, 8 chunks)
- 13. Batch data validation and cleansing (`html_bundle`, 24 chunks)
- 14. Log and analyze errors (`html_bundle`, 22 chunks)
- 15. Schema evolution for batch pipelines (`html_bundle`, 27 chunks)
- 16. Module 3 Quiz: Data validation and schema evolution (`quiz`, 1 chunks)
- 17. Data integrity and duplication (`html_bundle`, 22 chunks)
- 18. Deduplication with Serverless for Apache Spark (`html_bundle`, 13 chunks)
- 19. Deduplication with Dataflow (`html_bundle`, 14 chunks)
- 20. Validate Data Quality for a Batch Data Pipeline using Serverless for Apache Spark (`lab`, 11 chunks)
- 21. Orchestration for batch processing (`html_bundle`, 16 chunks)
- 22. Cloud Composer (`html_bundle`, 42 chunks)
- 23. Module 4 Quiz: Orchestrations and DAGs (`quiz`, 1 chunks)
- 24. Unified observability (`html_bundle`, 16 chunks)
- 25. Alerts and troubleshooting (`html_bundle`, 20 chunks)
- 26. Module 4 Quiz: Observability (`quiz`, 1 chunks)
- 27. Visual pipeline management (`html_bundle`, 12 chunks)
- 28. Building Batch Pipelines in Cloud Data Fusion (`lab`, 13 chunks)
- 29. Congratulations: Course summary (`html_bundle`, 11 chunks)
- 99. Progress (`badge`, 1 chunks)

## 00. Build Batch Data Pipelines on Google Cloud (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/53

### [page] Build Batch Data Pipelines on Google Cloud
Source: https://www.skills.google/paths/16/course_templates/53
ID: `9fec24162fade34f` | Provenance: `extracted_page`

# Build Batch Data Pipelines on Google Cloud

Origen: https://www.skills.google/paths/16/course_templates/53

Course

# Build Batch Data Pipelines on Google Cloud

9 hours 15 minutes

Intermediate

Updated 11 months ago

Start

264

In this intermediate course, you will learn to design, build, and optimize robust batch data pipelines on Google Cloud. Moving beyond fundamental data handling, you will explore large-scale data transformations and efficient workflow orchestration, essential for timely business intelligence and critical reporting.

Get hands-on practice using Dataflow for Apache Beam and Serverless for Apache Spark (Dataproc Serverless) for implementation, and tackle crucial considerations for data quality, monitoring, and alerting to ensure pipeline reliability and operational excellence. A basic knowledge of data warehousing, ETL/ELT, SQL, Python, and Google Cloud concepts is recommended.

Earn a badge today!

## 01. Batch data pipelines and their use cases (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791

### [page] When to choose batch data pipelines - Batch data pipelines and their use cases | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `5bbb87f671c0d6fa` | Provenance: `extracted_page`

# When to choose batch data pipelines - Batch data pipelines and their use cases | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [recovered_html_bundle] html_bundle: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `50b65f3a99084a72` | Provenance: `visible_rise_state_not_full_coverage`

Next is data transformation, where you clean and structure the data using services like Dataflow for Apache Beam or Serverless for Apache Spark. You'll read the raw CSVs and JSONs from Cloud Storage. The goal is clean, consistent, structured data.

After transformation, the processed and structured data needs a final home. Cymbal's chosen BigQuery as its data sink and analytical data warehouse because it's optimized for fast queries on massive datasets.

Downstream use is about how the processed and ready-to-use data unlocks value and is used by different parts of the business. At Cymbal, the cleaned sales data is loaded into BigQuery for financial reporting, the historical data powers interactive business dashboards, and it's fed into machine learning models to predict future sales.

As a data engineer, you design and maintain these systems, or pipelines, that collect, process, and make this data accessible. But your job extends beyond building. You're responsible for the pipeline's consistent and reliable operation. Using tools like Cloud Composer, you'll schedule pipeline jobs to run automatically, known as orchestration, and you'll actively monitor the pipeline's health and data quality to ensure reliability for critical business operations.

On Google Cloud, services like Cloud Storage, Serverless for Apache Spark, and Dataflow for Apache Beam make it much easier and more efficient to run large data processing jobs because they take care of all the setup, scaling, and tear-down of job resources.

## Bloque `cmf7dh6d401ky07hn72vsa9tq`

Initial data ingestion

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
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

### [rise_deep_observation] Observación: 592791
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592791
ID: `a7535971d8d7f5d5` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 02. Processing and common challenges (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792

### [page] When to choose batch data pipelines - Processing and common challenges | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `5d460ef1ef61dbe7` | Provenance: `extracted_page`

# When to choose batch data pipelines - Processing and common challenges | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `36bdfd7c29101a7a` | Provenance: `recovered_local_resource`

## Processing and common challenges

Processing and common challenges

Batch processing versus batch pipelines

While "batch data pipelines" and "batch data processing" are closely related and often used interchangeably in casual conversation, there's a subtle but important distinction.

Click each flashcard to learn more.

Click to flip

Batch data processing

Click to flip

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

Processing massive historical data is mission-critical for many organizations. However, instant processing for large analytical tasks is inefficient; so a method for accumulated data is needed.

Key features of batch data processing

Since batch data processing must handle entire high volumes of data, the process must have four key features shown below.

Click each tab to learn more.

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Batch processing jobs are fundamentally designed for periodic execution, often triggered by a schedule (e.g., daily at midnight) or a predefined event (e.g., source file availability).

This automation minimizes manual intervention, ensures consistent processing cycles, and is crucial for utilizing compute resources during off-peak hours, thereby enhancing operational efficiency.

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `a9759fd305f41097` | Provenance: `recovered_local_resource`

Remember, not all data needs instant processing. For tasks like monthly reports or long-term trend analysis, scheduled batch processing is more efficient and reliable, avoiding complex and costly instant processing.

In the video below, you'll take a practical look at batch processing in the context of Cymbal Superstore.

Click the play button to watch the video.

Transcript

Cymbal Superstore's pipeline challenges

Building and maintaining batch data pipelines presents significant difficulties due to data volume and variety. Not addressing these leads to inaccurate reports, delayed insights, and higher costs. Understanding these challenges is crucial for designing robust solutions.

Cymbal Superstore has a few key challenges with its data quality:

Click each flashcard to learn more.

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

Build solutions

The video below takes a look at how different Google Cloud services can help you resolve the various data concerns at Cymbal Superstore.

Transcript

What's next?

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `344038c30365f136` | Provenance: `recovered_local_resource`

In the upcoming modules, you will dive deeper into how these specific Google Cloud services are used to build, manage, and optimize scalable and reliable batch data pipelines for real-world scenarios, like Cymbal Superstore's.

Review

A data engineer is designing a pipeline that must process terabytes of log files. The key requirements are that it must:

1. Efficiently process the entire massive dataset as a whole.

2. Be cost-effective by only using significant compute resources during its scheduled nightly run.

Which core features of batch processing does this design emphasize?

(Select all that apply)

Low latency

High throughput

Resource optimization

Continuous ingestion

SUBMIT

Incorrect

High throughput is the feature that allows for the efficient processing of massive (terabyte/petabyte) datasets (Requirement 1).

Resource optimization is the ability to provision resources for the job and then de-provision (scale to zero) when it's done, which directly addresses the cost-effectiveness requirement (Requirement 2).

Low latency and continuous ingestion are primary features of streaming pipelines, not batch.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Processing and common challenges

Batch processing versus batch pipelines

While "batch data pipelines" and "batch data processing" are closely related and often used interchangeably in casual conversation, there's a subtle but important distinction.

Click each flashcard to learn more.

Click to flip

Batch data processing

Click to flip

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `c24357ecc28b5196` | Provenance: `recovered_local_resource`

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

Processing massive historical data is mission-critical for many organizations. However, instant processing for large analytical tasks is inefficient; so a method for accumulated data is needed.

Key features of batch data processing

Since batch data processing must handle entire high volumes of data, the process must have four key features shown below.

Click each tab to learn more.

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Batch processing jobs are fundamentally designed for periodic execution, often triggered by a schedule (e.g., daily at midnight) or a predefined event (e.g., source file availability).

This automation minimizes manual intervention, ensures consistent processing cycles, and is crucial for utilizing compute resources during off-peak hours, thereby enhancing operational efficiency.

Remember, not all data needs instant processing. For tasks like monthly reports or long-term trend analysis, scheduled batch processing is more efficient and reliable, avoiding complex and costly instant processing.

In the video below, you'll take a practical look at batch processing in the context of Cymbal Superstore.

Click the play button to watch the video.

Transcript

Cymbal Superstore's pipeline challenges

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `159a25bb63a10700` | Provenance: `recovered_local_resource`

Building and maintaining batch data pipelines presents significant difficulties due to data volume and variety. Not addressing these leads to inaccurate reports, delayed insights, and higher costs. Understanding these challenges is crucial for designing robust solutions.

Cymbal Superstore has a few key challenges with its data quality:

Click each flashcard to learn more.

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

Build solutions

The video below takes a look at how different Google Cloud services can help you resolve the various data concerns at Cymbal Superstore.

Transcript

What's next?

In the upcoming modules, you will dive deeper into how these specific Google Cloud services are used to build, manage, and optimize scalable and reliable batch data pipelines for real-world scenarios, like Cymbal Superstore's.

Review

A data engineer is designing a pipeline that must process terabytes of log files. The key requirements are that it must:

1. Efficiently process the entire massive dataset as a whole.

2. Be cost-effective by only using significant compute resources during its scheduled nightly run.

### [recovered_html_bundle] html_bundle: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `8104293ac433ad42` | Provenance: `recovered_local_resource`

Which core features of batch processing does this design emphasize?

(Select all that apply)

Low latency

High throughput

Resource optimization

Continuous ingestion

SUBMIT

Incorrect

High throughput is the feature that allows for the efficient processing of massive (terabyte/petabyte) datasets (Requirement 1).

Resource optimization is the ability to provision resources for the job and then de-provision (scale to zero) when it's done, which directly addresses the cost-effectiveness requirement (Requirement 2).

Low latency and continuous ingestion are primary features of streaming pipelines, not batch.

TAKE AGAIN

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `6bac6a92e4c3af8d` | Provenance: `visible_rise_state_not_full_coverage`

# Processing and common challenges

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
Identificador Rise: `PBxF1878M9epJZk44yXeTNE_vZ0oXSSe`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7dnu1r01k107i10c08flo3`

Batch processing versus batch pipelines

## Bloque `cmf7dnu1r01k207i1ei3yf6t1`

While "batch data pipelines" and "batch data processing" are closely related and often used interchangeably in casual conversation, there's a subtle but important distinction.

Click each flashcard to learn more.

## Bloque `cmf7dnu1r01k307i173a9exvj`

Click to flip

Batch data processing

Click to flip

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

### Estado visible: control 0

Click to flip

Batch data processing

Click to flip

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

### Estado visible: control 1

Click to flip

Batch data processing

Click to flip

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `6aa88d50962c9830` | Provenance: `visible_rise_state_not_full_coverage`

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

### Estado visible: control 2

Click to flip

Batch data processing

Click to flip

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

### Estado visible: control 3

Click to flip

Batch data processing

Click to flip

The method or technique of handling data. It's about collecting data over a period (a "batch") and then processing that entire batch in a single, scheduled run.

Click to flip

Batch data pipelines

Click to flip

The entire automated system or infrastructure that implements batch data processing. It's the series of interconnected stages that systematically move and process data in batches from source to destination.

## Bloque `cmf7dnu1r01k407i141mt8id8`

Processing massive historical data is mission-critical for many organizations. However, instant processing for large analytical tasks is inefficient; so a method for accumulated data is needed.

## Bloque `cmf7dnu1r01k507i10z2y2so6`

Key features of batch data processing

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `b527d15e76b6a765` | Provenance: `visible_rise_state_not_full_coverage`

Since batch data processing must handle entire high volumes of data, the process must have four key features shown below.

Click each tab to learn more.

## Bloque `cmf7dnu1r01k607i1f5332tq8`

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Batch processing jobs are fundamentally designed for periodic execution, often triggered by a schedule (e.g., daily at midnight) or a predefined event (e.g., source file availability).

This automation minimizes manual intervention, ensures consistent processing cycles, and is crucial for utilizing compute resources during off-peak hours, thereby enhancing operational efficiency.

### Estado visible: HIGH THROUGHPUT

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Batch systems are engineered to efficiently process massive datasets that have accumulated over time (ranging from gigabytes to petabytes).

Their architecture prioritizes the rapid processing of a large quantity of data records, making them ideal for comprehensive data transformations, aggregations, and analyses where real-time latency is not a primary concern.

### Estado visible: LATENCY

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Unlike real-time or streaming systems, batch processing operates in a non-interactive, "offline" mode. There's an inherent latency between data ingestion and the availability of processed results.

This characteristic makes it suitable for use cases where consolidated, accurate results are more critical than immediate responses.

### Estado visible: RESOURCE OPTIMIZATION

SCHEDULED AND AUTOMATED
HIGH THROUGHPUT
LATENCY
RESOURCE OPTIMIZATION

Compute resources can be provisioned, scaled up for the duration of a job, and then de-provisioned or scaled down.

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `3ad4c28524839cfb` | Provenance: `visible_rise_state_not_full_coverage`

This "burst" nature of resource consumption avoids the continuous operational costs associated with always-on, real-time infrastructure, making it a highly economical choice for many analytical workloads.

## Bloque `cmf7dnu1r01k707i1cw5q17ua`

Remember, not all data needs instant processing. For tasks like monthly reports or long-term trend analysis, scheduled batch processing is more efficient and reliable, avoiding complex and costly instant processing.

## Bloque `cmf7dnu1r01k807i1hgticu3d`

In the video below, you'll take a practical look at batch processing in the context of Cymbal Superstore.

Click the play button to watch the video.

## Bloque `cmhtay7ob005e07gzer1te9h4`

*(sin texto visible)*

## Bloque `cmf7dntpr000s07d7cq8e4pmf`

Transcript

### Estado visible: Transcript

Transcript

Effective data processing is essential for organizations like Cymbal Superstore to transform raw, chaotic information into valuable, actionable insights. Cymbal Superstore faces a massive challenge: millions of daily billing transactions from diverse sources make accurate financial reporting nearly impossible. Processing this large volume of historical data instantly for comprehensive analytics is inefficient. That's why batch data processing is Cymbal's ideal solution. Its key characteristics directly benefit Cymbal.

With automated execution, batch jobs are scheduled and run automatically, ensuring Cymbal's daily billing data is processed reliably without constant manual intervention.

High-throughput means Cymbal's daily transactions are handled efficiently within specific timeframes for timely reports.

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `6065629130d8b65f` | Provenance: `visible_rise_state_not_full_coverage`

Latency is acceptable because there is not a requirement for immediate, real-time responses for Cymbal financial reports. Monthly reconciliations use consolidated data from an entire period, making a slight delay acceptable and efficient.

And with resource optimization, computing power scales up intensely for processing Cymbal's large billing batches and then scales down, meaning Cymbal only pays for resources while actively running jobs, optimizing costs.

## Bloque `cmf7dowmj003a07dn4c3phjri`

Cymbal Superstore's pipeline challenges

## Bloque `cmdvyu7gb00bi07b53q97h5ua`

Building and maintaining batch data pipelines presents significant difficulties due to data volume and variety. Not addressing these leads to inaccurate reports, delayed insights, and higher costs. Understanding these challenges is crucial for designing robust solutions.

Cymbal Superstore has a few key challenges with its data quality:

Click each flashcard to learn more.

## Bloque `cmcf0ewu906eh07it70s0hwyg`

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 0

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `ea512706d92f75f9` | Provenance: `visible_rise_state_not_full_coverage`

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 1

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 2

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `25cce4906b206537` | Provenance: `visible_rise_state_not_full_coverage`

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 3

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 4

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 5

Click to flip

Volume and scale

Click to flip

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `3035b3b0c5edae15` | Provenance: `visible_rise_state_not_full_coverage`

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 6

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

### Estado visible: control 7

Click to flip

Volume and scale

Click to flip

Rapid data growth overwhelms old systems.

Pipelines must auto-scale for fluctuating data volumes.

Click to flip

Data quality

Click to flip

Diverse data sources lead to format issues and errors.

Clean, consistent data is crucial for accurate financial reporting.

Click to flip

Complexity and maintainability

Click to flip

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `583fda591b09f860` | Provenance: `visible_rise_state_not_full_coverage`

Pipelines become complicated with more sources and logic, making them hard to manage and fix.

Click to flip

Reliability, error handling, and observability

Click to flip

Batch job failures delay reports.

Pipelines need to be reliable, handle errors gracefully, and provide performance insights.

## Bloque `cmcffhscf00sf07b2b0vl8smi`

Build solutions

The video below takes a look at how different Google Cloud services can help you resolve the various data concerns at Cymbal Superstore.

## Bloque `cmhp0kp0206cw07i37u7n35mz`

*(sin texto visible)*

## Bloque `cme1g2d7206oa07jw64tz7pyf`

Transcript

### Estado visible: Transcript

Transcript

Google Cloud offers a unified ecosystem of services specifically designed to overcome these batch data pipeline challenges by leveraging serverless and fully managed tools, like Cloud Storage, Serverless for Apache Spark, Dataflow, and BigQuery, you can significantly simplify the data engineering process. These services automatically scale to handle immense data volumes, abstract away complex infrastructure management, and integrate robust monitoring and error handling through Cloud Logging and Cloud Monitoring.

This powerful approach allows you to focus proactively on designing and implementing effective data solutions for the enterprise rather than struggling with system complexities.

## Bloque `cmcf2yojc00mi078u0fwg64sg`

What's next?

In the upcoming modules, you will dive deeper into how these specific Google Cloud services are used to build, manage, and optimize scalable and reliable batch data pipelines for real-world scenarios, like Cymbal Superstore's.

## Bloque `cmdgamfbi006408ciai84111x`

*(sin texto visible)*

## Bloque `cmfpmgwnn003607f6426xb4a7`

Review

## Bloque `cmfpmelum01na07k74flj1wqf`

### [rise_deep_observation] Observación: 592792
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592792
ID: `d16066e73a413841` | Provenance: `visible_rise_state_not_full_coverage`

A data engineer is designing a pipeline that must process terabytes of log files. The key requirements are that it must:

1. Efficiently process the entire massive dataset as a whole.

2. Be cost-effective by only using significant compute resources during its scheduled nightly run.

Which core features of batch processing does this design emphasize?

(Select all that apply)

Low latency

High throughput

Resource optimization

Continuous ingestion

SUBMIT

Incorrect

High throughput is the feature that allows for the efficient processing of massive (terabyte/petabyte) datasets (Requirement 1).

Resource optimization is the ability to provision resources for the job and then de-provision (scale to zero) when it's done, which directly addresses the cost-effectiveness requirement (Requirement 2).

Low latency and continuous ingestion are primary features of streaming pipelines, not batch.

TAKE AGAIN

Imagen visible: `images/f5962f6690bb1c3d.png`
Descripción: Image of a variety of data, represented by different colored shapes, dropping into the funnel of a processing machine.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 03. Module 1 Quiz: When to choose batch data pipelines (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/53/quizzes/592793

### [page] Module 1 Quiz: When to choose batch data pipelines
Source: https://www.skills.google/paths/16/course_templates/53/quizzes/592793
ID: `ab844957dab26e5d` | Provenance: `extracted_page`

# Module 1 Quiz: When to choose batch data pipelines

Origen: https://www.skills.google/paths/16/course_templates/53/quizzes/592793

# Module 1 Quiz: When to choose batch data pipelines

10 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967479/quizzes/592793/start)

Previous

Next

## 04. Design batch pipelines (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794

### [page] Design and build batch data pipelines - Design batch pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c3d85d7579d184ff` | Provenance: `extracted_page`

# Design and build batch data pipelines - Design batch pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `ee767e33cdedcc6d` | Provenance: `recovered_local_resource`

## Design batch pipelines

Design batch pipelines

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

Click the play button below to an overview of module 2.

Transcript

Pipelines solve business challenges

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

What is pipeline design

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `0e5d62ab6fc51db9` | Provenance: `recovered_local_resource`

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

Distributed processing for scale

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

When failures happen

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `5a1da107e849e1f2` | Provenance: `recovered_local_resource`

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

Resolution in this scenario typically involves:

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

Distributed processing on Google Cloud

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `f2a65d759e1d70bb` | Provenance: `recovered_local_resource`

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

Design for high throughput

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

Click each button to expand the 4 items and learn more.

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

•

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `59c41460367658ce` | Provenance: `recovered_local_resource`

Transcript

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

Review

To optimize a large-scale batch pipeline, you must address common bottlenecks.

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
Effective data partitioning
Selectable item
I/O optimization
Selectable item
SUBMIT

Correct

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `81cd7ac0aee4b4ca` | Provenance: `recovered_local_resource`

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Design batch pipelines

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `7f00120871f60823` | Provenance: `recovered_local_resource`

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

Click the play button below to an overview of module 2.

Transcript

Pipelines solve business challenges

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

What is pipeline design

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

Distributed processing for scale

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `f89b1b9dedfe3b00` | Provenance: `recovered_local_resource`

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

When failures happen

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

Resolution in this scenario typically involves:

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

Distributed processing on Google Cloud

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c4b1eca7456208a3` | Provenance: `recovered_local_resource`

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

Design for high throughput

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

Click each button to expand the 4 items and learn more.

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

•

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `0ef3a68cde025fd5` | Provenance: `recovered_local_resource`

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

Transcript

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

Review

To optimize a large-scale batch pipeline, you must address common bottlenecks.

### [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `559ee7a29b0460b7` | Provenance: `recovered_local_resource`

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
I/O optimization
Selectable item
Effective data partitioning
Selectable item
SUBMIT

Correct

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `1e6e86c04b9efb14` | Provenance: `visible_rise_state_not_full_coverage`

# Design batch pipelines

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
Identificador Rise: `hsZRtDgGB_z5JchFCHSvcfcc_0PVTih1`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7e0anc01mg07hn754ubyr3`

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

## Bloque `cmf7e0anc01mh07hne9usbtm5`

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

## Bloque `cmf7e0anc01mi07hng3pbanuv`

Click the play button below to an overview of module 2.

## Bloque `cmhp0otx603lz08erfneo9fsn`

*(sin texto visible)*

## Bloque `cmf7e0anc01mk07hnhn0d4dh9`

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `da44da70b7092453` | Provenance: `visible_rise_state_not_full_coverage`

Transcript

### Estado visible: Transcript

Transcript

Welcome to Design and Build Batch Data Pipelines, module 2 of the Build Batch Data Pipelines course. This module is divided into three key lessons.

In lesson one, batch data pipeline design, you'll explore core design strategies for scalable batch data pipelines and batch jobs for high throughput and cost efficiency.

Then, in lesson two, large-scale data transformation, you'll focus on the principles of large-scale data transformations, use cases for complex joins and aggregations, and best practices for handling data sources and sinks.

And finally, in lesson three, you'll optimize the batch pipeline by implementing techniques for analyzing and improving pipeline performance, identifying bottlenecks, and creating strategies for high throughput.

## Bloque `cme2xe3yr091z07d669re1zke`

Pipelines solve business challenges

## Bloque `cme2xe3yr091y07d60uly6t0b`

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

## Bloque `cmf7e1js803cd347hcj2ex8bs`

What is pipeline design

## Bloque `cme2xe3yr092007d61jp0ej35`

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `23ceffc37a76e929` | Provenance: `visible_rise_state_not_full_coverage`

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

## Bloque `cme2xe3yr092107d6gq5o3yce`

Distributed processing for scale

## Bloque `cme2xe3yr092207d6ezu0hoh1`

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

## Bloque `cme2xe3yr092307d6fjgpcwjb`

*(sin texto visible)*

## Bloque `cme2xe3yr092407d6ebcq3fbq`

When failures happen

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c5ab55043594eaaa` | Provenance: `visible_rise_state_not_full_coverage`

Resolution in this scenario typically involves:

## Bloque `cme2xe3yr092507d6b5hhg98c`

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

## Bloque `cme2xe3r500a007c9dl3x99g1`

Distributed processing on Google Cloud

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

## Bloque `cme6d7jct0004079b5hb74apu`

Design for high throughput

## Bloque `cmcxqixj7000207f94iv52bf3`

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `88e225d2b70bdf7c` | Provenance: `visible_rise_state_not_full_coverage`

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

## Bloque `cmcxqq4l8002h07gp1y6o257i`

Click each button to expand the 4 items and learn more.

## Bloque `cmcxqq4l8002i07gp5h3rgf68`

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

### Estado visible: Optimal Batch Sizing

Optimal Batch Sizing

Determining the right volume of data to process in a single operation to balance latency and efficiency.

Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

### Estado visible: Effective Data Partitioning

Optimal Batch Sizing
Effective Data Partitioning

Dividing large datasets into smaller independent chunks (also called sharding) based on a key (e.g., date, region) to enable parallel processing and minimize data shuffling.

Data shuffling refers to the process of redistributing data across the nodes or workers in a distributed processing system, and it is a computationally expensive and potentially slow operation.

I/O Optimization
Efficient Resource Utilization

### Estado visible: I/O Optimization

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `2148ba6a65110cf8` | Provenance: `visible_rise_state_not_full_coverage`

Using efficient file formats and techniques that minimize redundant reads and writes, often leveraging columnar storage and compression.

Efficient Resource Utilization

### Estado visible: Efficient Resource Utilization

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Maximizing the use of compute resources through effective parallelism, memory management, and workload balancing.

## Bloque `cme2xeskk01od347fz8s6mxry`

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

## Bloque `cmcydb9yg03x007l9eo7xc5vb`

•

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

## Bloque `cmcydbhw20099347dgfdqxz68`

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

## Bloque `cmhp0rpp103nr08erdpd80zpt`

*(sin texto visible)*

## Bloque `cme1haioo009607ko56xy9w7c`

Transcript

### Estado visible: Transcript

Transcript

Think back to Cymbal Superstore and its challenges.

It generates a massive new data set daily.

Its data comes from a broad range of sources and is in a variety of formats,

It needs timely and accurate reports for Cymbal Superstore's daily transaction data.

Optimal Batch Sizing

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `9eae02266751bbb7` | Provenance: `visible_rise_state_not_full_coverage`

Optimal batch sizing means determining how many transactions are processed at once by a worker node.

Too small a batch size can lead to excessive overhead, like frequent setup and teardown costs for each batch.

Too large a batch size can overwhelm a worker's memory, lead to longer processing times for individual batches, and increase the risk of failure for that batch if an error occurs.

Setting the right batch size for Cymbal's data ensures efficient use of cloud resources, minimizes processing costs, and delivers processed data when needed.

Partitioning

Partitioning is about how a large data set is divided into smaller, non-overlapping, manageable batches, called partitions, based on a specific key, for example, customer ID, transaction date, or geographical region.

Each record typically belongs to exactly one partition.

This allows different parts of the data to be processed in parallel across multiple distributed worker nodes.

If Cymbal Superstore's data is not effectively partitioned, like when the data is not evenly distributed across keys, it creates data skew.

In a distributed environment, this means one worker node would be overloaded with a disproportionate amount of data while others sit idle, creating a severe bottleneck.

This slows down the entire distributed pipeline and increases latency and costs due to inefficient resource utilization.

I/O Optimization

I/O optimization for Cymbal Superstore focuses on efficiently making data reads and writes to and from distributed storage.

File formats that are optimized for distributed systems, like Parquet, have two important features.

Columnar storage allows distributed processing engines to quickly read only the necessary columns.

Compression reduces storage costs and network transfer times.

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `ef8ee7e6a33656f2` | Provenance: `visible_rise_state_not_full_coverage`

Efficient Resource Utilization

Efficient resource utilization is achieved by maximizing the use of compute resources across all worker nodes through effective parallelism, memory management, and workload balancing.

## Bloque `cmcykoekg003a07ap19lq50zh`

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

## Bloque `cme2x4f0w094z07fi4zlu91sl`

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

### Estado visible: I/O OPTIMIZATION

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's detailed file-level metadata enables query engines to perform advanced file pruning, reading only the files necessary for a job.

This drastically reduces the amount of data scanned from Cloud Storage, providing a critical boost to speed.

### Estado visible: PERFORMANCE

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Data access patterns change over time, but your pipelines need to remain fast.

Iceberg's partition evolution allows you to update the physical data layout to maintain optimal query performance without breaking downstream jobs.

## Bloque `cme2xagcn010z347fxs01e6cy`

### [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `b206c1670d5e8979` | Provenance: `visible_rise_state_not_full_coverage`

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

## Bloque `cmcxqveot000d07a3aqikfiy5`

*(sin texto visible)*

## Bloque `cmhp65z1100ok07a7hjjkddn0`

Review

## Bloque `cmfpwd2qa02zz3b7gp3q9ydhu`

To optimize a large-scale batch pipeline, you must address common bottlenecks.

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
Effective data partitioning
Selectable item
I/O optimization
Selectable item
SUBMIT

Correct

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

Imagen visible: `images/b26fc643e3702077.png`
Descripción: alt=""

Imagen visible: `images/6299761864a8a342.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 05. Large scale data transformations (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795

### [page] Design and build batch data pipelines - Large scale data transformations | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `5aec246bdc74afa7` | Provenance: `extracted_page`

# Design and build batch data pipelines - Large scale data transformations | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `ebbd66996658f532` | Provenance: `recovered_local_resource`

## Large scale data transformations

Large scale data transformations

Transform data at scale

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

Transcript

Core principles of transformation

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

•

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

What are transformations

Transformations involve a spectrum of operations.

•

Cleansing to correct errors and handle missing data.

•

Standardization to ensure consistent formats and values.

•

Deduplication to remove redundant records.

•

Aggregation to summarize data.

•

Enrichment to combine data with external sources.

•

Restructuring to reshape data for specific needs.

Click each tab below to learn more about the principles that guide these processes.

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `e777064a5eb45e09` | Provenance: `recovered_local_resource`

Immutability to ensure data records, once created, are not changed..

All these operations must be performed with effective parallelization to handle large volumes efficiently.

Dataflow transforms

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

ParDo
GroupByKey
Combine
CoGroupByKey

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `87ec9a79e1479a5c` | Provenance: `recovered_local_resource`

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

Transforms with Serverless for Apache Spark

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

Data Cleansing
Data Enrichment and Joins

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

Decision making with a holistic view

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `09b26fcaed47a9a4` | Provenance: `recovered_local_resource`

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `4a90dea3701380ea` | Provenance: `recovered_local_resource`

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

Transcript

Using job builder UI and Dataflow templates

You can implement joins and aggregations in Dataflow using the job builder by referencing a pre-built or custom template and defining its parameters. This method allows you to construct complex pipelines without writing explicit code.

The job builder UI in the Google Cloud console provides a form-based UI where you can quickly define your Dataflow job.  To perform transformations, you use a Google-provided template that encapsulates the necessary Apache Beam logic.

For example, to join two datasets from Cloud Storage, you would use a template like Join_two_files_and_write_to_BigQuery. In the YAML file, you would then specify the parameters for this template, such as:

inputFile1 and inputFile2: The Cloud Storage paths to your source files.

joinKey1 and joinKey2: The column headers to use as the join key from each file.

outputTable: The destination BigQuery table.

Similarly, for aggregations, you would use a template designed for that purpose and configure its specific parameters through the job builder UI.  This approach encapsulates underlying Beam transforms like CoGroupByKey (for joins) or GroupByKey and Combine (for aggregations) within the template, allowing you to focus on the pipeline's logic rather than its code implementation.

To learn more about using the job builder UI, see the official documentation
(opens in a new tab)
.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `dd54c7f7e870ad49` | Provenance: `recovered_local_resource`

For details on available templates and how to use them, refer to the Dataflow templates documentation
(opens in a new tab)
.

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

You write the logic for joins and aggregations directly in your Python script. This gives you fine-grained control over the data transformations.

Joins: The Spark DataFrame API supports a wide range of join types, including inner, outer, left_outer, right_outer, full_outer, semi, and anti. You can execute these joins using either DataFrame methods (e.g., df1.join(df2, on="key", how="inner")) or by writing standard SQL queries against temporary views.

Aggregations: Spark SQL provides standard aggregate functions like COUNT, SUM, AVG, MIN, and MAX. For more complex analytical needs, you can use advanced window functions such as ROW_NUMBER, LEAD, LAG, and RANK to perform calculations across a set of rows related to the current row.

This code-centric approach allows for highly customized and optimized transformations directly within your batch pipeline.

For the latest information on join strategies and performance tuning, see the Apache Spark official documentation
(opens in a new tab)
.

To get more familiar with using Spark with Python, refer to the official PySpark Quick Start guide
(opens in a new tab)
.

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `f07a85eea72b2774` | Provenance: `recovered_local_resource`

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

Review

A pipeline reads raw transaction logs that only contain a product_id. To make the data useful for analysis, the pipeline must join this data with a separate "product" database to add the product's name, category, and price.

What is this transformation principle called?

Data aggregation

Data cleansing

Data enrichment

SUBMIT

Incorrect

Data Enrichment is the principle of combining a primary dataset with contextual data from other sources (like joining with a product database) to make it more useful.

Data Aggregation involves summarizing data (e.g., calculating a SUM or COUNT), not adding new contextual columns from another source.

Data Cleansing involves fixing or removing incorrect or malformed data, not adding new information.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Large scale data transformations

Transform data at scale

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

Transcript

Core principles of transformation

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

•

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `105de838c22d12a5` | Provenance: `recovered_local_resource`

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

What are transformations

Transformations involve a spectrum of operations.

•

Cleansing to correct errors and handle missing data.

•

Standardization to ensure consistent formats and values.

•

Deduplication to remove redundant records.

•

Aggregation to summarize data.

•

Enrichment to combine data with external sources.

•

Restructuring to reshape data for specific needs.

Click each tab below to learn more about the principles that guide these processes.

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Immutability to ensure data records, once created, are not changed..

All these operations must be performed with effective parallelization to handle large volumes efficiently.

Dataflow transforms

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

ParDo
GroupByKey
Combine
CoGroupByKey

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `40bd958a96e0f3d1` | Provenance: `recovered_local_resource`

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `42a8fc485d3a0780` | Provenance: `recovered_local_resource`

Transforms with Serverless for Apache Spark

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

Data Cleansing
Data Enrichment and Joins

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

Decision making with a holistic view

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `201e4fc647905ffd` | Provenance: `recovered_local_resource`

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

Transcript

Using job builder UI and Dataflow templates

You can implement joins and aggregations in Dataflow using the job builder by referencing a pre-built or custom template and defining its parameters. This method allows you to construct complex pipelines without writing explicit code.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `75be2b3b1ccc243c` | Provenance: `recovered_local_resource`

The job builder UI in the Google Cloud console provides a form-based UI where you can quickly define your Dataflow job.  To perform transformations, you use a Google-provided template that encapsulates the necessary Apache Beam logic.

For example, to join two datasets from Cloud Storage, you would use a template like Join_two_files_and_write_to_BigQuery. In the YAML file, you would then specify the parameters for this template, such as:

inputFile1 and inputFile2: The Cloud Storage paths to your source files.

joinKey1 and joinKey2: The column headers to use as the join key from each file.

outputTable: The destination BigQuery table.

Similarly, for aggregations, you would use a template designed for that purpose and configure its specific parameters through the job builder UI.  This approach encapsulates underlying Beam transforms like CoGroupByKey (for joins) or GroupByKey and Combine (for aggregations) within the template, allowing you to focus on the pipeline's logic rather than its code implementation.

To learn more about using the job builder UI, see the official documentation
(opens in a new tab)
.

For details on available templates and how to use them, refer to the Dataflow templates documentation
(opens in a new tab)
.

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

You write the logic for joins and aggregations directly in your Python script. This gives you fine-grained control over the data transformations.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `b57f35baf3acfb03` | Provenance: `recovered_local_resource`

Joins: The Spark DataFrame API supports a wide range of join types, including inner, outer, left_outer, right_outer, full_outer, semi, and anti. You can execute these joins using either DataFrame methods (e.g., df1.join(df2, on="key", how="inner")) or by writing standard SQL queries against temporary views.

Aggregations: Spark SQL provides standard aggregate functions like COUNT, SUM, AVG, MIN, and MAX. For more complex analytical needs, you can use advanced window functions such as ROW_NUMBER, LEAD, LAG, and RANK to perform calculations across a set of rows related to the current row.

This code-centric approach allows for highly customized and optimized transformations directly within your batch pipeline.

For the latest information on join strategies and performance tuning, see the Apache Spark official documentation
(opens in a new tab)
.

To get more familiar with using Spark with Python, refer to the official PySpark Quick Start guide
(opens in a new tab)
.

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

Review

A pipeline reads raw transaction logs that only contain a product_id. To make the data useful for analysis, the pipeline must join this data with a separate "product" database to add the product's name, category, and price.

### [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0563cecfb0e919c9` | Provenance: `recovered_local_resource`

What is this transformation principle called?

Data aggregation

Data cleansing

Data enrichment

SUBMIT

Incorrect

Data Enrichment is the principle of combining a primary dataset with contextual data from other sources (like joining with a product database) to make it more useful.

Data Aggregation involves summarizing data (e.g., calculating a SUM or COUNT), not adding new contextual columns from another source.

Data Cleansing involves fixing or removing incorrect or malformed data, not adding new information.

TAKE AGAIN

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0b24c4dee4b79d24` | Provenance: `visible_rise_state_not_full_coverage`

# Large scale data transformations

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
Identificador Rise: `jV7297KKC-qEouXDUBYxyS-sKk-P1INq`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cme6ddxf000q107pfeg8v63u5`

Transform data at scale

## Bloque `cme6ddxf000q207pf9nfzfap2`

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

## Bloque `cmhp0umr305cl07i46pab7x7d`

*(sin texto visible)*

## Bloque `cme6ddx4g002f079iggfmbzhs`

Transcript

### Estado visible: Transcript

Transcript

For Cymbal Superstore, raw billing transactions require meticulous cleaning, standardization, and aggregation. In addition, it needs to join a range of different datasets to derive meaningful business insights.

In this lesson, you'll explore:

the core principles of transformation,

how to handle complex joins and aggregations,

and best practices for interacting with various data sources and sinks.

By the end of this lesson, you'll be able to apply these principles and implement transformations in your pipelines.

## Bloque `cme6de6fc002l079y9tsza67g`

Core principles of transformation

## Bloque `cmd8mlt40004s08e0hiumclvh`

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

## Bloque `cmd8mq00t042v07fn89cscnmk`

•

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `31c0644bb236abb6` | Provenance: `visible_rise_state_not_full_coverage`

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

## Bloque `RL082yiu63XmLVmwMYf_ZIZx_y5dmkRU`

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

## Bloque `cmd8mpw7d00cj07ce4mi9aj80`

What are transformations

Transformations involve a spectrum of operations.

## Bloque `cmd8n49vu059k347evdnfpyvq`

•

Cleansing to correct errors and handle missing data.

•

Standardization to ensure consistent formats and values.

•

Deduplication to remove redundant records.

•

Aggregation to summarize data.

•

Enrichment to combine data with external sources.

•

Restructuring to reshape data for specific needs.

## Bloque `cmd8n34ok0583347e65wzme79`

Click each tab below to learn more about the principles that guide these processes.

## Bloque `cme6dh20w00ob07l1c7br14u9`

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Immutability to ensure data records, once created, are not changed..

### Estado visible: IDEMPOTENCY

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Idempotency means repeated execution of a transformation yields the same result.

### Estado visible: SCHEMA ENFORCEMENT

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Schema enforcement to ensure data conforms to a predefined structure.

## Bloque `cmd8mxpoz055p347exv339t11`

All these operations must be performed with effective parallelization to handle large volumes efficiently.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `faf94e2ea45c17d9` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `DSASADeuBDdUkr15BotbXS8YpNYjVyoL`

Dataflow transforms

## Bloque `kpYLPAENPoBQhxp3ZOOAMnzf7U7cz7X7`

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

## Bloque `4pVzSc38tvvpzppyb9kVO4dgWEj4KV_d`

ParDo
GroupByKey
Combine
CoGroupByKey

### Estado visible: ParDo

ParDo

A general-purpose parallel processing transform that applies a user-defined function (UDF) to each element in a PCollection, producing zero, one, or more output elements. Ideal for data cleansing (e.g., filtering invalid records, parsing complex fields, type conversion) or enrichment (e.g., adding calculated fields or looking up values from a side input).

GroupByKey
Combine
CoGroupByKey

### Estado visible: GroupByKey

ParDo
GroupByKey

Groups elements in a key-value PCollection by their key. Essential for preparing data for aggregation by bringing all related records together on a single worker or set of workers.

Combine
CoGroupByKey

### Estado visible: Combine

ParDo
GroupByKey
Combine

Aggregates values within PCollections. Used after GroupByKey (as Combine.PerKey) to compute sums, averages, counts, or other custom aggregations for each group, or globally (as Combine.Globally) across an entire PCollection.

CoGroupByKey

### Estado visible: CoGroupByKey

ParDo
GroupByKey
Combine
CoGroupByKey

Performs a multi-input join, grouping elements from two or more key-value PCollections by their common keys. This transform is crucial for complex data integration scenarios where you need to combine related data from multiple disparate sources.

## Bloque `cmd8mwuuv053r347e284ptysl`

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `e6cf56660bbc7f1e` | Provenance: `visible_rise_state_not_full_coverage`

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

## Bloque `3fkZn-K_4ClQ--FDKfE-hVF9ssRkXv2E`

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

## Bloque `mI8jovR5-I_z4lzXZdOh1GapJw6_8MEd`

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `4f5b17673108450b` | Provenance: `visible_rise_state_not_full_coverage`

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

## Bloque `YAT2hT-3WRfvmEsN_ZLlnf33pFupG8aN`

Transforms with Serverless for Apache Spark

## Bloque `RD51N9xCJkmWtitZtFUsU08bvzr3GVxE`

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

## Bloque `qnjWOfVdPmj3DYpAoPIzYAOc17gWLmYJ`

Data Cleansing
Data Enrichment and Joins

### Estado visible: Data Cleansing

Data Cleansing

filter - to remove rows not meeting criteria

dropDuplicates - to eliminate duplicate rows

withColumn - to add or modify columns, often for type casting or derived fields

na.fill - to handle missing values

Data Enrichment and Joins

### Estado visible: Data Enrichment and Joins

Data Cleansing
Data Enrichment and Joins

Data enrichment is often done via join operations between DataFrames, and aggregations use groupBy combined with aggregate functions (sum, avg, count, etc.).

## Bloque `KqVbZ9yWgfSj4KsEpvgcwTdhEsPvfVN4`

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `30403841ebf7be79` | Provenance: `visible_rise_state_not_full_coverage`

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

## Bloque `cmf7et0jp003n07bq0c0w0kxu`

Decision making with a holistic view

## Bloque `cmf7esrdu01xs07jgc2mohej7`

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

## Bloque `cmf7esrdu01xu07jg96abfi39`

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 0

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `d2f89bb4e123c3d3` | Provenance: `visible_rise_state_not_full_coverage`

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 1

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 2

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 3

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

## Bloque `cmf7esrdu01xv07jg6qtzao4r`

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `cfdef8ce93c9d183` | Provenance: `visible_rise_state_not_full_coverage`

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

## Bloque `cmf7esrdu01xx07jg4bcs993v`

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Unified Entity Profiles

Unified Entity Profiles

Think about pulling together customer data from sales, website activity, and support interactions. Joins help you build a comprehensive profile (a "360-degree view") of that customer, product, or supplier.

This enables deeper analytics, segmentation, and personalized initiatives, all updated through batch processes.

Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Performance and Trend Analysis

Unified Entity Profiles
Performance and Trend Analysis

To understand how your business is doing, you'd aggregate operational metrics like sales volumes or service requests by dimensions such as product categories, regions, or time periods.

Then, you'd join this with other data, like cost information or market trends, to generate periodic performance reports, identify long-term trends, and calculate profitability.

Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Resource and Supply Chain Optimization

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `cb074c9cfa14d29c` | Provenance: `visible_rise_state_not_full_coverage`

Imagine bringing together current inventory levels, historical demand patterns, and supplier data.

Joins and aggregations help you forecast future needs, optimize inventory management, and boost overall supply chain efficiency through powerful batch-driven analytical models.

Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Financial Consolidation and Reconciliation

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation

For accurate month-end closing and auditing, you'll need to combine diverse financial records from various payment systems, point-of-sale terminals, and general ledgers.

Batch processing, with its robust join capabilities, is perfect for this kind of comprehensive financial consolidation.

Historical Pattern and Anomaly Detection

### Estado visible: Historical Pattern and Anomaly Detection

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

By joining historical transactional data with known fraud patterns or external intelligence, you can identify anomalies or potential fraud within your batch analysis.

This provides valuable insights for your investigative teams to follow up on.

## Bloque `cmf7esrdu01xy07jgh5oycbfc`

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

## Bloque `cmf7esrdu01xz07jgcauj51j2`

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `c18fe862a65a311a` | Provenance: `visible_rise_state_not_full_coverage`

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

## Bloque `cmf7esrdu01y007jg4cip5rji`

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

## Bloque `cmf7esrdu01y107jg9iv42cjd`

*(sin texto visible)*

## Bloque `cmg7az5kt00n607cygym5c5zg`

Transcript

### Estado visible: Transcript

Transcript

Apache Beam is built to handle large amounts of data, but what happens when you need to group data together or even work with multiple data sets? Let's go over a few different ways that you can join data in Beam.

To get things started, let's look at a simple example: grouping data on a specific key. We'll use some data from an e-commerce website that shows which items a user viewed. Each row in this PCollection represents a user viewing a specific item from the store. The first column shows the ID of the user, and the second column shows a unique ID of the item that they viewed.

If you're just looking for a count of items, you don't need to do anything fancy. Using Beam's count aggregation does exactly what it sounds like and counts the number of elements. Of course, you'll probably also want to look at each user independently, so you can count per key to get the number of items each user looked at.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0898bfec15133ad3` | Provenance: `visible_rise_state_not_full_coverage`

While that's fine for getting the number of elements, you might also want the actual elements themselves. That could give you an idea for what types of item each user was most interested in, so you could give personalized recommendations. For that, you'll want to use GroupByKey. GroupByKey is a Beam transform that will take a PCollection and group all of the values for each key. With the key of user ID, GroupByKey gives us a list of all the items that each user viewed. So now we can use this information to do further processing in Beam or another system to generate recommendations. After all, it's pretty easy to see that user 1 is into cameras.

Grouping by key inside of a single PCollection is simple enough, but what happens when you join that collection with even more data?

Let's take a look at another set of example data. Now we're looking at a PCollection of users and the physical stores they've bought things from. Just like before, we have our user ID as the first column and the store ID as the second column. However, the store ID doesn't give us much information to work off of, does it? That's because the store information is stored somewhere else. This pattern is sometimes called relational data, where the ID is used as a reference to another collection or table where the other data is stored. Here, we're storing some additional information for the store, like the ID number for the point of sale system and the address of the store.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `b2c3ea31dd976ded` | Provenance: `visible_rise_state_not_full_coverage`

In order to get the data joined together efficiently, you can consider how much data you're looking to join with your primary data. We know that we'll have lots of items in the first collection, which grows each time a purchase happens. But our store information won't change nearly as often. In fact, the store data can probably fit into memory, which means Beam can efficiently hold onto our stored data as a side input. This is similar to a broadcast join in other systems. Remember that Beam is designed to handle distributed and large data processing, so using a side input keeps the data in memory on the workers and avoids needing to do a shuffle operation on the data. Joining our user order data with our store side input gives us the user ID combined with the store information we need. Now we can hand this off for further processing.

But what would we do if we wanted to join with the order information as well? If our orders data set is too large and won't fit into memory, a side input won't work. For that, we'll need to join larger sets of data.

There are actually a few different ways Beam allows for making joins, but we recommend using schemas whenever possible. Schemas provide a type system for Beam records that are independent of any specific programming language type. In our example data, we can use the order ID as our key. In Java, our schema for the purchase data might look like this, where we have different fields for our collections, including the user's ID and the order ID. We can combine that with a schema for orders, which will also include the order ID as well as the products they purchased. Joining these together using order ID as the key will return rows that contain all the information from each collection, which is perfect for further processing.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `69071f0ae3044131` | Provenance: `visible_rise_state_not_full_coverage`

We'll have a link in the description for more information about schemas and how to use them. If you're not able to use schemas, you can use CoGroupByKey. The data is aggregated by shared keys across multiple collections. However, the syntax can be more verbose, especially when you're working with complex data structures, so it's definitely recommended to try and use schemas when possible.

So far, we've been looking at examples for joining together bounded sets of data for batch processing. But you can still join batch and streaming data together using most of the same logic. If you're working with streaming data, like our previous physical store example, and you need to join with a small set of data, like the store locations, you can still use side inputs. You can use a global window for your side input and join it with your windowed streaming data. The side input's global window will be projected onto the streaming data windows.

Even if the side input sometimes changes, like when a new store is added, there's a pattern for dealing with a slowly updating side input. I'll put a link that has some more details in the description, but it's essentially just an additional step to update the side input. Since the data is stored in memory, it's most efficient to only update this when you need to, which will depend on what type of data you're storing. If you're joining your streaming data with something larger than a side input and it updates regularly, then you're looking at joining two sets of streaming data. In that case, you'll need to consider how your data is being windowed.

## Bloque `cmf7esrdu01y207jgeia0a7q0`

Using job builder UI and Dataflow templates

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `bb4f5aadd5ed87d0` | Provenance: `visible_rise_state_not_full_coverage`

You can implement joins and aggregations in Dataflow using the job builder by referencing a pre-built or custom template and defining its parameters. This method allows you to construct complex pipelines without writing explicit code.

The job builder UI in the Google Cloud console provides a form-based UI where you can quickly define your Dataflow job.  To perform transformations, you use a Google-provided template that encapsulates the necessary Apache Beam logic.

For example, to join two datasets from Cloud Storage, you would use a template like Join_two_files_and_write_to_BigQuery. In the YAML file, you would then specify the parameters for this template, such as:

inputFile1 and inputFile2: The Cloud Storage paths to your source files.

joinKey1 and joinKey2: The column headers to use as the join key from each file.

outputTable: The destination BigQuery table.

Similarly, for aggregations, you would use a template designed for that purpose and configure its specific parameters through the job builder UI.  This approach encapsulates underlying Beam transforms like CoGroupByKey (for joins) or GroupByKey and Combine (for aggregations) within the template, allowing you to focus on the pipeline's logic rather than its code implementation.

To learn more about using the job builder UI, see the official documentation
(opens in a new tab)
.

For details on available templates and how to use them, refer to the Dataflow templates documentation
(opens in a new tab)
.

## Bloque `cmf7esrdu01y307jg3a9q33qz`

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `27d25a29a22c7e1e` | Provenance: `visible_rise_state_not_full_coverage`

You write the logic for joins and aggregations directly in your Python script. This gives you fine-grained control over the data transformations.

Joins: The Spark DataFrame API supports a wide range of join types, including inner, outer, left_outer, right_outer, full_outer, semi, and anti. You can execute these joins using either DataFrame methods (e.g., df1.join(df2, on="key", how="inner")) or by writing standard SQL queries against temporary views.

Aggregations: Spark SQL provides standard aggregate functions like COUNT, SUM, AVG, MIN, and MAX. For more complex analytical needs, you can use advanced window functions such as ROW_NUMBER, LEAD, LAG, and RANK to perform calculations across a set of rows related to the current row.

This code-centric approach allows for highly customized and optimized transformations directly within your batch pipeline.

For the latest information on join strategies and performance tuning, see the Apache Spark official documentation
(opens in a new tab)
.

To get more familiar with using Spark with Python, refer to the official PySpark Quick Start guide
(opens in a new tab)
.

## Bloque `cmf7esr3d003r07d88w7y64fa`

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

## Bloque `TKBDZn3EVfif37Xmon9CPNA_QhhPsAfX`

### [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `513ad9c362c59f21` | Provenance: `visible_rise_state_not_full_coverage`

*(sin texto visible)*

## Bloque `cmfpxqe0h002a07d6e61k3scn`

Review

## Bloque `cmfpxu7og011f07ii3wg72lsj`

A pipeline reads raw transaction logs that only contain a product_id. To make the data useful for analysis, the pipeline must join this data with a separate "product" database to add the product's name, category, and price.

What is this transformation principle called?

Data aggregation

Data cleansing

Data enrichment

SUBMIT

Incorrect

Data Enrichment is the principle of combining a primary dataset with contextual data from other sources (like joining with a product database) to make it more useful.

Data Aggregation involves summarizing data (e.g., calculating a SUM or COUNT), not adding new contextual columns from another source.

Data Cleansing involves fixing or removing incorrect or malformed data, not adding new information.

TAKE AGAIN

Imagen visible: `images/aee89cbce4ab4c6b.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 06. Dataflow and Serverless for Apache Spark (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796

### [page] Design and build batch data pipelines - Dataflow and Serverless for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `405052c90a6ca427` | Provenance: `extracted_page`

# Design and build batch data pipelines - Dataflow and Serverless for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `b3fc87a40a846d97` | Provenance: `recovered_local_resource`

## Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark

Dataflow

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

Transcript

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

PCollections (Parallel Collections)
PTransforms
Pipeline

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

Distributed processing for batch pipelines

Scalability

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `bdee7817175928f1` | Provenance: `recovered_local_resource`

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

Job builder UI and Dataflow templates

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6a457434d91f533e` | Provenance: `recovered_local_resource`

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

Click each flashcard to learn more.

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

How the pipeline flows

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `fbae067a5c1b98de` | Provenance: `recovered_local_resource`

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

Click the play button to watch the video.

Transcript

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

Apache Spark applications

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

Click each button to expand the 4 items and learn more.

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Key design principles for Serverless for Apache Spark

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ae0d0cdd5a0c5377` | Provenance: `recovered_local_resource`

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

Modularity and reusable pipeline design

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `72b32d2eab53d784` | Provenance: `recovered_local_resource`

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

Design in practice

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

Click each flashcard to learn how pipeline design principles apply.

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f35998979aad1cfb` | Provenance: `recovered_local_resource`

Choose the "right" data processing engine

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

12:18
1x
Transcript

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

Next up: Hands on practice

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `38bcdd52c824625f` | Provenance: `recovered_local_resource`

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Dataflow and Serverless for Apache Spark

Dataflow

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

Transcript

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

PCollections (Parallel Collections)
PTransforms
Pipeline

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

Distributed processing for batch pipelines

Scalability

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6cfdc1b12f03a6a2` | Provenance: `recovered_local_resource`

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `b620e2ccfcbd8ca5` | Provenance: `recovered_local_resource`

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

Job builder UI and Dataflow templates

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

Click each flashcard to learn more.

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `26e34315188719b3` | Provenance: `recovered_local_resource`

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

How the pipeline flows

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

Click the play button to watch the video.

Transcript

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

Apache Spark applications

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ee819b9a09482a35` | Provenance: `recovered_local_resource`

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

Click each button to expand the 4 items and learn more.

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Key design principles for Serverless for Apache Spark

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f5e372875df53caf` | Provenance: `recovered_local_resource`

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

Modularity and reusable pipeline design

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

Design in practice

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

Click each flashcard to learn how pipeline design principles apply.

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `9b90573d784b6820` | Provenance: `recovered_local_resource`

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

Choose the "right" data processing engine

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

0:00
1x
Transcript

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

### [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `d9bffb2a579cfdb4` | Provenance: `recovered_local_resource`

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

Next up: Hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f813b0f6e84b9b7d` | Provenance: `visible_rise_state_not_full_coverage`

# Dataflow and Serverless for Apache Spark

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
Identificador Rise: `DrgIX5PxNQV2QVNlgXxmQIxYcpUOLmcH`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7e5ufc01lr07i1063g4hpc`

Dataflow

## Bloque `cmf7e5ufc01ls07i19le3edt9`

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

## Bloque `cmf7e5ufc01lt07i18y9f5hi2`

*(sin texto visible)*

## Bloque `cmg7aiw4h00n907f0cdge2hc4`

Transcript

### Estado visible: Transcript

Transcript

Beam is designed to allow folks the freedom to compose highly expressive batch or streaming pipelines with the language of their choice and to run those pipelines on a number of different runners. Supported languages include Java, Python, Go, and SQL. And you can also choose the runner, which is where the pipeline will actually be executed. For these videos, we'll be using Google Cloud Dataflow as our example runner. The flexibility of Beam goes beyond programming languages. It also covers lots of use cases. You can set up pipelines to deal with everything from simple transportation, which mainly involves ingestion and simple transformations, all the way to creating a continuous intelligence solution.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `58d319ded59acb69` | Provenance: `visible_rise_state_not_full_coverage`

As you can probably see, portability and scale are key parts of Apache Beam. So let's look deeper into how Beam works by going over pipelines and a few key concepts. Pipelines are basically the description of how you'll be working with data. Pipelines are essentially made up of one or more data sources, a collection of transformations, and then one or more places for the data to end up. This pipeline also represents a directed, acyclic graph.

Let's talk about some of the core primitives that make up a pipeline. A PCollection is an immutable, unordered collection of values. And it can contain a bounded or unbounded number of elements. Beam uses PCollection objects as inputs and outputs, operating on them with transforms. A PTransform is an operation in a pipeline. These transforms are basically functions applied to each element of one or more input PCollections. Depending on the runner, multiple workers that cause a cluster may execute the code in parallel. Ultimately, the transform produces one or more output PCollections after the function is applied. Since PTransforms input and output PCollections, you can chain them together to make a pipeline.

And then there's the pipeline itself. The pipeline object helps describe the relationship between PCollections and PTransforms. Since it can support one or more inputs and outputs, you can even chain together pipelines to support whatever kind of business logic you might need.

## Bloque `cmf7e5ufc01lu07i1fkia8smp`

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `c9d868369b78738c` | Provenance: `visible_rise_state_not_full_coverage`

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

## Bloque `cmf7e5ufc01lv07i1huow3eot`

PCollections (Parallel Collections)
PTransforms
Pipeline

### Estado visible: PCollections (Parallel Collections)

PCollections (Parallel Collections)

These represent distributed datasets that your pipeline operates on. A PCollection is an immutable, distributed collection of elements, basically the initial large dataset before any distribution or processing begins is the "collection."

In batch pipelines, you primarily deal with bounded PCollections, meaning the data has a fixed size and is available in its entirety before processing begins.

Designing involves understanding how your input data will be represented as a PCollection and how intermediate and output data will flow through them.

PTransforms
Pipeline

### Estado visible: PTransforms

PCollections (Parallel Collections)
PTransforms

These are the operations that process or transform data within PCollections. They are the building blocks of your pipeline's logic.

Pipeline design involves selecting and composing the right transforms to achieve your desired data transformations

Pipeline

### Estado visible: Pipeline

PCollections (Parallel Collections)
PTransforms
Pipeline

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3e90c67fca5cc233` | Provenance: `visible_rise_state_not_full_coverage`

This represents the entire workflow, from data ingestion to output.

Designing the pipeline means defining the sequence of transforms that will be applied to your PCollections to achieve the desired end result.

## Bloque `cmf7e5ufc01lw07i10p8sax0v`

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

## Bloque `cmf7e5ufc01lx07i180x78nta`

Distributed processing for batch pipelines

Scalability

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

## Bloque `cmf7e5ufc01ly07i13tac1i1n`

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3bf1b3ed26f29160` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7e5ufc01lz07i1e9e0b8jt`

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

## Bloque `cmf7e5ufc01m007i1hpz64q02`

Job builder UI and Dataflow templates

## Bloque `cmf7e5ufc01m107i169xecjdx`

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

## Bloque `cmf7e5ufc01m207i1d4fr7fbn`

Click each flashcard to learn more.

## Bloque `cmf7e5u5f002z07f8d6bo5sua`

Click to flip

Job builder UI

Click to flip

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `17fc11dec425cb18` | Provenance: `visible_rise_state_not_full_coverage`

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 0

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 1

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7f097edc070b458e` | Provenance: `visible_rise_state_not_full_coverage`

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 2

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 3

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `01a25e90c612448a` | Provenance: `visible_rise_state_not_full_coverage`

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 4

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 5

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `bc4370d19ad561dd` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7g1vgv004k07bq0x28b4f3`

How the pipeline flows

## Bloque `cmf7fpe70022k07jgat5cfdgo`

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

## Bloque `cmf7fpe70022l07jg5lwn756b`

Click the play button to watch the video.

## Bloque `cmf7fpe70022m07jgciuehdo6`

*(sin texto visible)*

## Bloque `cmg7at2k8001k07efhllafsh7`

Transcript

### Estado visible: Transcript

Transcript

Here's what the pipeline looks like. The first thing we'll do is read from a text file that contains the entire copy of "King Lear." After that, we'll use transforms to split each line into individual words, count the instances of each word, and output the results. Each PTransform takes a PCollection as input and sends one out as output so we can chain together the transforms.

So first things first. We can check out the input file. This is just a short snippet, but the entire book is included in the text file we'll be using. Of course, there's lots of words in this book. So let's get started counting them.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `707dd83e45796641` | Provenance: `visible_rise_state_not_full_coverage`

In this example, we're using Python. So the first step is to install the Apache Beam files we need. After that, we can run the word count example and specify the input and output files. Since we're not specifying a runner, the default is to use the direct runner, which runs the pipeline right on your machine. If you're just getting started or looking to debug, the direct runner is likely how you'll want to run your pipelines. After all, Beam is designed so you can run the same pipeline code on different runners.

Your local environment might be fine for "King Lear," but what if your batch data job was counting all of the words for an entire library's worth of books? In that case, we can just provide a few more options to the code and use Google Cloud Dataflow as the runner instead. The input file comes from a publicly-accessible Cloud Storage file, while the output will be a Cloud Storage bucket that I created earlier. We're also specifying to use the Dataflow runner and some other details, like which Google Cloud project this runs on. Once we run this command, the job will be created and Dataflow and start processing.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `e4095f07d13118d5` | Provenance: `visible_rise_state_not_full_coverage`

Let's take a closer look at the code. The core part of the code happens here, after the pipeline has been set up with these options that we provided. This first part of the pipeline reads the text from the input file and creates a PCollection of each line from the file. From here, we use read transform from the line's PCollection. The first transform to split the line into separate words, one transform to turn each word into a single kind of one, and another transform to group and sum all of the words and counts. The pipe operator for Beam and Python is short for applying a transformation to a collection. So with this short block of code, we're able to chain the PTransforms together by using the output PCollection of the previous transform as the input. ParDo is a transformation that takes each element from the input PCollection and performs a function on it. In this case, we have a custom regex that simply looks for groups of non-white space characters and splits each line of text into words. The final transform formats the text using a custom function and finally outputs it to the bucket. This is a fairly straightforward pipeline, so these few transforms are all we need.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7ee6fda5e1d73574` | Provenance: `visible_rise_state_not_full_coverage`

While this is running, let's take a look at Dataflow in the Cloud Console. You can see the status of the job in each step of the pipeline. The name for each transform step comes from the code. You can also click on each step to see more details. Over time, the interface will update, and pretty soon, the pipeline will be complete. Beam is designed to run pipelines with parallel processing. So if you're working on a large batch or a streaming data job, the pipeline still looks the same. Thankfully, Google Cloud and Dataflow will handle all the infrastructure details for us. So with just that short bit of code, we've been able to get a count of all the words.

Now, if we take a look at the output file, we can see the count of all the words in "King Lear." However, you might notice that there are two separate counts for the word "king." That's because we didn't take capitalization to account when grouping. The easiest way to fix that would be to add another PTransform. After we split the sentence up into words, we could simply lowercase all the words and then pass that PCollection over to the group and sum transformation.

## Bloque `cmf7fpe35004e07bqbg813s1q`

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

## Bloque `5iSq5tY576VswFQYwqc3Y48G_tkZNtCx`

Apache Spark applications

## Bloque `cmdfgvmti00ak07g4gq95bcdk`

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `9b05f26ad3b155f9` | Provenance: `visible_rise_state_not_full_coverage`

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

## Bloque `OgMV02BwN5j3XUmt2YgfGZcmNLT47vya`

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

## Bloque `cmd7v0agb000307gfbgwoghql`

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

## Bloque `UGFl4bm5Bgh5HAHYLsyHF2IJFFv8R6RB`

Click each button to expand the 4 items and learn more.

## Bloque `njRcInP7L_Xerr3ep2rbIbBkCoxI1-JP`

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

### Estado visible: Core Abstractions

Core Abstractions

DataFrames
(opens in a new tab)
: Structured data organized into named columns, similar to database tables. DataFrames simplify data manipulation with rich APIs and are highly optimized by Spark for faster job execution.

Datasets
(opens in a new tab)
: An advanced abstraction, primarily for Java and Scala, combining DataFrame's structured benefits with type-safety for enhanced error prevention.

Transformations and Actions
Execution Model
Spark SQL

### Estado visible: Transformations and Actions

Core Abstractions
Transformations and Actions

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `785cf5e1a34b6f7d` | Provenance: `visible_rise_state_not_full_coverage`

Transformations: Operations that create a new Spark abstraction (DataFrame, or Dataset) from an existing one. Transformations are lazy, meaning they are not executed until an action is called. Examples include map, filter, groupBy, union, join, select, where, withColumn.

Actions: Operations that trigger the execution of the transformations and return a result to the driver program or write data to external storage. Examples include count, collect, show, write.

Execution Model
Spark SQL

### Estado visible: Execution Model

Core Abstractions
Transformations and Actions
Execution Model

Driver Program: The process that runs the main() function and creates the SparkContext. It coordinates distributed operations on the cluster.

Executors: Worker processes that run tasks and store data.

Tasks: Individual units of work performed by executors on partitions of data.

Stages: A physical execution plan broken into sets of tasks that can run in parallel. A shuffle operation typically marks the boundary between stages.

Spark SQL

### Estado visible: Spark SQL

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Spark SQL
(opens in a new tab)
 is a module for working with structured data using SQL queries, offering high performance and deep integration with Spark DataFrames.

This is crucial for complex data transformations that can be expressed in a SQL-like syntax.

## Bloque `gxYiNEygOjYv4SQmHPudK1zVFUSKKaK3`

Key design principles for Serverless for Apache Spark

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

## Bloque `V8EXhsol3ZMN78Kx6AqubCQI3v7uO-YO`

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ce4b64a61fabc6f6` | Provenance: `visible_rise_state_not_full_coverage`

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

## Bloque `l2ZuzPuo0FaVrkjvXPVLCX7zjMveD25P`

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

## Bloque `gs3Iqy4PJaKRZWFBnFQIvT1-UMRKm1AN`

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

## Bloque `LuwMgnpi09akM1II4ovbk2ztP4fOayyQ`

Modularity and reusable pipeline design

## Bloque `6IoU35Rbtm5LxlbQ_xlCdQ2JabYJCX3S`

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `d0e40aae1d4ec500` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmd7z01yu009o07fnbjlh9r5n`

Click each tab to learn more.

## Bloque `cmd7z01yu009p07fn5zhxfzda`

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

### Estado visible: PARAMETERIZED SPARK APPLICATIONS

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

A powerful way to make your Spark applications reusable is to make them parameterized. This means your Spark job accepts input values (parameters) that define how it should run for a specific use case, rather than having these values hardcoded.

For example, a single sales processing pipeline could take parameters like input_date, output_table_name, or region_filter, allowing it to be used for daily, weekly, or regional sales reports without code changes.

You pass these parameters when you submit the job to Serverless for Apache Spark.

### Estado visible: MODULAR SPARK APPLICATIONS

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ea72b729e5aaad1a` | Provenance: `visible_rise_state_not_full_coverage`

Think of breaking down a large Spark application into smaller, self-contained units. Instead of one massive script, you can create separate functions or modules for specific transformations (e.g., data cleansing, aggregation, joining).

This makes your code easier to read, test, and debug. When a part of your logic needs to change, you only modify that specific module, minimizing the risk to the entire pipeline.

## Bloque `cmd7wajqv04cx347eh3mjrt0o`

Design in practice

## Bloque `cmd7wafz904ce347e75n105j0`

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

## Bloque `DeJFTNuCkww97WVHtQEfacFzVjAOR2A5`

Click each flashcard to learn how pipeline design principles apply.

## Bloque `oN-7huUwZMkwjIoYoFA4dfzkoLbCBkxm`

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 0

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6f8cfd6f3ef5abeb` | Provenance: `visible_rise_state_not_full_coverage`

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 1

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 2

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 3

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `552d39ebce660361` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 4

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 5

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

## Bloque `cmf7eh3ty003307d2d86k35sq`

Choose the "right" data processing engine

## Bloque `cmf7egt5v01nw07i1b24f9xg1`

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `dbec1c2f0caf38fe` | Provenance: `visible_rise_state_not_full_coverage`

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

## Bloque `cmf7egt5v01ny07i1f4e25wtb`

12:18
1x

## Bloque `cmf7egt5v01nz07i17h6768lj`

Transcript

### Estado visible: Transcript

Transcript

Welcome to the Deep Dive today. We're plunging into a decision many of you may be grappling with, challenges like our friends at Cymbal Superstore are facing. Oh yeah, a common one: choosing the right tool for your batch data pipelines. We're talking about this friendly but still pretty competitive battle between Google Cloud Dataflow and Serverless for Apache Spark. Both serverless, both powerful, but yeah, really different philosophies under the hood. Exactly. So making the best choice really depends on your specific context, doesn't it? Totally. Our mission today is to give you the insights, the key points you need to navigate this choice with hopefully a bit more confidence. Let's do it.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `a3aa90ee6219f1ac` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so let's unpack this a bit. Imagine you're running the data show for a big digital Superstore: mountains of data, right? Transactions, inventory, customer clicks, all that stuff. Yep, standard stuff but massive scale, and you need to process it efficiently, reliably. How do you pick the engine? I kind of think of it like choosing between two, you know, high-performance cars. Okay, I like the analogy. One is Dataflow. That's like the sleek, custom-built EV engineered from scratch for efficiency, handles different roads, batch, and stream, purpose-built. The other, Serverless Spark. That's your powerful, familiar sports car. You know how it drives, but it's got all this cutting-edge self-driving techno. Nimble, fast, but you don't have to manage the engine yourself anymore. Nice. So, familiar power, but automated. I get it.

So, let's kick off with Dataflow, powered by Apache Beam. If you're building something totally new, cloud-native pipelines, this often feels like the architect's choice. Yeah, it has that design-for-the-cloud feel. Its real core strength, I think, is that unified programming model. Handles both batch and streaming data with the same code, more or less, which is a pretty big deal conceptually.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `8acf7e0165bc9038` | Provenance: `visible_rise_state_not_full_coverage`

So for engineers, maybe at Cymbal, you define these portable pipelines, these transformation DAGs, basically a map of your data steps. No loops, just dependencies. Focus on the what – the logic. Yes, exactly. Purely the logic. And Dataflow handles all the, well, the grunt work: dynamic work rebalancing, auto-scaling, spinning up resources, tearing them down. Yeah, the operational overhead is really minimized. That's the promise. Makes it pretty ideal for complex ETL, intricate transformations, especially if you're thinking maybe down the line, "Hey, we need real-time streaming."

That's a key point. And the abstraction you mentioned with Dataflow and Beam, it's deep. You really are just saying what you want done, not how to configure the cluster for it. Precisely. The service figures out the how: scaling, parallelizing work across VMs, and it's designed for exactly-once processing by default, which is huge, right, for data integrity? Massive. Knowing every piece of data gets processed just once. No duplicates, no loss. That's critical for anything financial or even just accurate customer profiles. Super important.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `4dd71ad31c004577` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so that's Dataflow. Now, let's switch gears, Serverless for Apache Spark. Right, the upgraded sports car? Yeah, this is your go-to if your team basically breathes Spark, if you've got that expertise in-house already. Absolutely. Less ramp-up time. It gives you a managed environment for your native Apache Spark apps. All the APIs you know—Spark SQL, DataFrames—they just work. So for a place like Cymbal, if they already have Spark or maybe even Hadoop workloads, it's a smooth migration path to Google Cloud. Lift and shift becomes much more realistic. Yeah, much less friction. And it's obviously a powerhouse for data science, machine learning. Spark's libraries are just so rich there. That's true. Now, it still manages the clusters on demand, serverless-style, but you do get access to the Spark UI for digging deeper, which a lot of Spark devs really appreciate, right? That familiar view into the job's execution. Even without managing the cluster itself, you get the best of both worlds. Kind of the Spark experience, yeah, minus the cluster management headaches. Exactly.

And, you know, connecting this to the bigger picture: Serverless Spark on Google Cloud really came about to solve that specific problem. How do we run Spark batch jobs without messing with clusters, right? Without needing a dedicated platform team just for Spark infra. It scales automatically, charges you only when it's running. For companies with big investments in Spark or Hadoop skills, this is, well, it's a game changer. Makes that lift and shift of existing notebooks, existing jobs, actually feasible. Speeds up cloud adoption for sure.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3d1b7aa14b0daf42` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so we have these two powerful options. When it comes down to making your choice or helping our hypothetical Cymbal Superstore decide, what are like the core decision points? Good question. It boils down to a few key things, I think. First up, feels like it has to be existing expertise. Does your team already know Spark inside and out? If yes, Serverless Spark is almost a no-brainer, offers that seamless transition. But if you're starting fresh or want that abstraction, then Dataflow might be more appealing. Baggage, maybe.

Second point, data transformation complexity and future ambition, right? How complex are your pipelines? Are you looking at real-time down the road? For those really intricate flows, maybe mixing batch and stream eventually, greenfield projects, Dataflow often feels a cleaner, more robust path. It's designed for that unified future. Yeah, it feels more forward-looking if streaming is definitely on the cards.

And third, kind of related: workload migration versus new builds. Are you just moving existing Spark jobs or building totally new stuff from scratch in the cloud? Big difference in mindset and tooling choice there. Definitely.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7df6cb9110ef9307` | Provenance: `visible_rise_state_not_full_coverage`

This brings up an interesting point, though. Something we hear a lot: How portable is Apache Beam really compared to Spark? The portability question, good one, because, you know, Beam is open source. Theoretically, you can run those pipelines on Spark, on Flink, whatever, right? Different runners. But in practice, what people often find is that the other Beam runners, they might be less mature, maybe less performant than just running Spark natively or Flink natively. The promise of "write once, run anywhere" has some caveats. It often does. Yeah, whereas Spark code itself, because it's so widely adopted, the APIs are consistent.

It often offers a more practical kind of portability across different clouds or environments. People know Spark. That makes sense. And the developer experience, some find Beam a bit different. Yeah, quirky is a word I've heard. Some developers just really prefer Spark's DataFrame API. Find it more intuitive than the Beam model, even though Beam is very powerful. Okay, that's a really significant distinction: conceptual portability via Beam versus maybe more practical, ecosystem-driven portability with Spark. Hmm.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `8f0f206b6c29ed79` | Provenance: `visible_rise_state_not_full_coverage`

But let's talk speed. Raw performance. Always a fun topic, because we saw this experiment, right? Where Serverless Spark absolutely smoked Dataflow on a specific batch task, like three times faster. Yeah, that was an interesting one. 100 gigs of ASCII data. Serverless Spark finished in about what, 12 and a half minutes, and Dataflow took around 36 minutes. Wow. But big caveats here, that was using Dataflow's Python SDK. Performance could be very different with Java or especially with optimized Flex templates. Okay? So, Python SDK might not be Dataflow's fastest gear potentially not for that specific type of job. Plus, that Dataflow job had worker limits imposed in the test. So, you know, while it's an impressive result for Serverless Spark in that specific scenario, it's not like a universal guarantee. Don't just assume Spark is always 3x faster. Exactly. But it does highlight that for certain large-scale batch jobs, Spark's engine can be incredibly efficient. That 3x number, even with caveats, it really makes you think about the underlying optimizations.

But okay, speed is one thing for batch. What about when data doesn't wait, the real-time game? Who wins there? Oh, that's much clearer. Dataflow takes the crown for streaming analytics. No contest, really, designed for it from the start. Absolutely. Built ground up for unified stream and batch, it excels at handling those fluctuating volumes of real-time data, super low latency. And Serverless Spark, it's batch only currently anyway, and it has that 24-hour job duration limit. So, if your future involves real-time data, continuous analytics, maybe ML on streams, Dataflow's the path. End of story, pretty much.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `899be18baa83241e` | Provenance: `visible_rise_state_not_full_coverage`

Yeah. Okay. So you've got these jobs running, batch or stream. How do you keep tabs on them? Monitoring, debugging? That's crucial. Super crucial. And here, Dataflow offers a really robust, very visual monitoring interface right in the Google Cloud console: graphical pipelines, progress tracking. Yep. All that detailed metrics.

Makes it much easier to spot bottlenecks, figure out what's going wrong if something does. And Serverless Spark, how's the monitoring story there? Well, you get logs, of course. Driver logs, executor logs are all in Cloud Logging, but it doesn't currently have that same kind of direct, consolidated monitoring dashboard like Dataflow provides. No single pane of glass. I'm the same way. And getting to the actual Spark UI isn't always as straightforward for some teams who really rely on that visual dashboard for quick troubleshooting. That could be a factor. Might slow down debugging a bit. It certainly can impact operational efficiency for some users. Yeah. Right.

Okay. Last big piece of the puzzle. Yeah. Cost. Always important for businesses like Cymbal. How do they stack up? Good news is both are priced per second with a one-minute minimum, which is great compared to, you know, provisioning servers on-prem for peak and paying for idle time. True. Serverless billing, exactly. Dataflow's pricing depends on vCPU, memory, disk usage, and also those data shuffle operations. Okay. Resource consumption, plus data movement. Serverless Spark uses something called Data Compute Units, DCUs. It's like a blended unit of CPU and memory, plus shuffle storage. So slightly different models.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7013df24bb1e5f71` | Provenance: `visible_rise_state_not_full_coverage`

Does more abstraction, like in Dataflow, generally mean higher cost? Not necessarily. It can sometimes. But both platforms get huge cost benefits from auto-scaling really effectively. And with Spark, you have the ability to really fine-tune Spark properties yourself. You can tweak the engine more. Yeah. And you can leverage things like preemptible VMs, those spot instances, which can give you like up to an 80% discount. That can drastically cut costs for fault-tolerant batch jobs. Wow, 80%. Okay, so it's not always simple. Sometimes the efficiency gains of the two options can make one surprisingly cheaper than the other, depending on the workload. Right? Need to factor in potential discounts and tuning capabilities too.

Okay, so wrapping this up. Yeah, what does this all mean for you, the listener, in your data engineering context? Yeah, the bottom line isn't really about one being better, it's about the best fit, right? Best fit for your needs, your team's skills, where you want to go in the future. So maybe we can summarize the ideal scenarios. Good idea. Okay, choose Dataflow if you're building brand new cloud-native pipelines, need that unified solution for both batch and streaming now or later, you really want minimal operational management, or your team is ready to embrace Apache Beam's whole Dataflow paradigm. The architect's dream for clean, new builds. Like you said. Exactly.

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ac70c33791178fa0` | Provenance: `visible_rise_state_not_full_coverage`

Now, choose Serverless for Apache Spark if you're migrating existing Spark or Hadoop workloads, your team has deep Spark expertise you want to leverage directly, your main focus is batch processing, maybe data science, ML where Spark's library is key, or maybe you just prefer that more hands-on feel with Spark, even serverlessly. Wanting access to those properties for tuning. Precisely. It's that seamless path if Spark is already your world, powerful, familiar processing.

So ultimately, both are delivering powerful serverless batch processing. Dataflow, Serverless Spark. The best choice for Cymbal Superstore, or for you, really comes down to looking carefully at your current setup, your team, and what your data really needs. Couldn't agree more. It's about context. Now that you have this deep dive in your toolkit, here's something to chew on. In this constantly changing world of cloud data, how much value do you put on practical, immediate portability across platforms versus aiming for that unified, highly abstracted programming model when you make your next big architectural decision? Something to think about.

## Bloque `cmf7egt5v01o007i19jpb7bct`

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

## Bloque `cmf7egt5v01o107i107yseql7`

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `44be7eb6b8805c55` | Provenance: `visible_rise_state_not_full_coverage`

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

## Bloque `cmf7egsr5003d07d85v6n0rzf`

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

## Bloque `i8niG_wpy6MjoMg0aL40WIBwS_msvzmD`

*(sin texto visible)*

## Bloque `cmfpznncl000s07g62vmi2ret`

Next up: Hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

Imagen visible: `images/7a751cfbc899cd1d.png`
Descripción:

Imagen visible: `images/1724397f75bd566e.jpg`
Descripción: alt=""

Imagen visible: `images/1c713b3140fb83e6.png`
Descripción:

Imagen visible: `images/065b17dc5513f969.png`
Descripción:

Imagen visible: `images/0c985b25d49155f2.jpg`
Descripción: alt=""

Imagen visible: `images/6c75d3c541909d58.png`
Descripción:

### [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6228e78cf39a3182` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 07. Module 2 Quiz: Design and transformations (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/53/quizzes/592797

### [page] Module 2 Quiz: Design and transformations
Source: https://www.skills.google/paths/16/course_templates/53/quizzes/592797
ID: `9cbb2c20234d2a7b` | Provenance: `extracted_page`

# Module 2 Quiz: Design and transformations

Origen: https://www.skills.google/paths/16/course_templates/53/quizzes/592797

# Module 2 Quiz: Design and transformations

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967479/quizzes/592797/start)

Previous

Next

## 08. Data connections and orchestration (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798

### [page] Design and build batch data pipelines - Data connections and orchestration | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `33b9f4e0a2330eec` | Provenance: `extracted_page`

# Design and build batch data pipelines - Data connections and orchestration | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `c2f8a1cfd3fc0a1d` | Provenance: `recovered_local_resource`

## Data connections and orchestration

Data connections and orchestration

I/O and connectors

At its core, every data pipeline performs I/O (Input/Output) operations.

Input (I): The pipeline reads raw data from a source.

Output (O): After processing, the pipeline writes the processed data to a sink.

But how does a processing engine like Dataflow or Serverless for Apache Spark know how to talk to hundreds of different data services? This is done through connectors. Connectors are a universal concept used across many Google Cloud services.

Connectors

Connectors are pre-built software components that act as translators or adapters. They contain all the necessary logic to handle the communication, authentication, and data formatting required to read from a specific source or write to a specific sink.

Using a connector means you don't have to write complex, low-level code; you just configure the connector and let it manage the I/O for you.

Connectors versus templates

It's easy to mix connectors and templates up, but they serve very different purposes. Think of an instant camera or the camera on a phone.

A connector is like the camera's lens. It's a single critical component that has a specific task.  But on its own, it's just a building block.

A template is like the entire camera.  You don't need to know how all the parts work, you just provide the required parameter or parameters and, like pressing the camera button, a completed data job is the result.

Check out this article on Simplified Dataflow Connectors with Managed I/O
(opens in a new tab)
, from an expert Google Cloud engineer.

Choose the best data sink

Knowing that you can easily connect to data, determining the right choice for a data sink depends on:

Your business use case and requirements.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `ab5aa2c43afb3206` | Provenance: `recovered_local_resource`

The volume of your data.

Your budget.

What you intend to do with the data after it lands.

Cloud SQL is an excellent sink for a batch pipeline when the final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server). The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
.

Cloud SQL logo

Cloud SQL

Cloud SQL is an excellent sink for a batch pipeline when

The final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server).

The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
connectors.

Using the Jdbc connector to write to Cloud SQL comes with important trade-offs:

Connection Management: A large number of parallel workers (Dataflow) or executors (Spark) can easily overwhelm a Cloud SQL instance's connection limit.

Write Throughput: Cloud SQL is a transactional database (OLTP). It is not designed for the massive, parallel write throughput that BigQuery is built for.

Cost: For storing large volumes of data for analytical purposes, Cloud SQL is generally more expensive per gigabyte than dedicated analytics databases or object storage.

For most large-scale batch processing workloads on Google Cloud, other services are often a more performant and cost-effective choice for a data sink.

BigQuery logo

BigQuery

BigQuery is Google's serverless, petabyte-scale data warehouse and is the recommended sink for most batch pipelines.

Optimized for Bulk Inserts: It's designed to load enormous datasets quickly.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `90061b7d708212bd` | Provenance: `recovered_local_resource`

Massive Scalability: It handles vast amounts of data and complex analytical queries with ease.

Cost-Effective: Its storage and pay-per-query pricing models are highly economical for analytical workloads.

Cloud Storage

Cloud Storage is the most common and versatile destination for the raw or intermediate output of a data pipeline.

Highly Scalable and Durable: It offers virtually unlimited, low-cost storage.

Flexible Formats: You can store data in optimized columnar formats like Parquet or Avro, which are perfect for subsequent loading into BigQuery or for ad-hoc analysis with tools like Serverless for Apache Spark.

Staging Area: It often acts as a landing zone before data is loaded into an analytical warehouse like BigQuery or a serving database like Cloud SQL.

Cloud Storage logo

Click each tab to learn more about when to use each service.

CLOUD SQL
BIGQUERY
CLOUD STORAGE

Use Cloud SQL if:

The output data set is small to moderate. Cloud SQL is optimized for transactional workloads (OLTP), not for ingesting massive, terabyte-scale batch outputs.

You need immediate, low-latency access. The data becomes instantly available for applications like a web backend, a CRM, or an operational dashboard that requires quick lookups and transactions.

Your data is structured and requires relational integrity. If you need to enforce schemas, foreign key constraints, and ACID compliance at the destination, Cloud SQL is the natural choice.

Your team is skilled in standard SQL. The data is immediately queryable using the familiar SQL dialects of PostgreSQL, MySQL, or SQL Server.

Some best practices

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `cb4e54540e6eddde` | Provenance: `recovered_local_resource`

It's common for your pipelines to interact with various data connections. But, failing to follow best practices risks data corruption, performance bottlenecks, increased processing costs, and pipeline failures, ultimately delaying critical business intelligence.

Efficiently handling data sources and sinks is crucial for maintaining pipeline performance, reliability, and cost-effectiveness. Below are a few key best practices.

Click each button to expand the 6 items and learn more.

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

High throughput data loading

Google Cloud services simplify the implementation of these best practices. For example,

Dataflow's IOs (Input/Output transforms like BigQueryIO, TextIO, AvroIO, ParquetIO) are highly optimized, automatically handling batching, parallelism, and schema consistency.

In Serverless for Apache Spark, high-performance native connectors for Cloud Storage and BigQuery (spark-bigquery-connector) leverage underlying optimizations.

Both platforms encourage partitioning at the sink (for example, writing data to partitioned BigQuery tables) to improve query performance. In addition error handling with Dead Letter Queues (DLQs) can be effectively implemented using Cloud Storage to isolate and manage erroneous records, ensuring continuous pipeline operation.

Orchestration

Orchestration can automatically make sure all your data processing tasks—ingesting data, transforming it, and sinking it — run in the correct order, at the correct time. This process involves defining a clear workflow where you can set the sequence of operations and establish dependencies between them.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `c629e88ab551941c` | Provenance: `recovered_local_resource`

For instance, you can specify that a data transformation task should only begin after the initial data ingestion has been successfully completed. This blueprint for your automated process ensures every step is executed precisely as planned.

Directed Acyclic Graph (DAG)

Defined and automated workflows are often built like a flowchart called a Directed Acyclic Graph (DAG). Check out the video below for more information on DAGs.

Click the play button to watch the video.

Transcript

Cloud Composer

Whether it's Dataflow templates or parameterized Spark applications run via Google Cloud Serverless for Apache Spark, Cloud Composer
(opens in a new tab)
 is the central control.

It manages execution.

It automatically tries again if something goes wrong.

It keeps a close eye on DAG and worker node progress.

Cloud Composer does this all working seamlessly with other Google Cloud services. This approach keeps things consistent and helps you and organizations, like Cymbal Superstore, build new data processes much faster.

Manual job to automated workflow

The path from a single manual job to a fully automated production pipeline is a fundamental pattern for both Serverless for Apache Spark and Dataflow. The process involves first verifying your logic with a manual run, and then using an orchestrator.

Cloud Composer is the service designed for this exact purpose.  It is a fully managed workflow orchestration service, built on Apache Airflow. It allows you to define your entire workflow—scheduling, execution, retries, and monitoring—in a Python script called a DAG (Directed Acyclic Graph).

Building on DAGS

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `3e7218dfcdbd3648` | Provenance: `recovered_local_resource`

Orchestration builds on a fundamental understanding of a DAG.  A DAG is a way to represent a series of tasks or activities in a workflow. In the context of data pipelines, this means:

•

Directed: Each task in a data pipeline has a specific direction or flow. Data moves from one task to the next in a defined sequence. For example, you can't transform data before you've extracted it. This one-way flow is what makes the graph "directed."

•

Acyclic: The workflow never loops back on itself. A task cannot be its own ancestor or descendant. This prevents infinite loops and ensures that your data pipeline has a clear beginning and end. This "no cycles" rule is what makes the graph "acyclic."

DAGs are the blueprint for your data pipelines, providing a clear, visual way to represent and manage the flow of data and the dependencies between tasks.

Step 1: Verify the job manually

Before automating any workflow, you must confirm that the core processing logic works as expected. This manual verification step differs slightly between the services but serves the same purpose.

Click each button to expand and learn more.

Serverless for Apache Spark
gcloud dataproc batches submit pyspark your-script.py --region=...
Dataflow
gcloud dataflow jobs run my-job-from-template --gcs-location=... --parameters=...

Step 2: Automate with Cloud Composer

Once you've verified your job, the next step is to automate its execution using Cloud Composer.  The Composer DAG effectively translates our manual CLI command into a repeatable, automated workflow.

A Composer DAG

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `d0146c23aa3a60bf` | Provenance: `recovered_local_resource`

For manual execution, commands require specifying the script, region, version, and necessary JAR files for landing processed data to a data sink.  Below is a breakdown of how the parameters from the command line map to the DAG script.

gcloud dataproc batches submit pyspark your-script.py \

--region=us-central1 \

--version=2.2 \

--jars=gs://.../iceberg-spark-runtime.jar,gs://.../iceberg-bq-catalog.jar

DAGs take these same parameters and codifies the manual step into a resilient, repeatable, and scheduled task.  Key components of DAGs are:

•

DAG Definition: Sets the schedule for the workflow

•

Task Definition: Known as a batch operator, is the single task in our DAG. Its job is to submit the batch job.

•

Batch Configuration: This dictionary within the operator mirrors the CLI arguments.

The following is a high-level view of a DAG.

# The DAG sets the hourly schedule
with DAG(dag_id="auto_batch", schedule_interval="@hourly", ... ) as dag:

# This operator defines the job to be run
    submit_spark_batch = DataprocCreateBatchOperator(
        task_id="orders_aggregator_hourly",
        region="us-central1", # Corresponds to --region flag
        batch={
            "pyspark_batch": {
                # Corresponds to the python script file
                "main_python_file_uri": "gs://...", 
            },
            "runtime_config": {
                "version": "2.2", # Corresponds to --version flag
            },
        },
    )

No matter which data processing engine you choose, the principle remains the same:

Build and validate your data processing logic first.

Then use Cloud Composer to turn that manual step into a reliable, automated production pipeline.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `3f012baefbd1d49c` | Provenance: `recovered_local_resource`

For more information on DAGs, check out this article, Write an Airflow DAG
(opens in a new tab)
. You'll take a deeper dive into orchestration in module 4 of this course.

Review

A data engineer needs to select the correct data sink (destination) for three different batch pipelines.

Match the pipeline requirement to the optimal Google Cloud sink.

A. A pipeline processing terabytes of data daily for complex business intelligence queries and analytics (OLAP).
Selectable item
B. A pipeline whose output must be a durable, low-cost "landing zone" for raw data or intermediate files in open-source columnar formats (like Parquet).
Selectable item
C. A pipeline whose output is a small, structured dataset that must be immediately available for low-latency lookups by a live web application (OLTP).
Selectable item
BigQuery
Selectable item
Cloud SQL
Selectable item
Cloud Storage
Selectable item
SUBMIT

Correct

A: BigQuery is the serverless, petabyte-scale data warehouse (OLAP) specifically designed to ingest massive datasets and run complex analytical queries.

B: Cloud Storage is the most flexible and cost-effective option for a durable landing zone or data lake, capable of storing any file format, including optimized columnar formats like Parquet or Avro.

C: Cloud SQL is a managed transactional database (OLTP) optimized for immediate, low-latency lookups and transactions, such as serving data to a live application, and works best with small to moderate data sizes.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Data connections and orchestration

I/O and connectors

At its core, every data pipeline performs I/O (Input/Output) operations.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `f0fb5047cfbfb8af` | Provenance: `recovered_local_resource`

Input (I): The pipeline reads raw data from a source.

Output (O): After processing, the pipeline writes the processed data to a sink.

But how does a processing engine like Dataflow or Serverless for Apache Spark know how to talk to hundreds of different data services? This is done through connectors. Connectors are a universal concept used across many Google Cloud services.

Connectors

Connectors are pre-built software components that act as translators or adapters. They contain all the necessary logic to handle the communication, authentication, and data formatting required to read from a specific source or write to a specific sink.

Using a connector means you don't have to write complex, low-level code; you just configure the connector and let it manage the I/O for you.

Connectors versus templates

It's easy to mix connectors and templates up, but they serve very different purposes. Think of an instant camera or the camera on a phone.

A connector is like the camera's lens. It's a single critical component that has a specific task.  But on its own, it's just a building block.

A template is like the entire camera.  You don't need to know how all the parts work, you just provide the required parameter or parameters and, like pressing the camera button, a completed data job is the result.

Check out this article on Simplified Dataflow Connectors with Managed I/O
(opens in a new tab)
, from an expert Google Cloud engineer.

Choose the best data sink

Knowing that you can easily connect to data, determining the right choice for a data sink depends on:

Your business use case and requirements.

The volume of your data.

Your budget.

What you intend to do with the data after it lands.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `ecb858e0753d2a95` | Provenance: `recovered_local_resource`

Cloud SQL is an excellent sink for a batch pipeline when the final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server). The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
.

Cloud SQL logo

Cloud SQL

Cloud SQL is an excellent sink for a batch pipeline when

The final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server).

The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
connectors.

Using the Jdbc connector to write to Cloud SQL comes with important trade-offs:

Connection Management: A large number of parallel workers (Dataflow) or executors (Spark) can easily overwhelm a Cloud SQL instance's connection limit.

Write Throughput: Cloud SQL is a transactional database (OLTP). It is not designed for the massive, parallel write throughput that BigQuery is built for.

Cost: For storing large volumes of data for analytical purposes, Cloud SQL is generally more expensive per gigabyte than dedicated analytics databases or object storage.

For most large-scale batch processing workloads on Google Cloud, other services are often a more performant and cost-effective choice for a data sink.

BigQuery logo

BigQuery

BigQuery is Google's serverless, petabyte-scale data warehouse and is the recommended sink for most batch pipelines.

Optimized for Bulk Inserts: It's designed to load enormous datasets quickly.

Massive Scalability: It handles vast amounts of data and complex analytical queries with ease.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `904e6ed6439fee84` | Provenance: `recovered_local_resource`

Cost-Effective: Its storage and pay-per-query pricing models are highly economical for analytical workloads.

Cloud Storage

Cloud Storage is the most common and versatile destination for the raw or intermediate output of a data pipeline.

Highly Scalable and Durable: It offers virtually unlimited, low-cost storage.

Flexible Formats: You can store data in optimized columnar formats like Parquet or Avro, which are perfect for subsequent loading into BigQuery or for ad-hoc analysis with tools like Serverless for Apache Spark.

Staging Area: It often acts as a landing zone before data is loaded into an analytical warehouse like BigQuery or a serving database like Cloud SQL.

Cloud Storage logo

Click each tab to learn more about when to use each service.

CLOUD SQL
BIGQUERY
CLOUD STORAGE

Use Cloud SQL if:

The output data set is small to moderate. Cloud SQL is optimized for transactional workloads (OLTP), not for ingesting massive, terabyte-scale batch outputs.

You need immediate, low-latency access. The data becomes instantly available for applications like a web backend, a CRM, or an operational dashboard that requires quick lookups and transactions.

Your data is structured and requires relational integrity. If you need to enforce schemas, foreign key constraints, and ACID compliance at the destination, Cloud SQL is the natural choice.

Your team is skilled in standard SQL. The data is immediately queryable using the familiar SQL dialects of PostgreSQL, MySQL, or SQL Server.

Some best practices

It's common for your pipelines to interact with various data connections. But, failing to follow best practices risks data corruption, performance bottlenecks, increased processing costs, and pipeline failures, ultimately delaying critical business intelligence.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `68c5799fc5186e63` | Provenance: `recovered_local_resource`

Efficiently handling data sources and sinks is crucial for maintaining pipeline performance, reliability, and cost-effectiveness. Below are a few key best practices.

Click each button to expand the 6 items and learn more.

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

High throughput data loading

Google Cloud services simplify the implementation of these best practices. For example,

Dataflow's IOs (Input/Output transforms like BigQueryIO, TextIO, AvroIO, ParquetIO) are highly optimized, automatically handling batching, parallelism, and schema consistency.

In Serverless for Apache Spark, high-performance native connectors for Cloud Storage and BigQuery (spark-bigquery-connector) leverage underlying optimizations.

Both platforms encourage partitioning at the sink (for example, writing data to partitioned BigQuery tables) to improve query performance. In addition error handling with Dead Letter Queues (DLQs) can be effectively implemented using Cloud Storage to isolate and manage erroneous records, ensuring continuous pipeline operation.

Orchestration

Orchestration can automatically make sure all your data processing tasks—ingesting data, transforming it, and sinking it — run in the correct order, at the correct time. This process involves defining a clear workflow where you can set the sequence of operations and establish dependencies between them.

For instance, you can specify that a data transformation task should only begin after the initial data ingestion has been successfully completed. This blueprint for your automated process ensures every step is executed precisely as planned.

Directed Acyclic Graph (DAG)

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `899f6579b7e130e7` | Provenance: `recovered_local_resource`

Defined and automated workflows are often built like a flowchart called a Directed Acyclic Graph (DAG). Check out the video below for more information on DAGs.

Click the play button to watch the video.

Transcript

Cloud Composer

Whether it's Dataflow templates or parameterized Spark applications run via Google Cloud Serverless for Apache Spark, Cloud Composer
(opens in a new tab)
 is the central control.

It manages execution.

It automatically tries again if something goes wrong.

It keeps a close eye on DAG and worker node progress.

Cloud Composer does this all working seamlessly with other Google Cloud services. This approach keeps things consistent and helps you and organizations, like Cymbal Superstore, build new data processes much faster.

Manual job to automated workflow

The path from a single manual job to a fully automated production pipeline is a fundamental pattern for both Serverless for Apache Spark and Dataflow. The process involves first verifying your logic with a manual run, and then using an orchestrator.

Cloud Composer is the service designed for this exact purpose.  It is a fully managed workflow orchestration service, built on Apache Airflow. It allows you to define your entire workflow—scheduling, execution, retries, and monitoring—in a Python script called a DAG (Directed Acyclic Graph).

Building on DAGS

Orchestration builds on a fundamental understanding of a DAG.  A DAG is a way to represent a series of tasks or activities in a workflow. In the context of data pipelines, this means:

•

Directed: Each task in a data pipeline has a specific direction or flow. Data moves from one task to the next in a defined sequence. For example, you can't transform data before you've extracted it. This one-way flow is what makes the graph "directed."

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `8f41611965d9e218` | Provenance: `recovered_local_resource`

•

Acyclic: The workflow never loops back on itself. A task cannot be its own ancestor or descendant. This prevents infinite loops and ensures that your data pipeline has a clear beginning and end. This "no cycles" rule is what makes the graph "acyclic."

DAGs are the blueprint for your data pipelines, providing a clear, visual way to represent and manage the flow of data and the dependencies between tasks.

Step 1: Verify the job manually

Before automating any workflow, you must confirm that the core processing logic works as expected. This manual verification step differs slightly between the services but serves the same purpose.

Click each button to expand and learn more.

Serverless for Apache Spark
gcloud dataproc batches submit pyspark your-script.py --region=...
Dataflow
gcloud dataflow jobs run my-job-from-template --gcs-location=... --parameters=...

Step 2: Automate with Cloud Composer

Once you've verified your job, the next step is to automate its execution using Cloud Composer.  The Composer DAG effectively translates our manual CLI command into a repeatable, automated workflow.

A Composer DAG

For manual execution, commands require specifying the script, region, version, and necessary JAR files for landing processed data to a data sink.  Below is a breakdown of how the parameters from the command line map to the DAG script.

gcloud dataproc batches submit pyspark your-script.py \

--region=us-central1 \

--version=2.2 \

--jars=gs://.../iceberg-spark-runtime.jar,gs://.../iceberg-bq-catalog.jar

DAGs take these same parameters and codifies the manual step into a resilient, repeatable, and scheduled task.  Key components of DAGs are:

•

DAG Definition: Sets the schedule for the workflow

•

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `663bac3e7ebcf6f3` | Provenance: `recovered_local_resource`

Task Definition: Known as a batch operator, is the single task in our DAG. Its job is to submit the batch job.

•

Batch Configuration: This dictionary within the operator mirrors the CLI arguments.

The following is a high-level view of a DAG.

# The DAG sets the hourly schedule
with DAG(dag_id="auto_batch", schedule_interval="@hourly", ... ) as dag:

# This operator defines the job to be run
    submit_spark_batch = DataprocCreateBatchOperator(
        task_id="orders_aggregator_hourly",
        region="us-central1", # Corresponds to --region flag
        batch={
            "pyspark_batch": {
                # Corresponds to the python script file
                "main_python_file_uri": "gs://...", 
            },
            "runtime_config": {
                "version": "2.2", # Corresponds to --version flag
            },
        },
    )

No matter which data processing engine you choose, the principle remains the same:

Build and validate your data processing logic first.

Then use Cloud Composer to turn that manual step into a reliable, automated production pipeline.

For more information on DAGs, check out this article, Write an Airflow DAG
(opens in a new tab)
. You'll take a deeper dive into orchestration in module 4 of this course.

Review

A data engineer needs to select the correct data sink (destination) for three different batch pipelines.

Match the pipeline requirement to the optimal Google Cloud sink.

### [recovered_html_bundle] html_bundle: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `3c03ce44d0d9afaa` | Provenance: `recovered_local_resource`

A. A pipeline processing terabytes of data daily for complex business intelligence queries and analytics (OLAP).
Selectable item
B. A pipeline whose output must be a durable, low-cost "landing zone" for raw data or intermediate files in open-source columnar formats (like Parquet).
Selectable item
C. A pipeline whose output is a small, structured dataset that must be immediately available for low-latency lookups by a live web application (OLTP).
Selectable item
BigQuery
Selectable item
Cloud Storage
Selectable item
Cloud SQL
Selectable item
SUBMIT

Correct

A: BigQuery is the serverless, petabyte-scale data warehouse (OLAP) specifically designed to ingest massive datasets and run complex analytical queries.

B: Cloud Storage is the most flexible and cost-effective option for a durable landing zone or data lake, capable of storing any file format, including optimized columnar formats like Parquet or Avro.

C: Cloud SQL is a managed transactional database (OLTP) optimized for immediate, low-latency lookups and transactions, such as serving data to a live application, and works best with small to moderate data sizes.

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `f7be7ec4f5763eac` | Provenance: `visible_rise_state_not_full_coverage`

# Data connections and orchestration

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
Identificador Rise: `u7pH1HZcpiVs8bJ53NKUEUQn_-CCGTLO`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmd8jlg4y037s07fn056zhvl0`

I/O and connectors

## Bloque `cmd8jlg1l002x08cm9z2r1dl5`

At its core, every data pipeline performs I/O (Input/Output) operations.

Input (I): The pipeline reads raw data from a source.

Output (O): After processing, the pipeline writes the processed data to a sink.

But how does a processing engine like Dataflow or Serverless for Apache Spark know how to talk to hundreds of different data services? This is done through connectors. Connectors are a universal concept used across many Google Cloud services.

## Bloque `cmdndozl3000f07hb5c7i30hc`

Connectors

## Bloque `cmdndmu7004bd347am7phisy8`

Connectors are pre-built software components that act as translators or adapters. They contain all the necessary logic to handle the communication, authentication, and data formatting required to read from a specific source or write to a specific sink.

Using a connector means you don't have to write complex, low-level code; you just configure the connector and let it manage the I/O for you.

## Bloque `cmdndqebo04cw347abhoofky4`

Connectors versus templates

## Bloque `cmdni7f8e000o07cfgugbg3w4`

It's easy to mix connectors and templates up, but they serve very different purposes. Think of an instant camera or the camera on a phone.

A connector is like the camera's lens. It's a single critical component that has a specific task.  But on its own, it's just a building block.

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `0ff9e62a150bc066` | Provenance: `visible_rise_state_not_full_coverage`

A template is like the entire camera.  You don't need to know how all the parts work, you just provide the required parameter or parameters and, like pressing the camera button, a completed data job is the result.

Check out this article on Simplified Dataflow Connectors with Managed I/O
(opens in a new tab)
, from an expert Google Cloud engineer.

## Bloque `cmd8m7ogn04gq347e1t730m25`

Choose the best data sink

Knowing that you can easily connect to data, determining the right choice for a data sink depends on:

Your business use case and requirements.

The volume of your data.

Your budget.

What you intend to do with the data after it lands.

Cloud SQL is an excellent sink for a batch pipeline when the final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server). The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
.

## Bloque `cmdnlbywi00ai347eohf0qh5p`

Cloud SQL logo

Cloud SQL

Cloud SQL is an excellent sink for a batch pipeline when

The final data needs to be served to applications that require a traditional, relational database (like MySQL, PostgreSQL, or SQL Server).

The Jdbc IO connector is typically used for this process, whether you are using Dataflow
(opens in a new tab)
 or Serverless for Apache Spark 
(opens in a new tab)
connectors.

## Bloque `cmdnli0ww001h07e85cqr7eee`

Using the Jdbc connector to write to Cloud SQL comes with important trade-offs:

Connection Management: A large number of parallel workers (Dataflow) or executors (Spark) can easily overwhelm a Cloud SQL instance's connection limit.

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `32e221cbda610809` | Provenance: `visible_rise_state_not_full_coverage`

Write Throughput: Cloud SQL is a transactional database (OLTP). It is not designed for the massive, parallel write throughput that BigQuery is built for.

Cost: For storing large volumes of data for analytical purposes, Cloud SQL is generally more expensive per gigabyte than dedicated analytics databases or object storage.

## Bloque `cmdndp8dk04cd347at30plibo`

For most large-scale batch processing workloads on Google Cloud, other services are often a more performant and cost-effective choice for a data sink.

## Bloque `cmdnlq14z00ch347ejjvdv7qk`

BigQuery logo

BigQuery

BigQuery is Google's serverless, petabyte-scale data warehouse and is the recommended sink for most batch pipelines.

Optimized for Bulk Inserts: It's designed to load enormous datasets quickly.

Massive Scalability: It handles vast amounts of data and complex analytical queries with ease.

Cost-Effective: Its storage and pay-per-query pricing models are highly economical for analytical workloads.

## Bloque `cmdnlvsye00dw347emmr61772`

Cloud Storage

Cloud Storage is the most common and versatile destination for the raw or intermediate output of a data pipeline.

Highly Scalable and Durable: It offers virtually unlimited, low-cost storage.

Flexible Formats: You can store data in optimized columnar formats like Parquet or Avro, which are perfect for subsequent loading into BigQuery or for ad-hoc analysis with tools like Serverless for Apache Spark.

Staging Area: It often acts as a landing zone before data is loaded into an analytical warehouse like BigQuery or a serving database like Cloud SQL.

Cloud Storage logo

## Bloque `cmdnclfcq008907jc3kzj6gob`

Click each tab to learn more about when to use each service.

## Bloque `cmdnclfcq008a07jc17fk7aw2`

CLOUD SQL
BIGQUERY
CLOUD STORAGE

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `8bf8f7e33055903c` | Provenance: `visible_rise_state_not_full_coverage`

Use Cloud SQL if:

The output data set is small to moderate. Cloud SQL is optimized for transactional workloads (OLTP), not for ingesting massive, terabyte-scale batch outputs.

You need immediate, low-latency access. The data becomes instantly available for applications like a web backend, a CRM, or an operational dashboard that requires quick lookups and transactions.

Your data is structured and requires relational integrity. If you need to enforce schemas, foreign key constraints, and ACID compliance at the destination, Cloud SQL is the natural choice.

Your team is skilled in standard SQL. The data is immediately queryable using the familiar SQL dialects of PostgreSQL, MySQL, or SQL Server.

### Estado visible: BIGQUERY

CLOUD SQL
BIGQUERY
CLOUD STORAGE

Use BigQuery if:

The output data set is large. BigQuery is specifically designed to ingest and analyze massive datasets, from gigabytes to petabytes, and is optimized for high-throughput bulk loading.

Your goal is analytics, not transactions. As an Online Analytical Processing (OLAP) system, it's built to run complex queries across huge numbers of rows, making it perfect for business intelligence, reporting, and data science.

You need a serverless, "no-ops" data warehouse. BigQuery is fully managed, so there is no infrastructure to provision or manage. It scales compute resources automatically to handle your queries.

Your pipeline's output needs to be immediately available for analysis. Data  loaded into BigQuery is instantly ready to be queried.

### Estado visible: CLOUD STORAGE

CLOUD SQL
BIGQUERY
CLOUD STORAGE

Use Cloud Storage if:

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `1740cf719c3344f7` | Provenance: `visible_rise_state_not_full_coverage`

You need a cheap and durable landing zone. Cloud Storage is the most cost-effective option for storing large volumes of data, making it the ideal first stop for raw pipeline outputs.

Your output is semi-structured or unstructured. It can store data in any format, from structured files like CSVs to semi-structured JSON logs or unstructured images and videos.

You want to use optimized columnar formats. Storing data as Apache Parquet or Avro files in Cloud Storage is highly efficient for subsequent analysis.

You are building a data lake architecture. Cloud Storage is the foundational building block for a data lake, providing a central repository for all of an organization's raw and curated data.

## Bloque `cmf7exszr003m07dngfqqdu3d`

Some best practices

## Bloque `cmf7exkun01yy07jgeak9fwvs`

It's common for your pipelines to interact with various data connections. But, failing to follow best practices risks data corruption, performance bottlenecks, increased processing costs, and pipeline failures, ultimately delaying critical business intelligence.

Efficiently handling data sources and sinks is crucial for maintaining pipeline performance, reliability, and cost-effectiveness. Below are a few key best practices.

Click each button to expand the 6 items and learn more.

## Bloque `cmf7exkun01z007jg4waoh4x2`

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

### Estado visible: Optimized Formats

Optimized Formats

Use columnar, splittable, and compressed file formats (e.g., Parquet, Avro) for bulk data transfer.

Columnar formats (Parquet, ORC) are superior for analytics due to their compression and read efficiency.

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `2131c2b85df7a25b` | Provenance: `visible_rise_state_not_full_coverage`

Splittable formats (Parquet, Avro) allow parallel processing and embed schema information.

Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

### Estado visible: Native Connectors

Optimized Formats
Native Connectors

Using purpose-built connectors provided by the data processing services for efficient and optimized interaction with specific data systems (e.g., BigQuery, Cloud Storage).

Batching records into single writes significantly improves throughput and reduces overhead by minimizing API calls

Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

### Estado visible: Batching and Buffering

Optimized Formats
Native Connectors
Batching and Buffering

Group multiple records into single write operations to improve throughput and reduce overhead.

Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

### Estado visible: Schema Consistency/Validation

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation

Ensure that the data's schema matches the destination's schema and validate data types to prevent ingestion errors.

Error Handling
Monitoring I/O Performance

### Estado visible: Error Handling

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling

Design error handling mechanisms because pipelines require resilience.

DLQs (e.g., using Cloud Storage or Pub/Sub) route failed records for inspection, allowing the main pipeline to continue processing valid data without interruption.

Monitoring I/O Performance

### Estado visible: Monitoring I/O Performance

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `baeeba9178548a56` | Provenance: `visible_rise_state_not_full_coverage`

Optimized Formats
Native Connectors
Batching and Buffering
Schema Consistency/Validation
Error Handling
Monitoring I/O Performance

Regularly monitor input/output operations to identify and address bottlenecks proactively.

## Bloque `cmf7exkqg003907d9b2ar0t4r`

High throughput data loading

Google Cloud services simplify the implementation of these best practices. For example,

Dataflow's IOs (Input/Output transforms like BigQueryIO, TextIO, AvroIO, ParquetIO) are highly optimized, automatically handling batching, parallelism, and schema consistency.

In Serverless for Apache Spark, high-performance native connectors for Cloud Storage and BigQuery (spark-bigquery-connector) leverage underlying optimizations.

Both platforms encourage partitioning at the sink (for example, writing data to partitioned BigQuery tables) to improve query performance. In addition error handling with Dead Letter Queues (DLQs) can be effectively implemented using Cloud Storage to isolate and manage erroneous records, ensuring continuous pipeline operation.

## Bloque `cmf7f564n01zi07jg1lugcqqf`

Orchestration

Orchestration can automatically make sure all your data processing tasks—ingesting data, transforming it, and sinking it — run in the correct order, at the correct time. This process involves defining a clear workflow where you can set the sequence of operations and establish dependencies between them.

For instance, you can specify that a data transformation task should only begin after the initial data ingestion has been successfully completed. This blueprint for your automated process ensures every step is executed precisely as planned.

## Bloque `cmf7f564n01zj07jg9moae7e8`

Directed Acyclic Graph (DAG)

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `90b65c213036731f` | Provenance: `visible_rise_state_not_full_coverage`

Defined and automated workflows are often built like a flowchart called a Directed Acyclic Graph (DAG). Check out the video below for more information on DAGs.

Click the play button to watch the video.

## Bloque `cmhp11sz006k007i3fhepcdt6`

*(sin texto visible)*

## Bloque `cmf7f564n01zl07jg55ckgjac`

Transcript

### Estado visible: Transcript

Transcript

DAG nodes, shown as boxes here, are the logical data processing tasks in a workflow, and the arrows are the dependencies. They define the order in which execution should occur. And together, the boxes and arrows form a workflow roadmap.

DAGs are typically defined in Python code to automate and manage these workflows. Not to be confused with worker nodes, which are the physical compute resources that execute these tasks. One DAG task can be processed by multiple worker nodes in parallel, or a single worker node might handle several tasks sequentially.

## Bloque `cmf7f55v7003r07dn42w39lw3`

Cloud Composer

Whether it's Dataflow templates or parameterized Spark applications run via Google Cloud Serverless for Apache Spark, Cloud Composer
(opens in a new tab)
 is the central control.

It manages execution.

It automatically tries again if something goes wrong.

It keeps a close eye on DAG and worker node progress.

Cloud Composer does this all working seamlessly with other Google Cloud services. This approach keeps things consistent and helps you and organizations, like Cymbal Superstore, build new data processes much faster.

## Bloque `cmf7f7x02003q07a93ihwcbsv`

Manual job to automated workflow

## Bloque `cmf7f7mqj01tr07i12rpd1x4p`

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `707f90817b2660cb` | Provenance: `visible_rise_state_not_full_coverage`

The path from a single manual job to a fully automated production pipeline is a fundamental pattern for both Serverless for Apache Spark and Dataflow. The process involves first verifying your logic with a manual run, and then using an orchestrator.

Cloud Composer is the service designed for this exact purpose.  It is a fully managed workflow orchestration service, built on Apache Airflow. It allows you to define your entire workflow—scheduling, execution, retries, and monitoring—in a Python script called a DAG (Directed Acyclic Graph).

## Bloque `cmf7f7mqj01ts07i15auz0tz0`

Building on DAGS

## Bloque `cmf7f7mqj01tt07i1efbe7v0d`

Orchestration builds on a fundamental understanding of a DAG.  A DAG is a way to represent a series of tasks or activities in a workflow. In the context of data pipelines, this means:

## Bloque `cmf7f7mqj01tu07i1a205ha4g`

•

Directed: Each task in a data pipeline has a specific direction or flow. Data moves from one task to the next in a defined sequence. For example, you can't transform data before you've extracted it. This one-way flow is what makes the graph "directed."

•

Acyclic: The workflow never loops back on itself. A task cannot be its own ancestor or descendant. This prevents infinite loops and ensures that your data pipeline has a clear beginning and end. This "no cycles" rule is what makes the graph "acyclic."

## Bloque `cmf7f7mqj01tv07i17fj1g13a`

DAGs are the blueprint for your data pipelines, providing a clear, visual way to represent and manage the flow of data and the dependencies between tasks.

## Bloque `cmf7f7mqj01tx07i1821b7lg4`

Step 1: Verify the job manually

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `964ea9de83d0a1f1` | Provenance: `visible_rise_state_not_full_coverage`

Before automating any workflow, you must confirm that the core processing logic works as expected. This manual verification step differs slightly between the services but serves the same purpose.

Click each button to expand and learn more.

## Bloque `cmf7f7mqj01ty07i1fsqw85y0`

Serverless for Apache Spark

### Estado visible: Serverless for Apache Spark

Serverless for Apache Spark

You run the job directly from the command line using the

gcloud CLI.  This validates your PySpark script and its configurations, ensuring it processes data correctly.

## Bloque `cmf7f7mqj01tz07i14xon9x9q`

gcloud dataproc batches submit pyspark your-script.py --region=...

## Bloque `cmf7f7mqj01u007i10cof1xlc`

Dataflow

### Estado visible: Dataflow

Dataflow

You can run a job using a pre-built or custom template through Dataflow's job builder UI or the gcloud CLI.

You provide the necessary parameters, like input and output locations, to launch a single run.  This validates that the template logic is sound and the parameters are correct.

## Bloque `cmf7f7mqj01u107i11tb0fh9h`

gcloud dataflow jobs run my-job-from-template --gcs-location=... --parameters=...

## Bloque `cmf7f7mqj01u207i1ea6ldc2y`

Step 2: Automate with Cloud Composer

Once you've verified your job, the next step is to automate its execution using Cloud Composer.  The Composer DAG effectively translates our manual CLI command into a repeatable, automated workflow.

## Bloque `cmf7f7mqj01u307i17rtegauq`

A Composer DAG

For manual execution, commands require specifying the script, region, version, and necessary JAR files for landing processed data to a data sink.  Below is a breakdown of how the parameters from the command line map to the DAG script.

## Bloque `cmf7f7mqj01u407i1cso658g4`

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `939790e629c63513` | Provenance: `visible_rise_state_not_full_coverage`

gcloud dataproc batches submit pyspark your-script.py \

--region=us-central1 \

--version=2.2 \

--jars=gs://.../iceberg-spark-runtime.jar,gs://.../iceberg-bq-catalog.jar

## Bloque `cmf7f7mqj01u507i1ak5uchbc`

DAGs take these same parameters and codifies the manual step into a resilient, repeatable, and scheduled task.  Key components of DAGs are:

## Bloque `cmf7f7mqj01u607i18gjke277`

•

DAG Definition: Sets the schedule for the workflow

•

Task Definition: Known as a batch operator, is the single task in our DAG. Its job is to submit the batch job.

•

Batch Configuration: This dictionary within the operator mirrors the CLI arguments.

## Bloque `cmf7f7mqj01u707i15yg71os9`

The following is a high-level view of a DAG.

## Bloque `cmf7f7mqj01u807i1hn80gf0m`

# The DAG sets the hourly schedule
with DAG(dag_id="auto_batch", schedule_interval="@hourly", ... ) as dag:

# This operator defines the job to be run
 submit_spark_batch = DataprocCreateBatchOperator(
 task_id="orders_aggregator_hourly",
 region="us-central1", # Corresponds to --region flag
 batch={
 "pyspark_batch": {
 # Corresponds to the python script file
 "main_python_file_uri": "gs://...", 
 },
 "runtime_config": {
 "version": "2.2", # Corresponds to --version flag
 },
 },
 )

## Bloque `cmf7f7mmx003g07d93gqchtmy`

No matter which data processing engine you choose, the principle remains the same:

Build and validate your data processing logic first.

Then use Cloud Composer to turn that manual step into a reliable, automated production pipeline.

For more information on DAGs, check out this article, Write an Airflow DAG
(opens in a new tab)
. You'll take a deeper dive into orchestration in module 4 of this course.

## Bloque `cmd8jngch00a507ck227yeudk`

*(sin texto visible)*

### [rise_deep_observation] Observación: 592798
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `2de90bf3f5b634fb` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmhp6735400sj07dz3ajic6cm`

Review

## Bloque `cmfq1vzt9001w07fe4d3763ry`

A data engineer needs to select the correct data sink (destination) for three different batch pipelines.

Match the pipeline requirement to the optimal Google Cloud sink.

A. A pipeline processing terabytes of data daily for complex business intelligence queries and analytics (OLAP).
Selectable item
B. A pipeline whose output must be a durable, low-cost "landing zone" for raw data or intermediate files in open-source columnar formats (like Parquet).
Selectable item
C. A pipeline whose output is a small, structured dataset that must be immediately available for low-latency lookups by a live web application (OLTP).
Selectable item
BigQuery
Selectable item
Cloud SQL
Selectable item
Cloud Storage
Selectable item
SUBMIT

Correct

A: BigQuery is the serverless, petabyte-scale data warehouse (OLAP) specifically designed to ingest massive datasets and run complex analytical queries.

B: Cloud Storage is the most flexible and cost-effective option for a durable landing zone or data lake, capable of storing any file format, including optimized columnar formats like Parquet or Avro.

C: Cloud SQL is a managed transactional database (OLTP) optimized for immediate, low-latency lookups and transactions, such as serving data to a live application, and works best with small to moderate data sizes.

Imagen visible: `images/33adabfa66a48d36.jpg`
Descripción:

Imagen visible: `images/0eccc48106d5062a.png`
Descripción:

Imagen visible: `images/dc2e3684b7f1e351.png`
Descripción:

Imagen visible: `images/f40486c8dc0db9c2.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 09. Execute an Apache Spark pipeline (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799

### [page] Design and build batch data pipelines - Execute an Apache Spark pipeline | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `1d2bd631d3824ea8` | Provenance: `extracted_page`

# Design and build batch data pipelines - Execute an Apache Spark pipeline | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `c17df9fd89a2f50f` | Provenance: `recovered_local_resource`

## Execute an Apache Spark pipeline

Execute an Apache Spark pipeline

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

The business challenge

In the demo below, Cymbal Superstore wants to feature its most popular products in a "trending" section on its website to boost sales. To do this effectively, they need to analyze sales data and identify which products are selling the most in each city, updating this information on an hourly basis.

Cymbal needs to periodically analyze data.

This requires a data pipeline that can automatically:

Ingest large volumes of sales and order data.

Process this data by joining and aggregating it to calculate product popularity.

Run this entire process every hour without manual intervention.

Use open-source technology to avoid vendor lock-in.

This is a simple use case where Cloud Composer's integration with Serverless for Apache Spark can automatically trigger the batch job for last hour aggregation every hour. By combining these two services, you can create a seamless and automated batch ingestion pipeline that is scalable, reliable, and easy to maintain.

Understanding architecture

Before you dive in though, it's important to visualize the pipeline you're building. It's a common pattern in many real-world scenarios for batch ingestion pipelines.

Click the number markers in sequence to learn more.

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `0089a0feac5a31e7` | Provenance: `recovered_local_resource`

In this scenario, we save the processed data back to Apache Iceberg on Cloud Storage is to maintain a flexible, open-source data asset, which avoids vendor lock-in and allows different programs to use it, not just BigQuery. It is important to remember that this decoupled architecture is just one of many valid patterns; sinking directly to a BigQuery table is also a highly effective strategy,  especially when that's where you plan to do all your analysis.

Setting up the environment

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click each tab to learn more.

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

The PySpark script

The PySpark script in this demo is designed to run as a batch job. Its purpose is to analyze data to find the 20 most popular items in each city based on sales from the last hour. The process can be broken down into four main stages: initial configuration, data ingestion, data transformation, and landing the data to a data sink.

Click the button and learn more

Stage 1: Initial Configuration
# --- Configuration ---
# Define your GCS paths for the Iceberg and BigQuery jars
ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-path>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"
ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `592431da9a572872` | Provenance: `recovered_local_resource`

# Define your catalog properties
CATALOG_NAME = "bqms"
CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"
CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"
WAREHOUSE_PATH = "gs://<your-bucket-name>/warehouse"
GCP_PROJECT = "<your-project-name>"
GCP_LOCATION = "<your-region>"

# Input and output table names
INPUT_ORDERS_TABLE = f"{CATALOG_NAME}.ecommerce.orders"
INPUT_ORDER_ITEMS_TABLE = f"{CATALOG_NAME}.ecommerce.order_items"
OUTPUT_TABLE = f"{CATALOG_NAME}.ecommerce.top_20_items_per_city_recent"

Click the button and learn more.

Stage 2: Data Ingestion
# --- SparkSession Initialization ---
spark = (
    SparkSession.builder.appName("Top20ItemsPerCityLastHourSQL")
    .config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")
    .config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)
    # ... other configurations
    .getOrCreate()
)

# --- Register Base Tables as Temporary Views for Spark SQL ---
spark.sql(f"""
      CREATE TEMPORARY VIEW orders_view AS
      SELECT ... FROM {INPUT_ORDERS_TABLE}
""")

spark.sql(f"""
      CREATE TEMPORARY VIEW order_items_view AS
      SELECT ... FROM {INPUT_ORDER_ITEMS_TABLE}
""")

Click the button and learn more.

Stage 3: Data Transformation
# Step 1: Join orders_view and order_items_view and filter for recent orders
spark.sql(f"""
      CREATE TEMPORARY VIEW joined_recent_orders_items_view AS ...
""")

# Step 2: Aggregate item sales per city
spark.sql(f"""
      CREATE TEMPORARY VIEW item_sales_per_city_view AS ...
""")

# Step 3: Rank items within each city
spark.sql(f"""
      CREATE TEMPORARY VIEW ranked_items_view AS ...
""")

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `e45cea7ef791b396` | Provenance: `recovered_local_resource`

# Step 4: Filter for top 20 ranked items and get final DataFrame
top_items_per_city_df = spark.sql(f"""
      SELECT ... WHERE rank <= 20
""")

The video below is a deeper dive into the transformations used for this demo.

Click the play button to watch the video.

Note: All code in the videos can be found on this page and the video screen may be expanded to view smaller text.

Transcript

Click the button and learn more.

Stage 4: Land to a Data Sink
# --- Write Results to a New Iceberg Table ---
top_items_per_city_df.writeTo(OUTPUT_TABLE) \
  .using("iceberg") \
  .createOrReplace()

# Stop the SparkSession (essential for standalone scripts)
spark.stop()

Click the button below for the full PySpark code used in the demo.

Example PySpark code

Watch the video below to see how this code is implemented to execute a simple batch pipeline using Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

gcloud CLI commands

First, you need to set environment variables for the required JAR files.  This makes the final command cleaner and easier to manage.

# Set environment variables for the JAR file paths
export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket>/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar
export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

After setting the variables, you use the following command to submit the batch job. This example is adapted from the demo execution steps.

gcloud dataproc batches submit pyspark top_items_aggregator_job.py \
    --project=<your-gcp-project-id> \
    --region=<your-region> \
    --version=2.2 \
    --network=<your-vpc-network> \
    --deps-bucket=gs://<your-staging-bucket> \
    --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `1cdb3019f5eb4c10` | Provenance: `recovered_local_resource`

Click the button below and learn more.

The gcloud Flags

For more information on the specific gcloud CLI commands used, check out the official documentation
(opens in a new tab)
 for running an Apache Spark batch workload.

Review

A PySpark script follows a logical flow: configuration, ingestion, transformation, and sink.

During which of these stages is the core business logic, such as joining tables, grouping data, and ranking results using SQL queries, actually performed?

Click the button that has the correct response to the question above.

Configuration
Ingestion
Transformation
Sink

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Execute an Apache Spark pipeline

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

The business challenge

In the demo below, Cymbal Superstore wants to feature its most popular products in a "trending" section on its website to boost sales. To do this effectively, they need to analyze sales data and identify which products are selling the most in each city, updating this information on an hourly basis.

Cymbal needs to periodically analyze data.

This requires a data pipeline that can automatically:

Ingest large volumes of sales and order data.

Process this data by joining and aggregating it to calculate product popularity.

Run this entire process every hour without manual intervention.

Use open-source technology to avoid vendor lock-in.

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `19eebb129f74dc6b` | Provenance: `recovered_local_resource`

This is a simple use case where Cloud Composer's integration with Serverless for Apache Spark can automatically trigger the batch job for last hour aggregation every hour. By combining these two services, you can create a seamless and automated batch ingestion pipeline that is scalable, reliable, and easy to maintain.

Understanding architecture

Before you dive in though, it's important to visualize the pipeline you're building. It's a common pattern in many real-world scenarios for batch ingestion pipelines.

Click the number markers in sequence to learn more.

In this scenario, we save the processed data back to Apache Iceberg on Cloud Storage is to maintain a flexible, open-source data asset, which avoids vendor lock-in and allows different programs to use it, not just BigQuery. It is important to remember that this decoupled architecture is just one of many valid patterns; sinking directly to a BigQuery table is also a highly effective strategy,  especially when that's where you plan to do all your analysis.

Setting up the environment

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click each tab to learn more.

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

The PySpark script

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `fdd4bc3cc028b59a` | Provenance: `recovered_local_resource`

The PySpark script in this demo is designed to run as a batch job. Its purpose is to analyze data to find the 20 most popular items in each city based on sales from the last hour. The process can be broken down into four main stages: initial configuration, data ingestion, data transformation, and landing the data to a data sink.

Click the button and learn more

Stage 1: Initial Configuration
# --- Configuration ---
# Define your GCS paths for the Iceberg and BigQuery jars
ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-path>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"
ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties
CATALOG_NAME = "bqms"
CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"
CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"
WAREHOUSE_PATH = "gs://<your-bucket-name>/warehouse"
GCP_PROJECT = "<your-project-name>"
GCP_LOCATION = "<your-region>"

# Input and output table names
INPUT_ORDERS_TABLE = f"{CATALOG_NAME}.ecommerce.orders"
INPUT_ORDER_ITEMS_TABLE = f"{CATALOG_NAME}.ecommerce.order_items"
OUTPUT_TABLE = f"{CATALOG_NAME}.ecommerce.top_20_items_per_city_recent"

Click the button and learn more.

Stage 2: Data Ingestion
# --- SparkSession Initialization ---
spark = (
    SparkSession.builder.appName("Top20ItemsPerCityLastHourSQL")
    .config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")
    .config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)
    # ... other configurations
    .getOrCreate()
)

# --- Register Base Tables as Temporary Views for Spark SQL ---
spark.sql(f"""
      CREATE TEMPORARY VIEW orders_view AS
      SELECT ... FROM {INPUT_ORDERS_TABLE}
""")

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `a1de8f55b334fe04` | Provenance: `recovered_local_resource`

spark.sql(f"""
      CREATE TEMPORARY VIEW order_items_view AS
      SELECT ... FROM {INPUT_ORDER_ITEMS_TABLE}
""")

Click the button and learn more.

Stage 3: Data Transformation
# Step 1: Join orders_view and order_items_view and filter for recent orders
spark.sql(f"""
      CREATE TEMPORARY VIEW joined_recent_orders_items_view AS ...
""")

# Step 2: Aggregate item sales per city
spark.sql(f"""
      CREATE TEMPORARY VIEW item_sales_per_city_view AS ...
""")

# Step 3: Rank items within each city
spark.sql(f"""
      CREATE TEMPORARY VIEW ranked_items_view AS ...
""")

# Step 4: Filter for top 20 ranked items and get final DataFrame
top_items_per_city_df = spark.sql(f"""
      SELECT ... WHERE rank <= 20
""")

The video below is a deeper dive into the transformations used for this demo.

Click the play button to watch the video.

Note: All code in the videos can be found on this page and the video screen may be expanded to view smaller text.

Transcript

Click the button and learn more.

Stage 4: Land to a Data Sink
# --- Write Results to a New Iceberg Table ---
top_items_per_city_df.writeTo(OUTPUT_TABLE) \
  .using("iceberg") \
  .createOrReplace()

# Stop the SparkSession (essential for standalone scripts)
spark.stop()

Click the button below for the full PySpark code used in the demo.

Example PySpark code

Watch the video below to see how this code is implemented to execute a simple batch pipeline using Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

gcloud CLI commands

First, you need to set environment variables for the required JAR files.  This makes the final command cleaner and easier to manage.

### [recovered_html_bundle] html_bundle: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `4418cc248190697a` | Provenance: `recovered_local_resource`

# Set environment variables for the JAR file paths
export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket>/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar
export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

After setting the variables, you use the following command to submit the batch job. This example is adapted from the demo execution steps.

gcloud dataproc batches submit pyspark top_items_aggregator_job.py \
    --project=<your-gcp-project-id> \
    --region=<your-region> \
    --version=2.2 \
    --network=<your-vpc-network> \
    --deps-bucket=gs://<your-staging-bucket> \
    --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR

Click the button below and learn more.

The gcloud Flags

For more information on the specific gcloud CLI commands used, check out the official documentation
(opens in a new tab)
 for running an Apache Spark batch workload.

Review

A PySpark script follows a logical flow: configuration, ingestion, transformation, and sink.

During which of these stages is the core business logic, such as joining tables, grouping data, and ranking results using SQL queries, actually performed?

Click the button that has the correct response to the question above.

Configuration
Ingestion
Transformation
Sink

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `4a4542e7c2f74490` | Provenance: `visible_rise_state_not_full_coverage`

# Execute an Apache Spark pipeline

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
Identificador Rise: `L8L1pA1oNBO-_D97dIoj_g69zSJhucdQ`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmdd67htu000o07a07yyw2u86`

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

## Bloque `cmdd3pu8q088p07l65jy69aw2`

The business challenge

## Bloque `cmdd3pu5a00a306coc8d18u3i`

In the demo below, Cymbal Superstore wants to feature its most popular products in a "trending" section on its website to boost sales. To do this effectively, they need to analyze sales data and identify which products are selling the most in each city, updating this information on an hourly basis.

## Bloque `cmdcvyxa9009o08b23ert72v1`

Cymbal needs to periodically analyze data.

This requires a data pipeline that can automatically:

Ingest large volumes of sales and order data.

Process this data by joining and aggregating it to calculate product popularity.

Run this entire process every hour without manual intervention.

Use open-source technology to avoid vendor lock-in.

## Bloque `cmdd3xith006v07cw8cg2f9pb`

This is a simple use case where Cloud Composer's integration with Serverless for Apache Spark can automatically trigger the batch job for last hour aggregation every hour. By combining these two services, you can create a seamless and automated batch ingestion pipeline that is scalable, reliable, and easy to maintain.

## Bloque `cmdd3qb39003307b38f8w4i7h`

Understanding architecture

## Bloque `cmdcvyjca041707j0ac2365j6`

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `da2843c8e8e4d4ce` | Provenance: `visible_rise_state_not_full_coverage`

Before you dive in though, it's important to visualize the pipeline you're building. It's a common pattern in many real-world scenarios for batch ingestion pipelines.

Click the number markers in sequence to learn more.

## Bloque `cmdcvyjca041807j03grh99ey`

*(sin texto visible)*

### Estado visible: Marker, Data source, 1, Not viewed

Data source

Your journey begins with raw data residing in Iceberg tables.

The data has landed in IceBerg tables via workloads that are updating the system after every item sale.

The batch job reads the data from the IceBerg table.

### Estado visible: Marker, Data source, 1, Viewed

*(sin texto visible)*

### Estado visible: Marker, Data source, 1, Viewed

Data source

Your journey begins with raw data residing in Iceberg tables.

The data has landed in IceBerg tables via workloads that are updating the system after every item sale.

The batch job reads the data from the IceBerg table.

### Estado visible: Marker, Orchestration, 4, Not viewed

Orchestration

Finally, bringing it all together is Cloud Composer, Google's managed Apache Airflow. Composer is your workflow orchestrator. It will:

Schedule our Spark job to run at specific times (e.g., hourly).

Trigger the Serverless Spark job.

Monitor its execution.

Handle retries if something goes wrong.

### Estado visible: Marker, Orchestration, 4, Viewed

*(sin texto visible)*

### Estado visible: Marker, Orchestration, 4, Viewed

Orchestration

Finally, bringing it all together is Cloud Composer, Google's managed Apache Airflow. Composer is your workflow orchestrator. It will:

Schedule our Spark job to run at specific times (e.g., hourly).

Trigger the Serverless Spark job.

Monitor its execution.

Handle retries if something goes wrong.

## Bloque `cmeas7qbl02b0347hnckk74wp`

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `6713ddef36d92271` | Provenance: `visible_rise_state_not_full_coverage`

In this scenario, we save the processed data back to Apache Iceberg on Cloud Storage is to maintain a flexible, open-source data asset, which avoids vendor lock-in and allows different programs to use it, not just BigQuery. It is important to remember that this decoupled architecture is just one of many valid patterns; sinking directly to a BigQuery table is also a highly effective strategy,  especially when that's where you plan to do all your analysis.

## Bloque `cmdd45qhv01jf347a6n7nkoui`

Setting up the environment

## Bloque `cmdcvykyk062j07l6dfbz5t7d`

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click each tab to learn more.

## Bloque `cmdcvykyk062k07l6cuti48vl`

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

### Estado visible: ORCHESTRATION

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Create a Cloud Composer Environment.

From the console, search for 'Composer'.

Click 'Create Environment'.

Choose Composer version 3 (latest and recommended) and keep the default settings for now. It takes a few minutes to provision.

### Estado visible: PERMISSIONS

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Ensure your Composer service account has the necessary permissions to:

Read from the input Cloud Storage bucket (Storage Object Viewer).

Write to the output BigQuery table (BigQuery Data Editor, BigQuery User).

Submit Dataproc Serverless jobs (Dataproc Editor, Dataproc Worker).

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `fbdb05c44ef1a730` | Provenance: `visible_rise_state_not_full_coverage`

(Optional but recommended) Set up a Persistent History Server to view Spark job logs and metrics
(opens in a new tab)
. -

Ensure the project's service account has permission to access the bucket objects or data source where the ingested data will come from.

### Estado visible: ADDITIONAL SETUP

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Create a Cloud Storage bucket for your input data and your PySpark script.

Create a BigQuery dataset where the processed data will be loaded.

Setup VPC network
(opens in a new tab)

## Bloque `cmdd4ox03003u07b3ddk0a7m9`

The PySpark script

The PySpark script in this demo is designed to run as a batch job. Its purpose is to analyze data to find the 20 most popular items in each city based on sales from the last hour. The process can be broken down into four main stages: initial configuration, data ingestion, data transformation, and landing the data to a data sink.

Click the button and learn more

## Bloque `cmdcvynnu041b07j0bp0834ju`

Stage 1: Initial Configuration

### Estado visible: Stage 1: Initial Configuration

Stage 1: Initial Configuration

Before processing any data, the script defines a crucial configuration section. This block acts as a set of instructions, telling Spark exactly where to find the necessary tools and data.

It defines the Cloud Storage paths for the Apache Iceberg and BigQuery JAR files, which are essential drivers that allow Spark to communicate with these services.

It sets up properties for a BigQuery Metastore Catalog, which lets Spark understand the structure and location of the Iceberg tables.

It specifies the full names of the input tables (orders and order_items) and the output table where the final results will be stored.

## Bloque `cmdd4wi9e007h07cwgzq687oe`

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `0c4fa25c61f0564c` | Provenance: `visible_rise_state_not_full_coverage`

# --- Configuration ---
# Define your GCS paths for the Iceberg and BigQuery jars
ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-path>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"
ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties
CATALOG_NAME = "bqms"
CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"
CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"
WAREHOUSE_PATH = "gs://<your-bucket-name>/warehouse"
GCP_PROJECT = "<your-project-name>"
GCP_LOCATION = "<your-region>"

# Input and output table names
INPUT_ORDERS_TABLE = f"{CATALOG_NAME}.ecommerce.orders"
INPUT_ORDER_ITEMS_TABLE = f"{CATALOG_NAME}.ecommerce.order_items"
OUTPUT_TABLE = f"{CATALOG_NAME}.ecommerce.top_20_items_per_city_recent"

## Bloque `cmdcvyoq700ir07jzb5dwbzub`

Click the button and learn more.

## Bloque `cmdcvyoq700is07jz3zfd5idn`

Stage 2: Data Ingestion

### Estado visible: Stage 2: Data Ingestion

Stage 2: Data Ingestion

Next, the script sets up a SparkSession, the entry point for Spark functionality.

This session is specifically configured to interact with Apache Iceberg tables managed by the BigQuery Metastore, allowing Spark to read data from Iceberg tables in Cloud Storage.

The script then ingests the source data by creating temporary SQL views from the ecommerce.orders and ecommerce.order_items tables.  This approach makes the data available for SQL queries without loading it all into memory at once.

## Bloque `cmdd5fgk501mh347apc2v5ceg`

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `875dd1275c63a9f5` | Provenance: `visible_rise_state_not_full_coverage`

# --- SparkSession Initialization ---
spark = (
 SparkSession.builder.appName("Top20ItemsPerCityLastHourSQL")
 .config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")
 .config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)
 # ... other configurations
 .getOrCreate()
)

# --- Register Base Tables as Temporary Views for Spark SQL ---
spark.sql(f"""
 CREATE TEMPORARY VIEW orders_view AS
 SELECT ... FROM {INPUT_ORDERS_TABLE}
""")

spark.sql(f"""
 CREATE TEMPORARY VIEW order_items_view AS
 SELECT ... FROM {INPUT_ORDER_ITEMS_TABLE}
""")

## Bloque `cmdcvypx6062o07l64wgg7rcp`

Click the button and learn more.

## Bloque `cmdcvypx6062p07l6eqcb3mse`

Stage 3: Data Transformation

### Estado visible: Stage 3: Data Transformation

Stage 3: Data Transformation

Here, the core business logic transforms raw data into valuable insights using a series of Spark SQL queries.

Join and Filter: The first query joins the orders_view and order_items_view and filters them to include only orders from the last hour.

Aggregate: The next query calculates the total quantity sold for each item within each city using SUM() and GROUP BY.

Rank: A window function, ROW_NUMBER(), is used to rank items within each city based on sales. The PARTITION BY delivery_city clause ensures the ranking is done independently for each city.

Final Selection: The last query filters the ranked data to select only the top 20 items for each city.

## Bloque `cmdd5ix0e01nw347a8eqt49d7`

# Step 1: Join orders_view and order_items_view and filter for recent orders
spark.sql(f"""
 CREATE TEMPORARY VIEW joined_recent_orders_items_view AS ...
""")

# Step 2: Aggregate item sales per city
spark.sql(f"""
 CREATE TEMPORARY VIEW item_sales_per_city_view AS ...
""")

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `8d98ba2a56f319af` | Provenance: `visible_rise_state_not_full_coverage`

# Step 3: Rank items within each city
spark.sql(f"""
 CREATE TEMPORARY VIEW ranked_items_view AS ...
""")

# Step 4: Filter for top 20 ranked items and get final DataFrame
top_items_per_city_df = spark.sql(f"""
 SELECT ... WHERE rank <= 20
""")

## Bloque `cmebucu9h059t07gyha5b05o4`

The video below is a deeper dive into the transformations used for this demo.

Click the play button to watch the video.

## Bloque `cmhp1cgzq00k1079ng0j85s3k`

Note: All code in the videos can be found on this page and the video screen may be expanded to view smaller text.

## Bloque `cmhp17fv503ux08er6b2r7h82`

*(sin texto visible)*

## Bloque `cmdcvyr0v00iv07jzhqig9wwl`

Transcript

### Estado visible: Transcript

Transcript

Now, let's focus on the data transformation process where you'll define the business logic and the job using Spark SQL. In this first code block, the data is being fetched and stored in Spark views.

This first transformation filters the data for last hour and joins the orders with order items.

The second transformation performs an aggregation by grouping the data by delivery city and order item ID. This gives you a list of all the items and quantities that were ordered in the last hour.

The third transformation creates a rank mechanism using the rank functionality in Spark.

Now your result is available. So, with the fourth and final transformation, you just filter out any record which has ranked under 20, which leaves you with the top 20 records.

Once your processed data set is ready, you can write the DataFrame to the output table location and store the data in your data sink.

## Bloque `cmdcvyr0v00iu07jzai0meamz`

Click the button and learn more.

## Bloque `cmebud9xu038s347glt8l1mf9`

Stage 4: Land to a Data Sink

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `f44f65244a8e0be6` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: Stage 4: Land to a Data Sink

Stage 4: Land to a Data Sink

Finally, the script saves the transformed results.

The top_items_per_city_df DataFrame is written to a new destination Iceberg table.

The .createOrReplace() command ensures that each hourly run provides a fresh, complete dataset, overwriting the previous one.

This makes the data ready for downstream applications, such as a website's "trending" section or an analyst's dashboard

## Bloque `cmdd5mw6l01pb347aveh5b100`

# --- Write Results to a New Iceberg Table ---
top_items_per_city_df.writeTo(OUTPUT_TABLE) \
 .using("iceberg") \
 .createOrReplace()

# Stop the SparkSession (essential for standalone scripts)
spark.stop()

## Bloque `cmdcvys90062r07l6gkyhg9m7`

Click the button below for the full PySpark code used in the demo.

## Bloque `cmdcvys90062s07l6eqh51rak`

Example PySpark code

### Estado visible: Example PySpark code

Example PySpark code

import datetime

from pyspark.sql import SparkSession

from pyspark.sql.functions import col, current_timestamp, lit, expr

# --- Configuration ---

# Define your GCS paths for the Iceberg and BigQuery jars

ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-path>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"

ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties

CATALOG_NAME = "bqms"

CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"

CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"

WAREHOUSE_PATH = "gs://<your-bucket>/warehouse"

GCP_PROJECT = "<your-project-name>"

GCP_LOCATION = "<your-region>"

# Input and output table names

INPUT_ORDERS_TABLE = f"{CATALOG_NAME}.ecommerce.orders"

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `96d3d7e2de3f14f9` | Provenance: `visible_rise_state_not_full_coverage`

INPUT_ORDER_ITEMS_TABLE = f"{CATALOG_NAME}.ecommerce.order_items"

OUTPUT_TABLE = f"{CATALOG_NAME}.ecommerce.top_20_items_per_city_recent"

# --- SparkSession Initialization ---

# Create a SparkSession with the necessary Iceberg and BigQuery configurations.

# This block is essential when running as a standalone Python script via spark-submit.

spark = (

SparkSession.builder.appName("Top20ItemsPerCityLastHourSQL")

.config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")

.config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.catalog-impl", CATALOG_BIGQUERY_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.warehouse", WAREHOUSE_PATH)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_project", GCP_PROJECT)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_location", GCP_LOCATION)

.config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

.getOrCreate()

)

spark.sparkContext.setLogLevel("WARN")

# --- Register Base Tables as Temporary Views for Spark SQL ---

spark.sql(f"""

CREATE TEMPORARY VIEW orders_view AS

SELECT

id AS order_id,

delivery_city,

created_at

FROM

{INPUT_ORDERS_TABLE}

""")

spark.sql(f"""

CREATE TEMPORARY VIEW order_items_view AS

SELECT

order_id,

id as item_id,

1 as quantity -- Assuming quantity is always 1 as per original script

FROM

{INPUT_ORDER_ITEMS_TABLE}

""")

# --- Find Top 20 Items per City using Spark SQL - Broken Down Steps ---

# Step 1: Join orders_view and order_items_view and filter for recent orders

spark.sql(f"""

CREATE TEMPORARY VIEW joined_recent_orders_items_view AS

SELECT

o.order_id,

o.delivery_city,

o.created_at,

oi.item_id,

oi.quantity

FROM

orders_view o

JOIN

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `4208821aee3524b0` | Provenance: `visible_rise_state_not_full_coverage`

order_items_view oi ON o.order_id = oi.order_id

WHERE

o.created_at >= (TIMESTAMP '2025-06-23 10:55:00' - INTERVAL 1 HOUR)

""")

# Step 2: Aggregate item sales per city

spark.sql(f"""

CREATE TEMPORARY VIEW item_sales_per_city_view AS

SELECT

delivery_city,

item_id,

SUM(quantity) AS total_quantity_sold

FROM

joined_recent_orders_items_view

GROUP BY

delivery_city,

item_id

""")

# Step 3: Rank items within each city

spark.sql(f"""

CREATE TEMPORARY VIEW ranked_items_view AS

SELECT

delivery_city,

item_id,

total_quantity_sold,

ROW_NUMBER() OVER (PARTITION BY delivery_city ORDER BY total_quantity_sold DESC) as rank

FROM

item_sales_per_city_view

""")

# Step 4: Filter for top 20 ranked items and get final DataFrame

top_items_per_city_df = spark.sql(f"""

SELECT

delivery_city,

item_id,

total_quantity_sold

FROM

ranked_items_view

WHERE

rank <= 20

""")

# --- Write Results to a New Iceberg Table ---

top_items_per_city_df.writeTo(OUTPUT_TABLE) \

.using("iceberg") \

.createOrReplace()

# Stop the SparkSession (essential for standalone scripts)

spark.stop()

## Bloque `cmdcvywuy00j307jzhy7oe4rz`

Watch the video below to see how this code is implemented to execute a simple batch pipeline using Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1buap03wh08erfx470s3q`

*(sin texto visible)*

## Bloque `cme1jb63w00td07geaexd8byl`

Transcript

### Estado visible: Transcript

Transcript

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `fde9b5866d115f16` | Provenance: `visible_rise_state_not_full_coverage`

In this demo, we'll execute a simple Spark batch job on Serverless for Apache Spark for data ingestion with Cloud Composer. As a refresher, Cymbal Superstore is using Serverless for Apache Spark to run their batch workloads. They want to analyze the highest-selling products on an hourly basis to advertise the product in their trending section. They need a way to automatically trigger the batch workload every hour. This is a simple use case where Cloud Composer integration with Serverless for Apache Spark can help by automatically triggering the batch job for last-hour aggregation every hour.

Make sure you have selected the right project where the data is stored. Go to Buckets and filter on the bucket name. Let's go inside this bucket and see how our data is being stored. This is your warehouse directory where the Iceberg tables are reading data from. And this is the database where your Iceberg table is stored.

The information here includes tables, distribution centers, events, invalid event data, order items, and orders payments, and many more. For the current problem at hand, we need to join the order items and orders tables to get the required results.

Let's look at how we can run a job for this PySpark logic. Then we can upload this to Serverless for Apache Spark and submit a job. In order to run as a batch job, you need to provide the Iceberg Spark runtime JAR and the Iceberg BigQuery catalog JAR. You can download and upload these JARs from Google Cloud-specified locations to your own buckets, and then specify this path when submitting your batch job using the gcloud CLI.

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `3be57baa677414de` | Provenance: `visible_rise_state_not_full_coverage`

Here, I have submitted a job to run the logic that I've added. I have specified a network and a region where I want to run this job, and I have provided the paths of these JARs. The version that I'm going to use for Serverless for Apache Spark is 2.2. Let's run this command to submit this job.

We get a message in the CLI that the batch job has been submitted, so this verifies our logic works.

Now let's take a look at this batch job. Here it is, and the job is currently running. Once you have verified that your batch job is right and the Python code that you have uploaded is correct, you can now focus on the real case where you want to schedule this job and run it on an hourly basis. This can be done using Cloud Composer. You'll dive deeper into Cloud Composer later in this course.

## Bloque `cmdcvzbmc003y07ay3jy741dw`

gcloud CLI commands

First, you need to set environment variables for the required JAR files.  This makes the final command cleaner and easier to manage.

## Bloque `cmdd6gocy000w078tah44b1l7`

# Set environment variables for the JAR file paths
export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket>/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar
export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

## Bloque `cmdcvzcec004807bt0u0xggpn`

After setting the variables, you use the following command to submit the batch job. This example is adapted from the demo execution steps.

## Bloque `cmdd6gqle000o07c3cwl4h282`

gcloud dataproc batches submit pyspark top_items_aggregator_job.py \
 --project=<your-gcp-project-id> \
 --region=<your-region> \
 --version=2.2 \
 --network=<your-vpc-network> \
 --deps-bucket=gs://<your-staging-bucket> \
 --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `22c6bb212ad47f45` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmdd6ji1m008w07hr0sdcfozg`

Click the button below and learn more.

## Bloque `cmdd6ji1m008x07hreum7fkz3`

The gcloud Flags

### Estado visible: The gcloud Flags

The gcloud Flags

gcloud dataproc batches submit pyspark: This is the core command that tells Google Cloud you want to run a PySpark script as a serverless batch job.

top_items_aggregator_job.py: This is the name of your Python script that contains the Spark logic.

--region: Specifies the Google Cloud region where the job will run.

--version: Sets the Dataproc runtime version for the Spark job.

--network: Defines the VPC network the job will use for communication.

--deps-bucket: A Cloud Storage bucket used for staging job dependencies.

--jars: This crucial flag provides the paths to the necessary JAR files that allow Spark to interact with Iceberg and BigQuery.

## Bloque `cmdcvzf7g003q069u7kv00kpw`

For more information on the specific gcloud CLI commands used, check out the official documentation
(opens in a new tab)
 for running an Apache Spark batch workload.

## Bloque `cmdcvz6w9003z07ar5bw326dy`

*(sin texto visible)*

## Bloque `cmfq2iwop00pe07hwbq1w6vfc`

Review

A PySpark script follows a logical flow: configuration, ingestion, transformation, and sink.

During which of these stages is the core business logic, such as joining tables, grouping data, and ranking results using SQL queries, actually performed?

Click the button that has the correct response to the question above.

## Bloque `cmfq2iwkw002i07g0atq25h0r`

Configuration
Ingestion
Transformation
Sink

### Estado visible: Configuration

Configuration

The configuration stage only sets up paths and properties, like .jar file locations.

Ingestion
Transformation
Sink

### Estado visible: Ingestion

Configuration
Ingestion

### [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `c4d63e4c04e7c0d8` | Provenance: `visible_rise_state_not_full_coverage`

The ingestion stage reads the source data and registers it as temporary views, but doesn't transform it.

Transformation
Sink

### Estado visible: Transformation

Configuration
Ingestion
Transformation

Correct! The transformation stage is where the core business logic is applied.

After data is read (ingestion), spark.sql() is used to run JOIN, GROUP BY, ROW_NUMBER(), and other operations to reshape the data into the desired output.

Sink

### Estado visible: Sink

Configuration
Ingestion
Transformation
Sink

The sink stage simply writes the final transformed DataFrame to its destination.

Imagen visible: `images/0311d73860ddeefc.png`
Descripción:

Imagen visible: `images/0c216335ee12f7f1.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 10. Optimize batch pipeline performance (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800

### [page] Design and build batch data pipelines - Optimize batch pipeline performance | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `9a3264cfb3cc6fa0` | Provenance: `extracted_page`

# Design and build batch data pipelines - Optimize batch pipeline performance | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [recovered_html_bundle] html_bundle: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c67f2b3cc486619d` | Provenance: `visible_rise_state_not_full_coverage`

In addition, you've also got the Spark UI. It's a handy feature in Dataproc that gives you a really straightforward way to keep an eye on your jobs and debug them. Right now, only one application has been run: 'top 20 items per City'. Last SQL. That's the PySpark job we ran in a previous demo. Click "View Details," which will open different tabs with all the related data. Let's take a quick tour.

First up is the jobs tab. Think of a job as just a high-level task that runs a bunch of commands. Here, it shows that everything worked. If something had failed, you'd see an indication of that, and you could dig into the details right here. For instance, let's check out this job. It was successful. When I click to view the details, it shows me the different stages. Stages are basically the steps inside your job. This one only has one stage. A single job can have several stages, so this is where you could figure out if an error happened in a specific one.

In the Stages tab, you'll see an overview of all the stages from all your jobs to check for any failures.

The Environment tab is where you'll find all the configuration settings and context for the Spark job. These are all the properties that were used to run our job on Dataproc Serverless. It's a good place to double check if your configs are correct. And yeah, there are a lot of them.

You can also review the executors. An executor is pretty much a worker node that's in charge of running a task. It looks like almost 490 executors were used here, and they all worked just fine. So that's good.

### [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `1630017dec767721` | Provenance: `visible_rise_state_not_full_coverage`

Finally, there's the SQL and DataFrame tab. This one tells you about the RDD that was created while the job was running. If we look at one, for example, it shows the logical plan and RDD, which isn't super helpful on its own. Going back to the SQL DataFrame main page, click on "View Details" for the last completed query. Here's where you find the main logic. It's taking data from e-commerce orders, joining it with e-commerce items, and then grabbing the top 20 items per hour. This can be really useful for debugging too.

To view overall metrics beyond a specific batch job, use Metrics Explorer in the Cloud Console. Before you begin, ensure the Cloud Monitoring API is enabled for your project and that you have the required permissions to view metrics.

Inside Metrics Explorer, Dataproc gives you all the standard Spark metrics right out of the box, so everything from driver and executor metrics to system metrics is already enabled by default for any batch job. To find out how much CPU time my executor used, copy the explorer name, create a metric, and then under active resources, go to Dataproc batch and click on "Executor CPU time."

Right now, it'll show the executor CPU time for everything. You can narrow it down to the last 30 minutes. This is the whole executor CPU time.

To filter the metric to a single job, grab the batch ID, add a filter as "batch ID," then paste in the batch ID number. The results show that it took some time, so the executors were definitely working.

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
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

### [rise_deep_observation] Observación: 592800
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592800
ID: `c319944939055ef7` | Provenance: `visible_rise_state_not_full_coverage`

Coming up next, you'll get hands-on practice applying what you've learned by building a simple batch data pipeline using either Serverless for Apache Spark or Dataflow.  Choose the best tool that works for your use case or get practice with both.  As a data engineer, it's your choice!

Imagen visible: `images/28b7d7352a5359bd.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 11. Use Serverless for Apache Spark to Load BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/53/labs/592801

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `5847ad7766dd59ae` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/53/labs/592801

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `4d1db993dde439c2` | Provenance: `extracted_page`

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

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `753546f8161d5964` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `b0663f9fa4360812` | Provenance: `extracted_page`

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

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `77770a5dd6614ffd` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `dda41bfc9e2a7cd4` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592801
ID: `601caaf7adb490f1` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 12. Build a Simple Batch Pipeline with Dataflow Job Builder UI (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/53/labs/592802

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `a545f45345b74fd2` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/53/labs/592802

#### Checkpoints

Build and launch the Dataflow job

Check my progress

/ 30

Monitor the Dataflow job

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 40

Build and launch the Dataflow job

Check my progress

/ 30

Monitor the Dataflow job

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Welcome to your first batch data pipeline with Google Cloud's **Dataflow job builder**! This tool provides a user-friendly, form-based interface to build data processing jobs without writing complex code.

In this introductory lab, you'll build a simple but powerful pipeline to process financial data. You'll configure the job to read a CSV file of loan applications from a Cloud Storage bucket, filter the data to isolate only the "Approved" loans for a report, and load the clean, filtered results into a new BigQuery table for analysis. This is a fundamental pattern for many data engineering tasks.

---

## Objectives

In this lab, you'll learn how to:

- Build a simple batch data pipeline using the Dataflow job builder UI.
- Configure a pipeline to read CSV data from Cloud Storage.
- Use the **Filter (Python)** transform with a simple one-line expression to select specific records.
- Configure a sink to automatically create and write to a new BigQuery table.
- Execute and monitor the Dataflow job and verify the results in BigQuery.

---

## Setup and requirements

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `2c7fc95041050766` | Provenance: `extracted_page`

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

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `4bc45a8adec30ca2` | Provenance: `extracted_page`

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

---

## Your lab environment

When you begin this lab, a script runs to automatically provision the necessary infrastructure. The following have been created for you:

- **Project ID** =
- **Region** =
- **Two Cloud Storage buckets**:
  1. An **input bucket** (gs://-input-bucket) to store the raw source data file.
  2. A **staging bucket** (gs://-staging-bucket). This location is a **mandatory requirement** for the Dataflow service to store temporary files.
- **A raw data file**: A **1,000-record CSV file** (`source/loan_applications.csv`) containing mock financial data has been uploaded to the input bucket.

---

## Task 1. Explore your environment

First, confirm that your lab resources were created correctly and preview the source data.

### Confirm the Cloud Storage buckets

1. In the Google Cloud Console, use the **Navigation menu** (☰) to go to **Cloud Storage > Buckets**.
2. Confirm that you see two buckets listed, with suffixes `-input-bucket` and `-staging-bucket`.

### Preview the raw data and enable APIs

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `0a5c8a431540dc7e` | Provenance: `extracted_page`

1. Click the **Activate Cloud Shell** icon () in the top-right corner of the console.
2. Run the following command to view the header and the first 5 records of the loan application data.
   gcloud storage cat gs://{{{project\_0.project\_id|Project\_ID}}}-input-bucket/source/loan\_applications.csv | head -n 6
3. Run the following command in Cloud Shell to enable the **Dataflow and BigQuery APIs**:
   gcloud services enable dataflow.googleapis.com bigquery.googleapis.com
4. Run the following commands in Cloud Shell to instantiate and authorize the Dataflow Service Agent permissions:
   # Generate Dataflow service identity account
   gcloud beta services identity create --service=dataflow.googleapis.com --project={{{project\_0.project\_id|Project\_ID}}}
   # Wait for the account to propagate across IAM directory servers
   sleep 15
   # Retrieve project identity details
   PROJECT\_NUMBER=$(gcloud projects describe {{{project\_0.project\_id|Project\_ID}}} --format="value(projectNumber)")
   # Assign necessary security roles
   gcloud projects add-iam-policy-binding {{{project\_0.project\_id|Project\_ID}}} \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/iam.serviceAccountUser"

---

## Task 2. Build and launch the Dataflow job

Now you'll use the Dataflow job builder's form-based interface to configure and launch your first pipeline.

1. In the Google Cloud Console, navigate to **Dataflow** > **Jobs**.
2. Click **+ Create Job from Builder**.

### Step 1: Configure Job Details and Source

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `23bf4b22a42668cf` | Provenance: `extracted_page`

1. **Job name**: `filter-approved-loans`
2. **Job type**: Select **Batch**.
3. In the **Sources** section, fill out the **New source** form:
   - **Source name**: `read_loan_applications`
   - **Source type**: Select **CSV from Cloud Storage**.
   - **Cloud Storage path**: Click **Browse**. Navigate to and select the source file: gs://-input-bucket/source/loan\_applications.csv.
   - Click **Done**.

### Step 2: Configure the Filter Transform

This transform will inspect each row and only allow rows that match a specific condition to continue through the pipeline.

1. In the **Transforms** section, click **Add a transform**.
2. Fill out the new transform form:
   - **Transform name**: `filter_for_approved`
   - **Transform type**: From the dropdown, select **Filter (Python)**.
   - In the **Python expression** text box, enter the following one-line expression to select only the rows where the `status` column is 'Approved':
     status == 'Approved'
   - **Source**: Ensure `read_loan_applications` is selected.
   - Click **Done**.

### Step 3: Configure the BigQuery Sink

The sink is the final destination for your processed data. You'll configure it to create a new table in BigQuery for your filtered results.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `c4705c0f28b318a6` | Provenance: `extracted_page`

1. In the **Sinks** section, a default "New sink" form will be present. Configure it as follows:
   - **Sink name**: `write_to_bigquery`
   - **Sink type**: Select **BigQuery Table**.
   - Select **Create new table**.
   - Click **Browse** then click the project name.
   - **Dataset**: Create a new dataset by entering `loan_data`.
   - For **Data location**, select **US (multiple regions in United States)** (or your lab assigned region), then click **Create dataset**.
   - **Table**: Enter `approved_loans`.
   - **Input step for the sink**: From the dropdown, select `filter_for_approved`.
   - Click **Done**.

### Step 4: Configure Runtime Options and Run

1. At the bottom of the page, expand the **Dataflow Options** section.
2. Make sure the **Regional endpoint** is set to the lab specified region.
3. For **Temporary location**, click **Browse**, navigate to your staging bucket (`...-staging-bucket`), and click **Select**.
4. Scroll down to the **Worker region** field and set it to the lab specified region.
5. Uncheck the **Use default machine type** checkbox.
6. Under the machine configurations that appear, update the following:

- **Series**: Select **E2**.
   - **Machine type**: Select **e2-standard-2**.
7. Click **Run job**.

> [!NOTE]
   > The total wait time for the job to complete is typically **5 to 10 minutes**:
   >
   > - **Queued / Starting**: Usually takes 2–3 minutes to provision the Launcher and Worker VMs.
   > - **Running**: Takes another 3–5 minutes to actually process the data and write it to BigQuery.
   >   Once the job finishes, the status will update to **Succeeded**!

Click **Check my progress** to verify the task.
Build and launch the Dataflow job

---

## Task 3. Monitor the Dataflow job

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `bbadc4d6be410c02` | Provenance: `extracted_page`

1. You'll be taken to the **Jobs** page. Click on your `filter_approved_loans` job to view its details. You can monitor progress via the Job Logs and see job steps via a table view or graph view, as well as see the running logs as your pipeline runs.
2. The job will take approximately **10 minutes** to provision resources and process the data. Wait for the **Job status** to show **Succeeded**.

Click **Check my progress** to verify the task.
Monitor the Dataflow job

---

## Task 4. Verify the results in BigQuery

Now, confirm that your filtered data landed in the correct BigQuery table.

1. In the Google Cloud Console, navigate to **BigQuery**.
2. In the Explorer panel, find your project, expand it, and you should see the new `loan_data` dataset. Expand the dataset to find the `approved_loans` table.
3. Click the table name and then select the **Query** tab.
4. Run the following query to count the filtered records:
   SELECT count(\*) as total\_records FROM `{{{project\_0.project\_id|Project\_ID}}}.loan\_data.approved\_loans`;
   The count should be about 330 records.
5. Next, run a query to view a sample of the data to confirm that all records have the 'Approved' status.
   SELECT \* FROM `{{{project\_0.project\_id|Project\_ID}}}.loan\_data.approved\_loans` LIMIT 10;

Click **Check my progress** to verify the task.
Verify the results in BigQuery

---

## Congratulations!

You've successfully built and tested your first batch data pipeline using the Dataflow job builder!

You used the form-based job builder UI to read a CSV file, apply a simple filter to isolate approved loan applications, and create a new BigQuery table with the results. This is a foundational skill for building more complex data processing solutions on Google Cloud.

#### Next steps / Learn more

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `dbe6d47dff47237e` | Provenance: `extracted_page`

- Now that you've mastered a simple pipeline, you're ready for a more advanced challenge. Try the next lab in this series: **Validate Data Quality in a Batch Pipeline with Dataflow job builder**, where you'll learn to use custom Python functions and handle data errors.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 13. Batch data validation and cleansing (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803

### [page] Control data quality in batch data pipelines - Batch data validation and cleansing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `521bda58723f1fd6` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Batch data validation and cleansing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `6bc1908afd442362` | Provenance: `recovered_local_resource`

## Batch data validation and cleansing

Batch data validation and cleansing

Control data quality in batch data pipelines

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

Transcript

Data validation

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `855b6430f523c534` | Provenance: `recovered_local_resource`

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Managing validation - a side by side comparison

Feature

Dataflow (Apache Beam)

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `24a73db48f1bc382` | Provenance: `recovered_local_resource`

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

Technical resources

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

Templates and job builder for data quality

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

Dataflow: Using the job builder UI and templates

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

•

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `f33fff2c60e158a0` | Provenance: `recovered_local_resource`

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

Serverless for Apache Spark: Using templates

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

•

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `90a47b723faf4483` | Provenance: `recovered_local_resource`

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
    source_df=raw_transactions_df, 
    not_null_cols=["transaction_id", "customer_id"],
    valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `594d09ee16942c7f` | Provenance: `recovered_local_resource`

Click the button that has the correct response to the question above.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Batch data validation and cleansing

Control data quality in batch data pipelines

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

Transcript

Data validation

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `01c537d152299af1` | Provenance: `recovered_local_resource`

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Managing validation - a side by side comparison

Feature

Dataflow (Apache Beam)

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `db0b84ea9d00f681` | Provenance: `recovered_local_resource`

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

Technical resources

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

Templates and job builder for data quality

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `cc7781ce5ee57815` | Provenance: `recovered_local_resource`

Dataflow: Using the job builder UI and templates

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

•

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

Serverless for Apache Spark: Using templates

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `7a1506b4067cdf61` | Provenance: `recovered_local_resource`

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

•

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
    source_df=raw_transactions_df, 
    not_null_cols=["transaction_id", "customer_id"],
    valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

### [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `ddf5958c1ed5d991` | Provenance: `recovered_local_resource`

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

Click the button that has the correct response to the question above.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `c67aadb7dc3e6461` | Provenance: `visible_rise_state_not_full_coverage`

# Batch data validation and cleansing

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
Identificador Rise: `3aeyZ0838KriPFb92Hqw-906lC__uMHG`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7g9ey9024b07jgddizavvg`

Control data quality in batch data pipelines

## Bloque `cmf7g9ey9024c07jg26o74xvg`

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

## Bloque `cmf7g9ey9024d07jg8bubc7p3`

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

## Bloque `cmf7g9ey9024e07jgdqnx2l68`

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

## Bloque `cmhp1mnos05qr07i46p72c7zw`

*(sin texto visible)*

## Bloque `cmfvjb7ru02i607m7c8q4b7bu`

Transcript

### Estado visible: Transcript

Transcript

Welcome to data quality in batch data pipelines. module three of the build batch data pipelines course. This module is divided into three lessons.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `6a9a0d540b38b0e5` | Provenance: `visible_rise_state_not_full_coverage`

In lesson 1, you will implement robust data, validation, and error handling directly within your batch pipelines to control data quality. Then, in lesson two, you'll design pipelines that can handle changes to data structure without breaking. And finally, in lesson three, you'll apply scalable strategies to identify and remove duplicate records.

In this module, you shift your focus from speed and scale to accuracy and reliability. Let's dive in.

## Bloque `cmf7gd31s004d07f86fdx6bkf`

Data validation

## Bloque `cmdjdfgv9002407gkeje10syr`

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

## Bloque `cmeunpxd304ir07jh16xec53l`

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

## Bloque `cmeunpx8w00bp07hoevko7u60`

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

## Bloque `cmeunhd9700a507g0bvd7at1v`

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

## Bloque `cmeunsw7d012h347g45zey2x3`

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

## Bloque `cmdkj5iu603zz07hy6bghhr79`

Click to flip

Completeness

Click to flip

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `101319703f2f3042` | Provenance: `visible_rise_state_not_full_coverage`

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 0

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 1

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 2

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 3

Click to flip

Completeness

Click to flip

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `b745e78ef721096d` | Provenance: `visible_rise_state_not_full_coverage`

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 4

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 5

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

## Bloque `cmdm5jjza001g0798chsc63kp`

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `944fa15054a83f4a` | Provenance: `visible_rise_state_not_full_coverage`

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1ofxs05re07i4dkszejr3`

*(sin texto visible)*

## Bloque `cmg77m6da0bpa07ofags2g1k2`

Transcript

### Estado visible: Transcript

Transcript

Cymbal Superstore's raw and global billing data is inherently messy. A single malformed record could cause the entire process to fail. For example, an incorrect data type, such as a string in a numerical field, would cause all mathematical operations to fail, crashing. The pipeline transforms cannot parse unexpected date formats, such as a regional format instead of a required standard, which would cause a fatal processing error.

And if a name with international characters is saved with the wrong text encoding, it will lead to data corruption and potential read failures. This would delay critical financial reporting and require constant manual intervention to build resilient pipelines. You must programmatically validate your data and gracefully handle errors.

We will implement the dead-letter queue (DLQ) pattern. Instead of halting the pipeline, we will route invalid records to a separate storage location, such as a dead-letter table in BigQuery or a bucket in Cloud Storage for later analysis. This ensures the main pipeline can complete successfully with only clean data, while preserving invalid records for accountability and debugging.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `d07896c53215346c` | Provenance: `visible_rise_state_not_full_coverage`

Dead-letter queues are a design pattern that describes what you want to do, and data processing engines, like Dataflow and Dataproc Serverless for Spark, provide the tools to easily implement the pattern. In Dataflow, a DLQ is executed using a ParDo transform with tagged side outputs.

ParDo stands for "parallel do," and its job is to perform a parallel operation on every single element in your dataset. You might use it to extract certain fields from a set of raw input records or convert raw input into a different format. You might also use ParDo to convert processed data into an output format, like table rows for BigQuery or strings for printing. When you apply a ParDo transform, a custom function known as a "Do function" processes each individual record. Your Do function code must be fully serializable, idempotent, and thread-safe.

In this example, we're just counting the number of words in a line and returning the length of the line. Transformations are always going to work on one element at a time here. Valid records are directed to the main output, while invalid records are sent to a specially designated side output. This method is highly efficient, processing data in a single pass, which is crucial for optimizing batch pipeline performance.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `54285200470c81f6` | Provenance: `visible_rise_state_not_full_coverage`

In Dataproc Serverless for Spark batch pipelines, the best way to validate data is through a declarative approach using the DataFrame API. This means you tell Spark what validation rules to apply, and it figures out the most efficient way. The key is to use Spark's built-in Spark SQL functions, which are highly optimized for performance. You should avoid Python user-defined functions (UDFs) or complex validation, as they significantly impact performance by forcing Spark to repeatedly convert data between its internal format and Python. The correct high-performance pattern is to use built-in Spark SQL functions.

You can create a new column in your DataFrame to store any error messages. Then, using functions like `when` and `array_union`, you can define multiple validation checks. This collects all errors for a given row into that new column, allowing you to easily split your DataFrame into clean, valid data and erroneous, invalid data for separate handling. This method ensures both high performance and accurate data quality in your batch pipelines.

## Bloque `cmdmzias8006b07ar50v0b5w6`

Managing validation - a side by side comparison

## Bloque `cmdm75qv000cs06i9evpjd6vn`

Feature

Dataflow (Apache Beam)

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `7f10b1180ca5ece5` | Provenance: `visible_rise_state_not_full_coverage`

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

## Bloque `cmdn0ex4n006m07c797apbyx3`

Technical resources

## Bloque `cmdjdfisq002i07eydyzg3ska`

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

## Bloque `cmf7gfmnf004s07b44fo38y8w`

Templates and job builder for data quality

## Bloque `cmf7gfc4e020207i1dk5218x7`

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

## Bloque `cmf7gfc4e020307i1594801wr`

Dataflow: Using the job builder UI and templates

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `50062711f9ef284f` | Provenance: `visible_rise_state_not_full_coverage`

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

## Bloque `cmf7gfc4e020507i1dqwe65ux`

•

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

## Bloque `cmf7gfc4e020407i1al4yenw0`

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

## Bloque `cmf7gfc4e020607i10s6dboim`

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

## Bloque `cmf7gfc4e020707i18kev5uhu`

Serverless for Apache Spark: Using templates

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `80504e98e46428a8` | Provenance: `visible_rise_state_not_full_coverage`

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

## Bloque `cmf7gfc4e020807i127k1a71v`

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

## Bloque `cmf7gfc4e020907i15if15gsh`

•

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

## Bloque `cmf7gfc4e020a07i13ix79oba`

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

## Bloque `cmf7gfc4e020b07i1cwec89dg`

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
 source_df=raw_transactions_df, 
 not_null_cols=["transaction_id", "customer_id"],
 valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `effbdc908b61eaa5` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7gfc1f004e07dndcs57ofm`

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

## Bloque `cmdjdfndn002r07ez46cw8na6`

*(sin texto visible)*

## Bloque `cmfvgkynl00k607jd714agjkf`

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

Click the button that has the correct response to the question above.

## Bloque `cmfvgkyi0003407er0xchhq5o`

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

### Estado visible: Fail the entire pipeline on any error and alert the team.

Fail the entire pipeline on any error and alert the team.

Not quite. Halting a pipeline for individual bad records is inefficient and lacks the required resilience for large-scale batch processing.

Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

### Estado visible: Use a Dead Letter Queue to capture failed records for later analysis.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.

Correct. A DLQ is the industry-standard pattern that isolates invalid records, allowing the main pipeline to continue processing good data.

Write complex logic to attempt to correct all errors inline.

### [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `ac0daa552ddb2daa` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: Write complex logic to attempt to correct all errors inline.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

This is a high-risk approach. Attempting to auto-correct complex business rule violations can lead to silent data corruption. A DLQ is the safer, more robust pattern for handling such errors.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 14. Log and analyze errors (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804

### [page] Control data quality in batch data pipelines - Log and analyze errors | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `e9530c92eaf2b56b` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Log and analyze errors | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `7f794c29029bf3a9` | Provenance: `recovered_local_resource`

## Log and analyze errors

Log and analyze errors

Beyond routing

The DLQ pattern is about routing bad records. But, there's a complementary and equally important aspect: the logging and analysis of data quality issues. A DLQ tells you what failed, but effective logging tells you why and how often.

While a DLQ is essential for separating bad data, a mature data quality strategy also involves robust logging and analysis to identify trends and triage issues.

Simply routing records isn't enough; you need to understand the nature and volume of your data errors. This is where error logs and error tables come into play.

Click each button to expand the 2 items and learn more.

Error Logs (The "Why")
Error Tables (The "How Often")

Dataflow: using the job builder UI and templates

When you launch a Google-provided template, either through the job builder UI or the command line, you will get two outputs

1

The DLQ: the series of files containing the raw, problematic records.

2

The error log: the template logs detailed error messages to Cloud Logging
(opens in a new tab)
.

Each log entry includes the reason for the failure (e.g., "Failed to parse JSON" or "Field 'sale_amount' has an invalid value"), which is critical for debugging.

You can then create a log-based metric in Cloud Monitoring
(opens in a new tab)
 to count these specific errors and build an error table by sinking these logs to BigQuery, for example.

Serverless for Apache Spark: using templates

Serverless for Apache Spark automatically streams all driver and executor logs from your Spark application directly into Cloud Logging. A well-designed template leverages this integration for robust error analysis.

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `724676c2cd066b0c` | Provenance: `recovered_local_resource`

Instead of just silently filtering invalid records, a production-grade template is designed to be "loud" about its findings.

When the template's validation logic detects a bad record, it uses a logger to write a structured message to its standard output.

This message, containing details like the transaction_id and the specific error ("sale_amount cannot be negative"), becomes an "Error Log" entry in Cloud Logging.

This approach separates real-time debugging from long-term analytics:

1

DLQ: The DataFrame of invalid records is written to Cloud Storage, preserving the failed data.

2

Error log (in Cloud Logging): You can immediately go to the Logs Explorer in the Google Cloud console, filter for your batch job, and see the detailed, row-level error messages your template generated. This is your primary tool for troubleshooting a specific job run.

3

Error table (in BigQuery): As a final step, the template should also aggregate the errors from the DLQ DataFrame (e.g., count errors by type) and write this summary to a dedicated error table in BigQuery. This provides the "How Often" view for long term trend analysis and dashboarding.

By incorporating error logs in Cloud Logging and creating dedicated error tables, you move from simply handling bad data to actively monitoring and improving our data quality, one of your key responsibilities as a data engineer.

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Validate and cleanse with Serverless for Apache Spark

In the following demo, you'll cover the practical implementation of data validation and cleansing, which are two critical processes in data management to ensure data quality and reliability.

•

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `cddfd98e72e3e616` | Provenance: `recovered_local_resource`

Data validation is about ensuring data meets predefined rules and standards, like checking data types or formats.

•

Data cleansing is the process of identifying, correcting, and removing inconsistent or bad data.

Data cleansing process flow

Implementing a pipeline that automatically handles data quality issues can be broken down in five steps:

Click each button to expand the 5 items and learn more.

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

Implementation with PySpark functions

You'll need to use PySpark script to implement this logic. The script uses a combination of Spark's DataFrame API and built-in functions to apply the rules.

Watch the video below to see how data validation and cleansing are implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Key PySpark functions

•

when(): This is a conditional function used to apply a rule. For example,

when(isnull(col("created_at")), ...) checks if the created_at column is null.

•

trim(): A cleansing function that removes leading and trailing whitespace from a string column. This is used to fix data inconsistencies, such as an empty string that contains only spaces.

•

concat(): Used to build a new string by joining multiple values. In our case, we use it to add a validation error message to a new column for each rule a record fails.

•

filter(): This function is used to split the data. You can filter the DataFrame to keep only the valid records or only the invalid records.

Code from the demo video

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `f5c26714adad843a` | Provenance: `recovered_local_resource`

The following Python script reads data from the input Iceberg table, applies validation rules and cleansing logic, and separates valid from invalid records. Invalid records are enriched with a `validation_errors` column and written to a separate Iceberg table.

Click the button to expand the item and see the code used in the demo.

PySpark script for data validation and cleansing

For more details on how to manage Serverless for Apache Spark batch workloads using operators in Cloud Composer DAGs, check out the official documentation, Run Dataproc Serverless workloads with Cloud Composer.
(opens in a new tab)

Review

Which component is primarily used for long-term trend analysis and understanding systemic data quality problems by aggregating error information?

Dead Letter Queue (DLQ)

Error log (e.g., in Cloud Logging)

Data cleansing functions

Error table (e.g., in BigQuery)

SUBMIT

Incorrect

Error tables are structured to aggregate data quality issues, making them suitable for querying to understand trends, prioritize fixes, and identify systemic problems.

The DLQ is primarily for isolating and storing the raw, problematic records so the main pipeline can continue. While essential for not losing data, it's not structured for aggregated analysis.

Error logs provide detailed, event-level context for each failure, crucial for troubleshooting specific instances.

Data cleansing functions are used to correct or remove inconsistencies in the data, but they don't inherently provide aggregated error analysis.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Log and analyze errors

Beyond routing

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `3b0d367303ea3438` | Provenance: `recovered_local_resource`

The DLQ pattern is about routing bad records. But, there's a complementary and equally important aspect: the logging and analysis of data quality issues. A DLQ tells you what failed, but effective logging tells you why and how often.

While a DLQ is essential for separating bad data, a mature data quality strategy also involves robust logging and analysis to identify trends and triage issues.

Simply routing records isn't enough; you need to understand the nature and volume of your data errors. This is where error logs and error tables come into play.

Click each button to expand the 2 items and learn more.

Error Logs (The "Why")
Error Tables (The "How Often")

Dataflow: using the job builder UI and templates

When you launch a Google-provided template, either through the job builder UI or the command line, you will get two outputs

1

The DLQ: the series of files containing the raw, problematic records.

2

The error log: the template logs detailed error messages to Cloud Logging
(opens in a new tab)
.

Each log entry includes the reason for the failure (e.g., "Failed to parse JSON" or "Field 'sale_amount' has an invalid value"), which is critical for debugging.

You can then create a log-based metric in Cloud Monitoring
(opens in a new tab)
 to count these specific errors and build an error table by sinking these logs to BigQuery, for example.

Serverless for Apache Spark: using templates

Serverless for Apache Spark automatically streams all driver and executor logs from your Spark application directly into Cloud Logging. A well-designed template leverages this integration for robust error analysis.

Instead of just silently filtering invalid records, a production-grade template is designed to be "loud" about its findings.

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `891b4fd4da8c940d` | Provenance: `recovered_local_resource`

When the template's validation logic detects a bad record, it uses a logger to write a structured message to its standard output.

This message, containing details like the transaction_id and the specific error ("sale_amount cannot be negative"), becomes an "Error Log" entry in Cloud Logging.

This approach separates real-time debugging from long-term analytics:

1

DLQ: The DataFrame of invalid records is written to Cloud Storage, preserving the failed data.

2

Error log (in Cloud Logging): You can immediately go to the Logs Explorer in the Google Cloud console, filter for your batch job, and see the detailed, row-level error messages your template generated. This is your primary tool for troubleshooting a specific job run.

3

Error table (in BigQuery): As a final step, the template should also aggregate the errors from the DLQ DataFrame (e.g., count errors by type) and write this summary to a dedicated error table in BigQuery. This provides the "How Often" view for long term trend analysis and dashboarding.

By incorporating error logs in Cloud Logging and creating dedicated error tables, you move from simply handling bad data to actively monitoring and improving our data quality, one of your key responsibilities as a data engineer.

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Validate and cleanse with Serverless for Apache Spark

In the following demo, you'll cover the practical implementation of data validation and cleansing, which are two critical processes in data management to ensure data quality and reliability.

•

Data validation is about ensuring data meets predefined rules and standards, like checking data types or formats.

•

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `50cca7468eb8fcbf` | Provenance: `recovered_local_resource`

Data cleansing is the process of identifying, correcting, and removing inconsistent or bad data.

Data cleansing process flow

Implementing a pipeline that automatically handles data quality issues can be broken down in five steps:

Click each button to expand the 5 items and learn more.

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

Implementation with PySpark functions

You'll need to use PySpark script to implement this logic. The script uses a combination of Spark's DataFrame API and built-in functions to apply the rules.

Watch the video below to see how data validation and cleansing are implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Key PySpark functions

•

when(): This is a conditional function used to apply a rule. For example,

when(isnull(col("created_at")), ...) checks if the created_at column is null.

•

trim(): A cleansing function that removes leading and trailing whitespace from a string column. This is used to fix data inconsistencies, such as an empty string that contains only spaces.

•

concat(): Used to build a new string by joining multiple values. In our case, we use it to add a validation error message to a new column for each rule a record fails.

•

filter(): This function is used to split the data. You can filter the DataFrame to keep only the valid records or only the invalid records.

Code from the demo video

The following Python script reads data from the input Iceberg table, applies validation rules and cleansing logic, and separates valid from invalid records. Invalid records are enriched with a `validation_errors` column and written to a separate Iceberg table.

### [recovered_html_bundle] html_bundle: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `9bbfd39729b37192` | Provenance: `recovered_local_resource`

Click the button to expand the item and see the code used in the demo.

PySpark script for data validation and cleansing

For more details on how to manage Serverless for Apache Spark batch workloads using operators in Cloud Composer DAGs, check out the official documentation, Run Dataproc Serverless workloads with Cloud Composer.
(opens in a new tab)

Review

Which component is primarily used for long-term trend analysis and understanding systemic data quality problems by aggregating error information?

Dead Letter Queue (DLQ)

Error log (e.g., in Cloud Logging)

Data cleansing functions

Error table (e.g., in BigQuery)

SUBMIT

Incorrect

Error tables are structured to aggregate data quality issues, making them suitable for querying to understand trends, prioritize fixes, and identify systemic problems.

The DLQ is primarily for isolating and storing the raw, problematic records so the main pipeline can continue. While essential for not losing data, it's not structured for aggregated analysis.

Error logs provide detailed, event-level context for each failure, crucial for troubleshooting specific instances.

Data cleansing functions are used to correct or remove inconsistencies in the data, but they don't inherently provide aggregated error analysis.

TAKE AGAIN

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `2789b23400ffc130` | Provenance: `visible_rise_state_not_full_coverage`

# Log and analyze errors

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
Identificador Rise: `N7D1BgfJ-o6G5moXE1SHVxAppvH8SiBw`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `nffQkMdSjgLjAKOmiRXbmt6xn5OrqPIg`

Beyond routing

## Bloque `ZEU_x60moIVjCFgqh77TjDM0wG-tzKoz`

The DLQ pattern is about routing bad records. But, there's a complementary and equally important aspect: the logging and analysis of data quality issues. A DLQ tells you what failed, but effective logging tells you why and how often.

## Bloque `cmdn1t6pr007m07ar5t468y0l`

While a DLQ is essential for separating bad data, a mature data quality strategy also involves robust logging and analysis to identify trends and triage issues.

Simply routing records isn't enough; you need to understand the nature and volume of your data errors. This is where error logs and error tables come into play.

## Bloque `cmdn1euq5046c07mr2o93almc`

Click each button to expand the 2 items and learn more.

## Bloque `cmdn1euq5046d07mr1qs8ccsu`

Error Logs (The "Why")
Error Tables (The "How Often")

### Estado visible: Error Logs (The "Why")

Error Logs (The "Why")

These are detailed, event-level records that provide the context for a failure. They are your primary tool for troubleshooting.

Instead of just seeing a failed record, an error log tells you which validation rule it broke, what the problematic value was, and provides a timestamp.

Error Tables (The "How Often")

### Estado visible: Error Tables (The "How Often")

Error Logs (The "Why")
Error Tables (The "How Often")

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `12898ac21f3609ac` | Provenance: `visible_rise_state_not_full_coverage`

These are structured tables, often in BigQuery, that aggregate data quality issues. This is crucial for prioritizing fixes and understanding systemic data quality problems.

By querying an error table, you can answer questions like, "Which validation rule fails the most?" or "Has the number of records with invalid country codes increased this month?"

## Bloque `nSvnz7yL3s7IoDmKysPHoxvbfLT7MPVx`

Dataflow: using the job builder UI and templates

When you launch a Google-provided template, either through the job builder UI or the command line, you will get two outputs

## Bloque `cmdn1y711045707nc5n6cbyj6`

1

The DLQ: the series of files containing the raw, problematic records.

2

The error log: the template logs detailed error messages to Cloud Logging
(opens in a new tab)
.

## Bloque `jGSkOAruQ71OwivTPPIP3CLZ6EH2YEUa`

Each log entry includes the reason for the failure (e.g., "Failed to parse JSON" or "Field 'sale_amount' has an invalid value"), which is critical for debugging.

You can then create a log-based metric in Cloud Monitoring
(opens in a new tab)
 to count these specific errors and build an error table by sinking these logs to BigQuery, for example.

## Bloque `rXwvhOaBZwTpVh41VBErybnzbWy7h0-O`

Serverless for Apache Spark: using templates

Serverless for Apache Spark automatically streams all driver and executor logs from your Spark application directly into Cloud Logging. A well-designed template leverages this integration for robust error analysis.

Instead of just silently filtering invalid records, a production-grade template is designed to be "loud" about its findings.

## Bloque `cmdn2ywlc029s347ae02go877`

When the template's validation logic detects a bad record, it uses a logger to write a structured message to its standard output.

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `5538a6bf65d7f79e` | Provenance: `visible_rise_state_not_full_coverage`

This message, containing details like the transaction_id and the specific error ("sale_amount cannot be negative"), becomes an "Error Log" entry in Cloud Logging.

## Bloque `ZSR-RFaD-bSxauf5ZL9rL-Of5iI-1KHv`

This approach separates real-time debugging from long-term analytics:

## Bloque `cmdn2hn39028a347a1auwu7b1`

1

DLQ: The DataFrame of invalid records is written to Cloud Storage, preserving the failed data.

2

Error log (in Cloud Logging): You can immediately go to the Logs Explorer in the Google Cloud console, filter for your batch job, and see the detailed, row-level error messages your template generated. This is your primary tool for troubleshooting a specific job run.

3

Error table (in BigQuery): As a final step, the template should also aggregate the errors from the DLQ DataFrame (e.g., count errors by type) and write this summary to a dedicated error table in BigQuery. This provides the "How Often" view for long term trend analysis and dashboarding.

## Bloque `cmdn34ao502cz347atprxb6s3`

By incorporating error logs in Cloud Logging and creating dedicated error tables, you move from simply handling bad data to actively monitoring and improving our data quality, one of your key responsibilities as a data engineer.

## Bloque `cmf7gjxj9025f07jgh5fy9s8p`

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

## Bloque `cmf7gk8g8004f07bw9vo73tsp`

Validate and cleanse with Serverless for Apache Spark

## Bloque `cmf7gjxj9025h07jge5ii6l3m`

In the following demo, you'll cover the practical implementation of data validation and cleansing, which are two critical processes in data management to ensure data quality and reliability.

## Bloque `cmf7gjxj9025i07jg8zco4vok`

•

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `91959ad1f463fcbb` | Provenance: `visible_rise_state_not_full_coverage`

Data validation is about ensuring data meets predefined rules and standards, like checking data types or formats.

•

Data cleansing is the process of identifying, correcting, and removing inconsistent or bad data.

## Bloque `cmf7gjxj9025j07jghvp94k1f`

Data cleansing process flow

Implementing a pipeline that automatically handles data quality issues can be broken down in five steps:

Click each button to expand the 5 items and learn more.

## Bloque `cmf7gjxj9025k07jg9twwe5fu`

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

### Estado visible: Step 1: Input

Step 1: Input

Raw data from one or more sources lands in a staging area, like a Cloud Storage bucket or Iceberg table.

The Serverless for Apache Spark job reads the raw data into a Spark DataFrame.

Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

### Estado visible: Step 2: Process

Step 1: Input
Step 2: Process

A Serverless for Apache Spark job applies custom business logic to validate and cleanse each record.

This is where you use functions to check for null values, remove whitespace, and ensure data types are correct.

Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

### Estado visible: Step 3: Split

Step 1: Input
Step 2: Process
Step 3: Split

The pipeline uses logic to determine if a record is "valid" or "invalid".

Invalid records are enriched with an error description and separated from the main data batch.

Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

### Estado visible: Step 4: Output 1 - Curated data

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `e4c0673343af7395` | Provenance: `visible_rise_state_not_full_coverage`

Records that pass all validation rules are written to a clean, trusted table, ready for downstream analysis.

Step 5: Output 2 - Invalid data

### Estado visible: Step 5: Output 2 - Invalid data

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

Invalid records are isolated and stored in a separate table.

This ensures the integrity of the main data while providing a location to investigate and correct data quality issues without interrupting the main pipeline.

## Bloque `cmf7gjxj9025l07jgd4hfgrnw`

Implementation with PySpark functions

You'll need to use PySpark script to implement this logic. The script uses a combination of Spark's DataFrame API and built-in functions to apply the rules.

Watch the video below to see how data validation and cleansing are implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1r7al06v807i3dmpj84am`

*(sin texto visible)*

## Bloque `cmf7gjxja025n07jg1g4jaxuc`

Transcript

### Estado visible: Transcript

Transcript

In this demo, we'll look at Cymbal Superstore's e-commerce event data. This data is coming from many different sources, which can lead to inconsistencies. For example, some sources might not send city data, leaving that column empty.

Our goal is to use a batch job to find the bad records and store them in a separate table. Let's run this job. With the job complete, this isolated table or DLQ for invalid event data was created. This table can then be used to correct the invalid data before updating the main event tables again.

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `5b83f045da011fa2` | Provenance: `visible_rise_state_not_full_coverage`

In the PySpark script, the code sets up a Spark session with the necessary configurations to read from the Iceberg table. Invalid data was intentionally added for the purpose of this demo.

The code then applies a series of validation rules. Finally, the code separates and collects the invalid records and stores them in a destination table called invalid event data. This ensures the main data pipeline remains clean and reliable.

## Bloque `cmf7gjxja025o07jg0h6s1820`

Key PySpark functions

## Bloque `cmf7gjxja025p07jg5l1i64z6`

•

when(): This is a conditional function used to apply a rule. For example,

when(isnull(col("created_at")), ...) checks if the created_at column is null.

•

trim(): A cleansing function that removes leading and trailing whitespace from a string column. This is used to fix data inconsistencies, such as an empty string that contains only spaces.

•

concat(): Used to build a new string by joining multiple values. In our case, we use it to add a validation error message to a new column for each rule a record fails.

•

filter(): This function is used to split the data. You can filter the DataFrame to keep only the valid records or only the invalid records.

## Bloque `cmf7gjxja025q07jgas84hvqx`

Code from the demo video

## Bloque `cmf7gjxja025r07jgereqca8k`

The following Python script reads data from the input Iceberg table, applies validation rules and cleansing logic, and separates valid from invalid records. Invalid records are enriched with a `validation_errors` column and written to a separate Iceberg table.

Click the button to expand the item and see the code used in the demo.

## Bloque `cmf7gjxja025s07jg2d2bajgy`

PySpark script for data validation and cleansing

### Estado visible: PySpark script for data validation and cleansing

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `62b25cfc774404f0` | Provenance: `visible_rise_state_not_full_coverage`

PySpark script for data validation and cleansing

from pyspark.sql import SparkSession

from pyspark.sql.functions import col, when, isnull, trim, length, lit, concat # Added concat here

from pyspark.sql.types import StructType, StructField, IntegerType, StringType, TimestampType

from datetime import datetime

# --- Configuration ---

# Define your GCS paths for the Iceberg and BigQuery jars

ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"

ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Add GCS Connector for reliable GCS access

# This is a common version; adjust the path/version if needed for your environment.

GCS_CONNECTOR_JAR = "gs://spark-lib/bigquery/gcs-connector-hadoop3-2.2.19.jar"

# --- Configuration ---

# Replace with your actual project ID, GCS bucket, and BigQuery catalog/warehouse details

GCP_PROJECT_ID = "<your-project-ID>"

GCP_LOCATION = "<your-region>"

ICEBERG_CATALOG_NAME = "bigquery_catalog" # A name for your Spark catalog

ICEBERG_WAREHOUSE_PATH = "gs://<path-to-warehouse>/warehouse"

# Define your catalog properties

CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"

CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"

# Input and output table names

ICEBERG_TABLE_NAME = "events"

BIGQUERY_DATASET = "ecommerce" # The BigQuery dataset where your Iceberg table metadata is stored

INVALID_EVENT_DATA_TABLE="invalid_event_data"

# Define the schema for the valid records DataFrame

# This helps in ensuring the output schema is consistent after validation

valid_records_schema = StructType([

StructField("id", IntegerType(), False),  # REQUIRED -> False for non-nullable

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `79481e1e3d5137aa` | Provenance: `visible_rise_state_not_full_coverage`

StructField("user_id", IntegerType(), True),

StructField("sequence_number", IntegerType(), True),

StructField("session_id", StringType(), True),

StructField("created_at", TimestampType(), True),

StructField("ip_address", StringType(), True),

StructField("city", StringType(), True),

StructField("state", StringType(), True),

StructField("postal_code", StringType(), True),

StructField("browser", StringType(), True),

StructField("traffic_source", StringType(), True),

StructField("uri", StringType(), True),

StructField("event_type", StringType(), True)

])

def main():

# Initialize SparkSession with necessary configurations

spark = (

SparkSession.builder

.appName("IcebergDataValidation")

# Include all necessary jars, including the GCS connector

.config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR},{GCS_CONNECTOR_JAR}")

# Configure the Iceberg catalog to use BigQuery for metadata

.config(f"spark.sql.catalog.{ICEBERG_CATALOG_NAME}", CATALOG_IMPL)

.config(f"spark.sql.catalog.{ICEBERG_CATALOG_NAME}.catalog-impl", CATALOG_BIGQUERY_IMPL)

.config(f"spark.sql.catalog.{ICEBERG_CATALOG_NAME}.gcp_project", GCP_PROJECT_ID)

.config(f"spark.sql.catalog.{ICEBERG_CATALOG_NAME}.gcp_location", GCP_LOCATION)

.config(f"spark.sql.catalog.{ICEBERG_CATALOG_NAME}.warehouse", ICEBERG_WAREHOUSE_PATH)

# Enable Iceberg Spark extensions for DDL/DML operations

.config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

.getOrCreate()

)

# Set Spark log level to WARN to reduce verbosity

spark.sparkContext.setLogLevel("WARN")

# --- 1. Generate Synthetic Data for Testing (to ensure invalid records) ---

# This section replaces the direct read from the Iceberg table for demonstration purposes.

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `147327c1e472c329` | Provenance: `visible_rise_state_not_full_coverage`

# It includes records that will intentionally fail the validation rules.

invalid_data = [

# Invalid: city empty

(3, 111, 3, "session_i", datetime(2023, 1, 1, 10, 10, 0), "192.168.1.3", "", "IL", "60601", "Safari", "referral", "/checkout", "purchase"),

# Invalid: city empty

(8, 112, 3, "session_gi", datetime(2023, 1, 1, 10, 10, 0), "192.168.1.3", "", "IL", "60601", "Safari", "referral", "/checkout", "purchase"),

# Invalid: USER_ID_INVALID (negative)

(3, -5, 3, "session_ghi", datetime(2023, 1, 1, 10, 10, 0), "192.168.1.3", "Chicago", "IL", "60601", "Safari", "referral", "/checkout", "purchase"),

# Invalid: SESSION_ID_EMPTY

(4, 104, 4, "", datetime(2023, 1, 1, 10, 15, 0), "192.168.1.4", "Houston", "TX", "77001", "Edge", "direct", "/about", "page_view"),

# Invalid: CREATED_AT_NULL

(5, 105, 5, "session_jkl", None, "192.168.1.5", "Phoenix", "AZ", "85001", "Chrome", "social", "/contact", "click"),

# Valid record with some nulls where allowed

(6, None, 6, "session_mno", datetime(2023, 1, 1, 10, 25, 0), "192.168.1.6", "Philadelphia", None, None, "Chrome", "email", "/promo", "impression"),

# Invalid: USER_ID_INVALID (zero) and SESSION_ID_EMPTY

(7, 0, 7, "   ", datetime(2023, 1, 1, 10, 30, 0), "192.168.1.7", "San Antonio", "TX", "78201", "Firefox", "organic", "/blog", "page_view")

]

invalid_data_df = spark.createDataFrame(invalid_data, schema=valid_records_schema)

# --- 1. Read from Iceberg Table ---

# Construct the fully qualified table name (catalog.dataset.table)

full_table_name = f"{ICEBERG_CATALOG_NAME}.{BIGQUERY_DATASET}.{ICEBERG_TABLE_NAME}"

print(f"Attempting to write wrong data to Iceberg table: {full_table_name}")

(

invalid_data_df.writeTo(full_table_name)

.using("iceberg")

.createOrReplace()

)

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `02d628484eb55f09` | Provenance: `visible_rise_state_not_full_coverage`

print(f"Attempting to read from Iceberg table: {full_table_name}")

try:

df = spark.table(full_table_name).limit(10)

print("Successfully read from Iceberg table.")

df.printSchema()

df.show(5)

except Exception as e:

print(f"Error reading from Iceberg table: {e}")

spark.stop()

return

# --- 2. Implement Data Validation Rules and Cleansing Logic ---

# Initialize a new column 'validation_errors' to capture all issues

df_with_validation = df.withColumn("validation_errors", lit(""))

# Rule 1: 'id' is REQUIRED and should not be null

df_with_validation = df_with_validation.withColumn(

"validation_errors",

when(isnull(col("id")), concat(col("validation_errors"), lit("ID_NULL;"))) # Changed to use concat function

.otherwise(col("validation_errors"))

)

# Rule 2: 'user_id' should be a positive integer if not null

df_with_validation = df_with_validation.withColumn(

"validation_errors",

when((col("user_id").isNotNull()) & (col("user_id") <= 0), concat(col("validation_errors"), lit("USER_ID_INVALID;"))) # Changed to use concat function

.otherwise(col("validation_errors"))

)

# Cleansing: If 'user_id' is null, set it to -1 as an example cleansing step

df_with_validation = df_with_validation.withColumn(

"user_id",

when(isnull(col("user_id")), lit(-1)).otherwise(col("user_id"))

)

# Rule 3: 'created_at' should be a valid timestamp (i.e., not null)

df_with_validation = df_with_validation.withColumn(

"validation_errors",

when(isnull(col("created_at")), concat(col("validation_errors"), lit("CREATED_AT_NULL;"))) # Changed to use concat function

.otherwise(col("validation_errors"))

)

# Rule 4: 'session_id' should not be an empty string if not null

df_with_validation = df_with_validation.withColumn(

"validation_errors",

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `7fc41dbc8ca23332` | Provenance: `visible_rise_state_not_full_coverage`

when((col("session_id").isNotNull()) & (trim(col("session_id")) == ""), concat(col("validation_errors"), lit("SESSION_ID_EMPTY;"))) # Changed to use concat function

.otherwise(col("validation_errors"))

)

# Rule 4: 'session_id' should not be an empty string if not null

df_with_validation = df_with_validation.withColumn(

"validation_errors",

when((col("city").isNotNull()) & (trim(col("city")) == ""), concat(col("validation_errors"), lit("CITY_EMPTY;")))

.otherwise(col("validation_errors"))

)

# Cleansing: Trim whitespace from all relevant string columns

string_cols = ["session_id", "ip_address", "city", "state", "postal_code", "browser", "traffic_source", "uri", "event_type"]

for c in string_cols:

df_with_validation = df_with_validation.withColumn(c, trim(col(c)))

# Determine overall validity: a record is valid if 'validation_errors' is empty

df_with_validation = df_with_validation.withColumn(

"is_valid",

when(length(trim(col("validation_errors"))) == 0, True).otherwise(False)

)

# --- 3. Separate Invalid Records ---

# Filter for valid records and drop the validation-specific columns

valid_records_df = df_with_validation.filter(col("is_valid") == True).drop("is_valid", "validation_errors")

# Filter for invalid records and drop the 'is_valid' column

invalid_records_df = df_with_validation.filter(col("is_valid") == False).drop("is_valid")

print("\n--- Valid Records ---")

valid_records_df.printSchema()

valid_records_df.show(truncate=False)

print(f"Number of valid records: {valid_records_df.count()}")

print("\n--- Invalid Records ---")

invalid_records_df.printSchema()

invalid_records_df.show(truncate=False)

print(f"Number of invalid records: {invalid_records_df.count()}")

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `6eb250476c54d696` | Provenance: `visible_rise_state_not_full_coverage`

output_table = f"{ICEBERG_CATALOG_NAME}.{BIGQUERY_DATASET}.{INVALID_EVENT_DATA_TABLE}"

print(f"Writing invalid records to: {output_table}")

(

invalid_records_df.writeTo(output_table)

.using("iceberg")

.createOrReplace()

)

spark.stop()

if name == "__main__":

main()

## Bloque `cmf7gjx3p004c07d5hf1u4g4x`

For more details on how to manage Serverless for Apache Spark batch workloads using operators in Cloud Composer DAGs, check out the official documentation, Run Dataproc Serverless workloads with Cloud Composer.
(opens in a new tab)

## Bloque `PcdKRfbMwAEYQDZkaBP0YBLxAEksDyKJ`

*(sin texto visible)*

## Bloque `cmfvqpcer03pf07jd88kn4e4f`

Review

## Bloque `cmfvqpc9z009t06hre6ca8c6n`

Which component is primarily used for long-term trend analysis and understanding systemic data quality problems by aggregating error information?

Dead Letter Queue (DLQ)

Error log (e.g., in Cloud Logging)

Data cleansing functions

Error table (e.g., in BigQuery)

SUBMIT

Incorrect

Error tables are structured to aggregate data quality issues, making them suitable for querying to understand trends, prioritize fixes, and identify systemic problems.

The DLQ is primarily for isolating and storing the raw, problematic records so the main pipeline can continue. While essential for not losing data, it's not structured for aggregated analysis.

Error logs provide detailed, event-level context for each failure, crucial for troubleshooting specific instances.

Data cleansing functions are used to correct or remove inconsistencies in the data, but they don't inherently provide aggregated error analysis.

TAKE AGAIN

Imagen visible: `images/1bcfd52d1c4967ee.png`
Descripción:

Imagen visible: `images/b5294d5e3e528b41.png`
Descripción:

### [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `085d915eb2f87d4c` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 15. Schema evolution for batch pipelines (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805

### [page] Control data quality in batch data pipelines - Schema evolution for batch pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0d3a457809b5cc85` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Schema evolution for batch pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `de0b360d228258fd` | Provenance: `recovered_local_resource`

## Schema evolution for batch pipelines

Schema evolution for batch pipelines

Managing structural changes

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

Transcript

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4511fe59bb6b19fa` | Provenance: `recovered_local_resource`

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

For Simple, Additive Changes
For Breaking, Structural Changes

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

Schema-on-Write vs. Schema-on-Read

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

Click each flashcard to learn more.

Click to flip

Schema-on-write

Click to flip

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `85655f1f628fe504` | Provenance: `recovered_local_resource`

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

Click each button to expand the 2 items and learn more.

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

Click each flashcard to learn more.

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `c09fb8c828c05ac7` | Provenance: `recovered_local_resource`

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

Schema evolution

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

The technical approach

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `e4f36023553f4b1a` | Provenance: `recovered_local_resource`

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

A process flow diagram

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `121894f3e524e3f9` | Provenance: `recovered_local_resource`

Next up

On the next page, you'll take a short quiz about what you've learned so far.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Schema evolution for batch pipelines

Managing structural changes

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

Transcript

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4aec09f86864477a` | Provenance: `recovered_local_resource`

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

For Simple, Additive Changes
For Breaking, Structural Changes

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

Schema-on-Write vs. Schema-on-Read

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `7ab1f2d78889dab0` | Provenance: `recovered_local_resource`

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

Click each flashcard to learn more.

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

Click each button to expand the 2 items and learn more.

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

Click each flashcard to learn more.

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a57c90fdbb0e267` | Provenance: `recovered_local_resource`

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

Schema evolution

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

The technical approach

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0f31ae66b0494993` | Provenance: `recovered_local_resource`

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

A process flow diagram

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

### [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `8da25701d6a93324` | Provenance: `recovered_local_resource`

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

Next up

On the next page, you'll take a short quiz about what you've learned so far.

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `02660246558509d0` | Provenance: `visible_rise_state_not_full_coverage`

# Schema evolution for batch pipelines

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
Identificador Rise: `rMvFE7NGrTu69nY7_c1ps9u0n5usXKtw`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmdkxeho3045d07jm331qg3wp`

Managing structural changes

## Bloque `cmdkxehlj004w07g04xwh5mau`

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

## Bloque `cmdn3zhx1009807dgd7pc32nc`

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

## Bloque `cmdn6pc1c004x07l28d5kc3v7`

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

## Bloque `cmhp1ubp206ww07i39pd4hwu6`

*(sin texto visible)*

## Bloque `cmfwmai5k06zu07klgk453lxr`

Transcript

### Estado visible: Transcript

Transcript

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4d485c95c0832936` | Provenance: `visible_rise_state_not_full_coverage`

When the mobile app team at Cymbal Superstore, adds a new device type field to their transaction records, the main billing pipeline cannot simply crash. Such failures, create data backlogs and require reactive maintenance.

A resilient batch data pipeline must be designed to anticipate and accommodate schema changes without manual intervention and schema evolution is the management of changes to a data set structure over time.

## Bloque `cmdn4w5hn00dy07cw5gip8zqu`

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

## Bloque `cmdo1j0zm001u07cc6boj7aj0`

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

## Bloque `cmdo3x04800k2347ehm1i70w8`

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3d19228fdb87e286` | Provenance: `visible_rise_state_not_full_coverage`

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

## Bloque `cmdn4vswr05f207mr9ub36a4f`

For Simple, Additive Changes
For Breaking, Structural Changes

### Estado visible: For Simple, Additive Changes

For Simple, Additive Changes

Simple changes, like adding new fields to source data, are typically managed by a feature within the data processing tool itself.

In Dataflow templates (e.g., "Cloud Storage Text to BigQuery") or the Job Builder UI, you enable schema evolution through job parameters presented in the user interface.

The UI will present options to configure the behavior of the underlying connector.

Write Disposition: You would typically set this to Append to table or Overwrite table.

Schema Update Options: You may see a dedicated checkbox or option list. To allow new fields, you would enable the equivalent of Allow field addition.

With Serverless for Apache Spark templates, you enable schema merging by providing a specific parameter via the command line. When you run the template, you'll include an argument like --merge-schema=true. This configures the underlying Spark job to automatically add new columns found in the source data to the destination, ensuring the job doesn't fail.

For Breaking, Structural Changes

### Estado visible: For Breaking, Structural Changes

For Simple, Additive Changes
For Breaking, Structural Changes

Breaking changes, such as altering a field's data type or renaming a column, cannot be handled automatically as they would corrupt the existing table structure. The industry-standard, tool-agnostic solution for this is the Facade View Pattern.

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a5e356b04a5215a` | Provenance: `visible_rise_state_not_full_coverage`

This architectural pattern isolates data consumers from backend changes, ensuring a seamless transition with no downtime.

Deploy a New Pipeline. Configure and deploy an updated version of your pipeline to write the transformed data to a new, separate destination table (e.g., data_v2).

Create a Unifying View. In your data warehouse, create or update a single VIEW that sits in front of both the old and new tables. This view uses a UNION ALL statement to combine the data and present it as a single, consistent table.

Redirect Consumers. Point all downstream dashboards, reports, and applications to this stable facade view instead of the underlying physical tables.

## Bloque `cmdnnaqpn0192347e1tuqe0lg`

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

## Bloque `cmf7gmbqs004i07f8268uagsp`

Schema-on-Write vs. Schema-on-Read

## Bloque `cmf7gm5ka020n07i1a6xa6q8f`

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

## Bloque `cmf7gm5ka020o07i10b916fla`

Click each flashcard to learn more.

## Bloque `cmf7gm5ka020p07i14i2v7t5a`

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `5c47b1f1ea08beb9` | Provenance: `visible_rise_state_not_full_coverage`

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 0

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 1

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 2

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 3

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0b8107e7eb6e78e4` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

## Bloque `cmf7gm5ka020q07i1f88u25xp`

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

## Bloque `cmf7gm5ka020r07i15bvldd9d`

Click each button to expand the 2 items and learn more.

## Bloque `cmf7gm5ka020s07i1coh5eisq`

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

### Estado visible: Schema-on-write: the data warehouse approach

Schema-on-write: the data warehouse approach

Pipelines clean, structure, and validate data before loading it into a data warehouse.

This "write-time" enforcement guarantees two key benefits: high query performance and excellent data quality, as the warehouse only accepts data that conforms to a predefined structure.

The trade-off is ingestion rigidity. Your pipeline must be explicitly designed to manage source schema changes to prevent write failures when incoming data doesn't match the destination's schema.

Schema-on-read: the data lake approach

### Estado visible: Schema-on-read: the data lake approach

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `a87f62163f8e8992` | Provenance: `visible_rise_state_not_full_coverage`

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

Raw data is loaded directly into a data lake, like Cloud Storage, with minimal upfront transformation.

This approach offers maximum flexibility for ingesting complex or evolving datasets, but it pushes the complexity downstream. The primary drawback is slower query performance, as data must be parsed and validated every time it's read.

Without rigorous governance, this model risks creating a "data swamp"—a collection of inconsistent and poorly documented files that shifts the burden of cleansing and interpretation entirely onto the analyst.

## Bloque `cmf7gm5ka020t07i19sp79plq`

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

## Bloque `cmf7gm5ka020u07i15d4wcntj`

Click each flashcard to learn more.

## Bloque `cmf7gm59b004g07dn5vr1aahd`

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `5c4c577732b245fe` | Provenance: `visible_rise_state_not_full_coverage`

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 0

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 1

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 2

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `b5d57c45ace7746e` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 3

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

## Bloque `cmf7gojkt004w07b49txjgnoj`

Schema evolution

## Bloque `cmf7go5ek026a07jghz9b224i`

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a8a9fa84cf7e845` | Provenance: `visible_rise_state_not_full_coverage`

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

## Bloque `cmf7go5ek026b07jg161mey1q`

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

## Bloque `cmf7go5ek026c07jg56xe9kza`

The technical approach

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

## Bloque `cmf7go5ek026d07jg0i774rz3`

A process flow diagram

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `b7c3cdb1d9f147d9` | Provenance: `visible_rise_state_not_full_coverage`

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

## Bloque `cmf7go5ek026e07jgbr4b2kyn`

*(sin texto visible)*

### Estado visible: Marker, Initial state, 1, Not viewed

Initial state

Initial data table.

### Estado visible: Marker, Initial state, 1, Viewed

*(sin texto visible)*

### Estado visible: Marker, Initial state, 1, Viewed

Initial state

Initial data table.

### Estado visible: Marker, Final state, 5, Not viewed

Final state

Updated table.

### Estado visible: Marker, Final state, 5, Viewed

*(sin texto visible)*

### Estado visible: Marker, Final state, 5, Viewed

Final state

Updated table.

### Estado visible: Marker, Validation, 6, Not viewed

Validation

Verify table update.

### Estado visible: Marker, Validation, 6, Viewed

*(sin texto visible)*

### Estado visible: Marker, Validation, 6, Viewed

Validation

Verify table update.

## Bloque `cmf7go5ek026f07jggqlwhlc4`

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `cbd96f4929aaaa9b` | Provenance: `visible_rise_state_not_full_coverage`

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

## Bloque `cmf7go5ek026g07jg7szv0dr5`

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1w3r606x607i39xocf671`

*(sin texto visible)*

## Bloque `cmf7go5ek026i07jg4jcm2uys`

Transcript

### Estado visible: Transcript

Transcript

In this demo on schema evolution, we'll focus on the events table, which contains several columns.

The primary goal is to extract a new column for a machine learning use case. We need to identify the operating system, or OS, from which each user event originated.

While the table already has a browser column that can act as a proxy, we want to create a simpler, derived OS column. This will allow our machine learning models to more easily integrate this information for training purposes. To achieve this, we will use a Spark batch job to create a new column named OS and populate it. For simplicity, instead of running this on the entire events table, we have created a sample version called random_events sampled. This table is a small subset of the original but uses the same schema and data, allowing us to perform a test run and see how the new column will look.

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `86190964561a305a` | Provenance: `visible_rise_state_not_full_coverage`

The Spark job is configured to point to the Data Catalog and the input table, "random_events_sampled." The query logic performs two main functions. First, it adds the new OS column to the table, and second, it updates the table to populate this new column. The population logic infers the OS type, such as iOS, Android, Mac, or Windows, based on the browser string. If the OS cannot be determined, it's classified as unknown.

In the terminal, I'll start the Spark job to modify the existing Iceberg table by adding and populating the new column.

Once submitted, we can monitor the batch job's progress, logs, and status from the Dataproc Batches page in the console. Both in the console and in the logs, we get confirmation that the batch run is finished and was successful.

Now, let's query the random events sample table again to confirm the schema has changed. What we see is a new column that contains the updated OS types for each row. By re-running the query in the BigQuery interface, we can now see the new OS column in the results.

This demonstrates a successful schema evolution, where we modified the existing table in place. We were able to add a new column, populate it with data, and can now use this enhanced table for future use cases.

## Bloque `cmf7go5ek026j07jgcvwi0j0z`

Code from the demo video

## Bloque `cmf7go5ek026k07jgdvvm5y17`

Click the buttons to expand the 2 items and see the code used in the demo.

## Bloque `cmf7go52f004a07d9dxbcdi8m`

Demo: events_temp.py
Demo Execution Steps

### Estado visible: Demo: events_temp.py

Demo: events_temp.py

import datetime

from pyspark.sql import SparkSession

from pyspark.sql.functions import col, current_timestamp, lit

# --- Configuration ---

# Define your GCS paths for the Iceberg and BigQuery jars

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3aff48d215781866` | Provenance: `visible_rise_state_not_full_coverage`

ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"

ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties

CATALOG_NAME = "bqms"

CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"

CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"

WAREHOUSE_PATH = "gs://dw-387711160261-bucket/warehouse"

GCP_PROJECT = "<your-project-ID>"

GCP_LOCATION = "<your-region>"

# Input and output table names

INPUT_EVENTS_TABLE = f"{CATALOG_NAME}.ecommerce.random_events_sampled"

# --- SparkSession Initialization ---

# Create a SparkSession with the necessary Iceberg and BigQuery configurations.

spark = (

SparkSession.builder.appName("DemonstrateSchemaEvolution")

.config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")

.config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.catalog-impl", CATALOG_BIGQUERY_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.warehouse", WAREHOUSE_PATH)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_project", GCP_PROJECT)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_location", GCP_LOCATION)

# Ensure Iceberg extensions are enabled for Spark SQL

.config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

.getOrCreate()

)

spark.sparkContext.setLogLevel("WARN")

try:

spark.sql(f"""

ALTER TABLE {INPUT_EVENTS_TABLE}

ADD COLUMN OS STRING COMMENT 'Operating System derived from browser agent string'

""").show()

spark.sql(f"""UPDATE {INPUT_EVENTS_TABLE}

SET OS = CASE

WHEN browser ILIKE '%iPhone%' OR browser ILIKE '%iPad%' OR browser ILIKE '%iOS%' THEN 'iOS'

### [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `a05f4d4c1605b5b6` | Provenance: `visible_rise_state_not_full_coverage`

WHEN browser ILIKE '%Android%' THEN 'Android'

WHEN browser ILIKE '%Mac OS X%' OR browser ILIKE '%Macintosh%' THEN 'Mac'

WHEN browser ILIKE '%Windows NT%' THEN 'Windows'

ELSE 'Other/Unknown' -- Handle cases that don't match or are not relevant

END

WHERE OS IS NULL; -- Only update rows where OS is NULL for initial data population

""").show()

except Exception as e:

print(f"An error occurred: {e}")

raise e

finally:

# Stop the SparkSession

spark.stop()

Demo Execution Steps

### Estado visible: Demo Execution Steps

Demo: events_temp.py
Demo Execution Steps

export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar

export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

gcloud dataproc batches submit pyspark events_temp.py     --deps-bucket=gs://<your-bucket-name>     --network=<your-network-name>     --region=<your-region>    --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR   --version=2.2 --project google.com:hadoop-cloud-dev

## Bloque `cmdkxek7500aj07gk8szxdhh1`

*(sin texto visible)*

## Bloque `cmfxa0qv5000r07dng0d59dny`

Next up

On the next page, you'll take a short quiz about what you've learned so far.

Imagen visible: `images/74aba5f26b5b4613.png`
Descripción:

Imagen visible: `images/6c3913d103ab04fd.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 16. Module 3 Quiz: Data validation and schema evolution (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/53/quizzes/592806

### [page] Module 3 Quiz: Data validation and schema evolution
Source: https://www.skills.google/paths/16/course_templates/53/quizzes/592806
ID: `7235759f853f9503` | Provenance: `extracted_page`

# Module 3 Quiz: Data validation and schema evolution

Origen: https://www.skills.google/paths/16/course_templates/53/quizzes/592806

# Module 3 Quiz: Data validation and schema evolution

4 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967479/quizzes/592806/start)

Previous

Next

## 17. Data integrity and duplication (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807

### [page] Control data quality in batch data pipelines - Data integrity and duplication | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `fbc2e95f824f2d43` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Data integrity and duplication | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `a6a21a021c86f201` | Provenance: `recovered_local_resource`

## Data integrity and duplication

Data integrity and duplication

Duplicate records

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

Transcript

Deduplication of large-scale data

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

Duplicate type

Root cause

Business impact

Exact duplicates

Technical glitches that cause the same data to be sent more than once, like a file being reloaded after a failed attempt.

Inflates row counts, skewing basic metrics like COUNT(*) and AVG().

Key-based duplicates

Business logic or architectural issues. Multiple source systems might be updating the same entity, or a single system might be generating multiple states for the same event (e.g., "created," "updated," "finalized").

Corrupts stateful analytics. Makes it impossible to get an accurate view of an entity's current state (e.g., a customer's final order status or current account balance).

Semantic duplicates

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `2e3baaebb6e341e5` | Provenance: `recovered_local_resource`

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

Dataflow: From GroupByKey to CombineFn

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

Click each tab to learn more.

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

Click the button below to expand and see a sample code snippet.

Dataflow deduplication with Python

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `4707c8bf45a49b0e` | Provenance: `recovered_local_resource`

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

Transcript

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

# The window function is the production-standard for deterministic deduplication in Spark.
from pyspark.sql import Window
from pyspark.sql.functions import row_number

# 1. Define the window specification.
# Partition by the unique key and order by timestamp to find the latest record.
window_spec = Window.partitionBy("transaction_id").orderBy(df.event_timestamp.desc())

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `5272d41d9f78482c` | Provenance: `recovered_local_resource`

# 2. Add the rank column, then filter to keep only the latest record (rank=1).
# The original schema is preserved without a complex aggregation.
clean_df = (df.withColumn("rank", row_number().over(window_spec))
              .filter("rank = 1")
              .drop("rank")) # Drop the temporary rank column

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

Semantic deduplication

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `5a996852d477243e` | Provenance: `recovered_local_resource`

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

Review

Match the duplicate type with its description:

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e39dad4d783dc8cc` | Provenance: `recovered_local_resource`

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Exact duplicates
Selectable item
Key-based duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT

Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Data integrity and duplication

Duplicate records

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

Transcript

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `08823f266bd211f2` | Provenance: `recovered_local_resource`

Deduplication of large-scale data

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

Duplicate type

Root cause

Business impact

Exact duplicates

Technical glitches that cause the same data to be sent more than once, like a file being reloaded after a failed attempt.

Inflates row counts, skewing basic metrics like COUNT(*) and AVG().

Key-based duplicates

Business logic or architectural issues. Multiple source systems might be updating the same entity, or a single system might be generating multiple states for the same event (e.g., "created," "updated," "finalized").

Corrupts stateful analytics. Makes it impossible to get an accurate view of an entity's current state (e.g., a customer's final order status or current account balance).

Semantic duplicates

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

Dataflow: From GroupByKey to CombineFn

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `dd2fff1cb574da71` | Provenance: `recovered_local_resource`

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

Click each tab to learn more.

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

Click the button below to expand and see a sample code snippet.

Dataflow deduplication with Python

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `31840d681988adc8` | Provenance: `recovered_local_resource`

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

Transcript

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

# The window function is the production-standard for deterministic deduplication in Spark.
from pyspark.sql import Window
from pyspark.sql.functions import row_number

# 1. Define the window specification.
# Partition by the unique key and order by timestamp to find the latest record.
window_spec = Window.partitionBy("transaction_id").orderBy(df.event_timestamp.desc())

# 2. Add the rank column, then filter to keep only the latest record (rank=1).
# The original schema is preserved without a complex aggregation.
clean_df = (df.withColumn("rank", row_number().over(window_spec))
              .filter("rank = 1")
              .drop("rank")) # Drop the temporary rank column

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `833e3734e337390a` | Provenance: `recovered_local_resource`

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

Semantic deduplication

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

### [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e038fd48b6e397d1` | Provenance: `recovered_local_resource`

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

Review

Match the duplicate type with its description:

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Exact duplicates
Selectable item
Key-based duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT

Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `86978a6c79b05c05` | Provenance: `visible_rise_state_not_full_coverage`

# Data integrity and duplication

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
Identificador Rise: `CVqHZ1MXKT8NmNLdqOf_kZSCAle2DJRH`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7gwewi021v07i1drhtgt6k`

Duplicate records

## Bloque `cmf7gwewi021w07i1h766ftqx`

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

## Bloque `cmhp1y0xh046608erh5ohcf95`

*(sin texto visible)*

## Bloque `cmfwxcgx6029i07ksf5q9e2z8`

Transcript

### Estado visible: Transcript

Transcript

The finance team at Cymbal Superstore has reported that last month's sales figures for their German stores were unexpectedly high. An investigation revealed that a network issue caused a point of sale system to retry sending the same batch of transactions, multiple times, inflating the results.

In this lesson, you will learn the scalable production-grade strategies to prevent such errors.

Duplicate records are a direct threat to data integrity, the overall accuracy, completeness, and trustworthiness of your data in batch data pipelines.

Ensuring data integrity means tackling several types of duplicates and a robust strategy must address all of them. With exact duplicates, the entire record is a perfect copy of another. This is the simplest case, often caused by technical retries or system glitches.

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `6d87fe7d0cd2facf` | Provenance: `visible_rise_state_not_full_coverage`

On the other hand, key-based duplicates are records that share a unique identifier, like a transaction ID, but differ in other fields like event timestamp. The goal is to keep only one record based on a specific business rule such as keeping the most recent entry, and finally, semantic duplicates are records that represent the same real-world entity but have different data due to human error or system variations. For example, York Mueller versus Jorg Mueller, different spelling.

This is the most complex challenge and is best handled as a separate post load analysis step after the data has landed in the data warehouse.

## Bloque `cmf7gwowu005207b4gn1pdjlo`

Deduplication of large-scale data

## Bloque `cmdrglz9c00b508f580f6graf`

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

## Bloque `cmdrgtrx5000t07l181s7g764`

Duplicate type

Root cause

Business impact

Exact duplicates

Technical glitches that cause the same data to be sent more than once, like a file being reloaded after a failed attempt.

Inflates row counts, skewing basic metrics like COUNT(*) and AVG().

Key-based duplicates

Business logic or architectural issues. Multiple source systems might be updating the same entity, or a single system might be generating multiple states for the same event (e.g., "created," "updated," "finalized").

Corrupts stateful analytics. Makes it impossible to get an accurate view of an entity's current state (e.g., a customer's final order status or current account balance).

Semantic duplicates

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `914685c43f4bb87b` | Provenance: `visible_rise_state_not_full_coverage`

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

## Bloque `cmdrhkxp4000l07fc9t1g0nj5`

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

## Bloque `cmdrhc6c3000g07h68wao0gj3`

Dataflow: From GroupByKey to CombineFn

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

## Bloque `cmdrgel0u073n07ig3qc82gkt`

Click each tab to learn more.

## Bloque `cmdrgel0u073o07igcuxg70iz`

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

### Estado visible: SOLUTION: TWO STAGE AGGREGATION

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

To build a more scalable solution, you can use beam.CombinePerKey with a custom beam.CombineFn. This pattern defeats data skew by distributing the heaviest load across the entire cluster.

## Bloque `cmdrhylet000r07fcexvj9fea`

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `7f2a8e02d94b206c` | Provenance: `visible_rise_state_not_full_coverage`

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

## Bloque `cmdrhyotc00bv07jq4i8pdklo`

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

## Bloque `cmdrgelua05c307gmbvuoa644`

Click the button below to expand and see a sample code snippet.

## Bloque `cmdrgelua05c407gm3ut41rue`

Dataflow deduplication with Python

### Estado visible: Dataflow deduplication with Python

Dataflow deduplication with Python

# The CombineFn is the robust, production-grade pattern for stateful reduction.

import apache_beam as beam

class GetLatestRecordFn(beam.CombineFn):

"""

A CombineFn to find the record with the latest timestamp.

This is inherently skew-resistant.

"""

def create_accumulator(self):

# The initial state is a placeholder for (record, timestamp)

return (None, float('-inf'))

def add_input(self, accumulator, new_record):

# Compare the new record's timestamp with the latest one seen so far.

current_record, max_timestamp = accumulator

new_timestamp = new_record['event_timestamp']

if new_timestamp > max_timestamp:

return (new_record, new_timestamp)

return accumulator

def merge_accumulators(self, accumulators):

# Merge the pre-combined results from different workers.

return max(accumulators, key=lambda acc: acc[1])

def extract_output(self, final_accumulator):

# The final output is just the record itself.

return final_accumulator[0]

# --- In the pipeline ---

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `f2249cdafc0333fe` | Provenance: `visible_rise_state_not_full_coverage`

latest_records = (p

| 'ReadData' >> beam.io.Read
(opens in a new tab)
(...)

| 'KeyByTransactionId' >> beam.WithKeys(lambda r: r['transaction_id'])

# CombinePerKey is the scalable alternative to GroupByKey for this use case.

| 'SelectLatestRecord' >> beam.CombinePerKey(GetLatestRecordFn())

# The output of CombinePerKey is (key, value), so we extract the value.

| 'ExtractValue' >> beam.Values()

)

## Bloque `cmdrgf76d00bb07jn71rid5gj`

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

## Bloque `cmdricmnp001q07ff5z06grka`

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

## Bloque `cmdrgf6dw007x07jg924qhjxv`

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

## Bloque `cmhp1zrip06y907i37yxkfm21`

*(sin texto visible)*

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `755c0a22bed2834e` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfwxkbzb029a07l2do6gbk8o`

Transcript

### Estado visible: Transcript

Transcript

A window function performs a calculation across a set of related rows but returns a value for each individual row. Let's look at a step-by-step visual breakdown of the duplication process using a window function.

Let's start with a table of raw data. Notice that transaction ID A123 and C789 have duplicate entries.

Your goal is to keep only the most recent for each one based on the latest event timestamp.

The first step is to create logical groups or windows for each unique transaction ID.

The windows are the set of rows you define and you control the window using the over clause. Inside the over clause, use partition by to define the groups or windows of related data. For example, partition by transaction ID creates a separate window for each unique transaction ID.

Next, you'll use order by. This sorts the rows within each window and is essential for functions that rely on order. Like calculating a running total or assigning a rank. Here, the records in each are now sorted by the event timestamp in descending order. This pushes the most recent record to the top of its group.

Now you'll apply the row number function. It assigns a sequential rank to each row within its window, following the new sorted order. The most recent record in each group is now easily identifiable with rank equals 1.

Finally, simply filter the data to keep only the rows where the rank is one. This leaves you with a clean deduplicated data set, where you have deterministically kept the latest record for every transaction. This guarantees you get the exact same result every time, a problem that simpler deduplication methods can't solve.

## Bloque `cmdrgf9rm00ki07kmabxk5sjr`

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e5dd99c8bfb019b1` | Provenance: `visible_rise_state_not_full_coverage`

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

## Bloque `cmdssznzh008b07efejh47fj1`

# The window function is the production-standard for deterministic deduplication in Spark.
from pyspark.sql import Window
from pyspark.sql.functions import row_number

# 1. Define the window specification.
# Partition by the unique key and order by timestamp to find the latest record.
window_spec = Window.partitionBy("transaction_id").orderBy(df.event_timestamp.desc())

# 2. Add the rank column, then filter to keep only the latest record (rank=1).
# The original schema is preserved without a complex aggregation.
clean_df = (df.withColumn("rank", row_number().over(window_spec))
 .filter("rank = 1")
 .drop("rank")) # Drop the temporary rank column

## Bloque `cmdsxpq4q064t07in310i6jv0`

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

## Bloque `cmdsxpq4q064u07inckl54b5y`

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

### Estado visible: control 0

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `9f47a2945b3cbe1e` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: control 1

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

## Bloque `cmf7gtte1004o07a95bup4x4i`

Semantic deduplication

## Bloque `cmf7gtmo2005007b4hoxz8llu`

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `a160f3e111ab2cac` | Provenance: `visible_rise_state_not_full_coverage`

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

## Bloque `cmdrid0t9000z07h09r416cjy`

*(sin texto visible)*

## Bloque `cmhp68gvg00on07a7axzh2y4k`

Review

## Bloque `cmfwxuw2q005i07djbsrzgcgs`

Match the duplicate type with its description:

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Key-based duplicates
Selectable item
Exact duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT

Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

### [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `7faf88addfc5dd11` | Provenance: `visible_rise_state_not_full_coverage`

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.

Imagen visible: `images/3847b7ff300edd35.png`
Descripción: " "

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 18. Deduplication with Serverless for Apache Spark (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808

### [page] Control data quality in batch data pipelines - Deduplication with Serverless for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `201942daa31e9a77` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Deduplication with Serverless for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `133eadb4a8e24481` | Provenance: `recovered_local_resource`

## Deduplication with Serverless for Apache Spark

Deduplication with Serverless for Apache Spark

Manage corrupted data

Cymbal Superstore collects customer data from multiple sources. Without proper cleansing, the same customer can appear multiple times, corrupting sales reports and marketing analytics. This is a common data quality challenge. Your goal is to ensure every customer is represented only once.

Duplicate data is a critical challenge in any data platform. When Cymbal Superstore ingests customer information from its website, mobile app, and internal CRM, the same customer might appear multiple times. This can lead to inaccurate analytics and flawed business decisions.

Cymbal needs to periodically analyze data.

This demo will follow a three-step process.

Source Data: The process starts with a clean, sampled Iceberg table in a Cloud Storage bucket.

Execution: Serverless Apache Spark job intentionally duplicates the data to simulate the real-world problem. Then, it processes the data for deduplication.

Validation: The original, duplicated, and final tables can all be queried in BigQuery to verify row counts and confirm the process was successful.

The window function pattern

The core of this demo is a common and highly efficient pattern for deduplication in Spark. It uses a window function to isolate duplicate records without requiring expensive joins or shuffles.

Click each tab to learn more about the key functions used.

GROUP
SEQUENCE
RANK

Window.partitionBy()

This function creates logical groups of data. Think of it like putting all identical items into separate boxes.

### [recovered_html_bundle] html_bundle: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `f7222ca62d9ca6e1` | Provenance: `recovered_local_resource`

By partitioning by every column in the DataFrame (*[col(c) for c in df.columns]), we are telling Spark to create a new "box" for each unique combination of values across an entire row.

This is the key to identifying exact duplicates.

The PySpark script

Watch how this code is implemented to deduplicate a batch data pipeline on Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Click the buttons for the full scripts and code used in the demo.

Demo code: duplicate_data.py
Demo Execution Steps

Review

Your data engineering team is tasked with building a reliable master customer list by combining data from multiple sources, including a website, a mobile app, and third-party partners.

The process often results in duplicate records, which compromises the integrity of analytics. To resolve this, the team implements a scalable and efficient deduplication pattern.

What is the foundational first step in this pattern for isolating identical records?

Assigning a sequence number to each row to determine which one to keep.

Logically partitioning the data so that all identical rows are grouped together.

Filtering the dataset to remove all rows that have been flagged as duplicates.

Enriching the data by joining it with another dataset to add more columns.

SUBMIT

Incorrect

Logically partitioning is the correct first step.  Before you can remove duplicates, you must first define them by grouping all identical records together. This partitioning creates distinct "buckets" for each unique record, placing all its duplicates into the same bucket. This is the essential foundation for the entire deduplication process.

### [recovered_html_bundle] html_bundle: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `0bfd9bb095f9e770` | Provenance: `recovered_local_resource`

Assigning a sequence number is the second step. This step, known as ranking, happens after the data has been partitioned into groups. You need the groups first before you can rank the records within them.

Filtering is the final step of the process. You can only remove the duplicate records after they have been both grouped (to identify them) and ranked (to decide which one to keep).

Enriching the data is a different data transformation process called data enrichment. Enrichment is about adding more contextual data to a dataset, not removing duplicates.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Deduplication with Serverless for Apache Spark

Manage corrupted data

Cymbal Superstore collects customer data from multiple sources. Without proper cleansing, the same customer can appear multiple times, corrupting sales reports and marketing analytics. This is a common data quality challenge. Your goal is to ensure every customer is represented only once.

Duplicate data is a critical challenge in any data platform. When Cymbal Superstore ingests customer information from its website, mobile app, and internal CRM, the same customer might appear multiple times. This can lead to inaccurate analytics and flawed business decisions.

Cymbal needs to periodically analyze data.

This demo will follow a three-step process.

Source Data: The process starts with a clean, sampled Iceberg table in a Cloud Storage bucket.

Execution: Serverless Apache Spark job intentionally duplicates the data to simulate the real-world problem. Then, it processes the data for deduplication.

### [recovered_html_bundle] html_bundle: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `44d618d853966062` | Provenance: `recovered_local_resource`

Validation: The original, duplicated, and final tables can all be queried in BigQuery to verify row counts and confirm the process was successful.

The window function pattern

The core of this demo is a common and highly efficient pattern for deduplication in Spark. It uses a window function to isolate duplicate records without requiring expensive joins or shuffles.

Click each tab to learn more about the key functions used.

GROUP
SEQUENCE
RANK

Window.partitionBy()

This function creates logical groups of data. Think of it like putting all identical items into separate boxes.

By partitioning by every column in the DataFrame (*[col(c) for c in df.columns]), we are telling Spark to create a new "box" for each unique combination of values across an entire row.

This is the key to identifying exact duplicates.

The PySpark script

Watch how this code is implemented to deduplicate a batch data pipeline on Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Click the buttons for the full scripts and code used in the demo.

Demo code: duplicate_data.py
Demo Execution Steps

Review

Your data engineering team is tasked with building a reliable master customer list by combining data from multiple sources, including a website, a mobile app, and third-party partners.

The process often results in duplicate records, which compromises the integrity of analytics. To resolve this, the team implements a scalable and efficient deduplication pattern.

What is the foundational first step in this pattern for isolating identical records?

Assigning a sequence number to each row to determine which one to keep.

Logically partitioning the data so that all identical rows are grouped together.

### [recovered_html_bundle] html_bundle: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `a3b02d892ca58358` | Provenance: `recovered_local_resource`

Filtering the dataset to remove all rows that have been flagged as duplicates.

Enriching the data by joining it with another dataset to add more columns.

SUBMIT

Incorrect

Logically partitioning is the correct first step.  Before you can remove duplicates, you must first define them by grouping all identical records together. This partitioning creates distinct "buckets" for each unique record, placing all its duplicates into the same bucket. This is the essential foundation for the entire deduplication process.

Assigning a sequence number is the second step. This step, known as ranking, happens after the data has been partitioned into groups. You need the groups first before you can rank the records within them.

Filtering is the final step of the process. You can only remove the duplicate records after they have been both grouped (to identify them) and ranked (to decide which one to keep).

Enriching the data is a different data transformation process called data enrichment. Enrichment is about adding more contextual data to a dataset, not removing duplicates.

TAKE AGAIN

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `2a741c9b57db2e47` | Provenance: `visible_rise_state_not_full_coverage`

# Deduplication with Serverless for Apache Spark

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
Identificador Rise: `5wD65bfKAKgx_58XwP8knhXHgcr87n-l`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmesp1utp01we07k3cgyr910u`

Manage corrupted data

## Bloque `cmesp1utp01wf07k30jil27fz`

Cymbal Superstore collects customer data from multiple sources. Without proper cleansing, the same customer can appear multiple times, corrupting sales reports and marketing analytics. This is a common data quality challenge. Your goal is to ensure every customer is represented only once.

Duplicate data is a critical challenge in any data platform. When Cymbal Superstore ingests customer information from its website, mobile app, and internal CRM, the same customer might appear multiple times. This can lead to inaccurate analytics and flawed business decisions.

## Bloque `cmesp1utp01wg07k3gtn38eny`

Cymbal needs to periodically analyze data.

This demo will follow a three-step process.

Source Data: The process starts with a clean, sampled Iceberg table in a Cloud Storage bucket.

Execution: Serverless Apache Spark job intentionally duplicates the data to simulate the real-world problem. Then, it processes the data for deduplication.

Validation: The original, duplicated, and final tables can all be queried in BigQuery to verify row counts and confirm the process was successful.

## Bloque `cmesp1utp01wi07k32093ghv0`

The window function pattern

## Bloque `cmesp1utp01wj07k3bpszc2wo`

The core of this demo is a common and highly efficient pattern for deduplication in Spark. It uses a window function to isolate duplicate records without requiring expensive joins or shuffles.

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `5c3f0a2377e8299a` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmeswxlzt01wl07jh1gvx2h4i`

Click each tab to learn more about the key functions used.

## Bloque `cmeswxlzt01wm07jhf0hzhsuy`

GROUP
SEQUENCE
RANK

Window.partitionBy()

This function creates logical groups of data. Think of it like putting all identical items into separate boxes.

By partitioning by every column in the DataFrame (*[col(c) for c in df.columns]), we are telling Spark to create a new "box" for each unique combination of values across an entire row.

This is the key to identifying exact duplicates.

### Estado visible: SEQUENCE

GROUP
SEQUENCE
RANK

row_number().over(window_spec)

Once the data is partitioned, this function iterates over each "box" (or window) and assigns a sequential number to every row inside it, starting from 1.

If a box contains three identical rows, they will be numbered 1, 2, and 3 respectively.

### Estado visible: RANK

GROUP
SEQUENCE
RANK

.filter(col(&quot;rownum&quot;) == 1)

This is the final, decisive step. After ranking, we simply filter the entire dataset to keep only the rows that received a rownum of 1.

Any row with a number greater than 1 is, by definition, a duplicate and is discarded. This leaves us with a single instance of every unique record.

## Bloque `cmesp1utq01wp07k330qwbnzd`

The PySpark script

Watch how this code is implemented to deduplicate a batch data pipeline on Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp252x5000d07f53uj5dolc`

*(sin texto visible)*

## Bloque `cmesp1utq01x607k3di468t6s`

Transcript

### Estado visible: Transcript

Transcript

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `b3bbd5b2c001a0b8` | Provenance: `visible_rise_state_not_full_coverage`

Proactive testing ensures that a data pipeline's deduplication logic is robust before it's applied to live production data. To test the deduplication logic, I'll start with the random events table from the previous demonstration.

The PySpark script for this process contains a specific function designed to remove duplicate data from an Iceberg data frame using window functions.

Let's cover the script's workflow. It starts by reading the data from the specified table, then it intentionally duplicates the data in the source table and writes it to a new table.

Finally, the deduplication function is applied to remove all duplicate records, and it writes the clean, unique data to a final table.

After submitting this logic as a Spark batch job and waiting for it to complete, you can verify the results. The terminal shows that the batch processing job finished successfully, and we had comments that the data was deduplicated and written to a new table.

Going back into BigQuery, we can compare tables. This is the table that was created with the duplications in it, and this can be verified by querying the number of records in the duplicated table. There are 20 records. Moving to the duplicate output table, if I count the rows in this new table, the result tells me there are now ten rows, as expected.

## Bloque `cmesp1utq01wq07k363sy8ifr`

Click the buttons for the full scripts and code used in the demo.

## Bloque `cmesp1utq01wr07k3cy4pc1e7`

Demo code: duplicate_data.py
Demo Execution Steps

### Estado visible: Demo code: duplicate_data.py

Demo code: duplicate_data.py

from pyspark.sql import SparkSession

from pyspark.sql.functions import col, row_number, lit

from pyspark.sql.window import Window

# --- Configuration ---

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `c9fc01ff5ff0b076` | Provenance: `visible_rise_state_not_full_coverage`

# Define your GCS paths for the Iceberg and BigQuery jars

ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"

ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties

CATALOG_NAME = "bqms"

CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"

CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"

WAREHOUSE_PATH = "gs://<your-bucket-name>/warehouse"

GCP_PROJECT = "<your-project-name>"

GCP_LOCATION = "<your-region>"

# Input and output table names

INPUT_EVENTS_TABLE = f"{CATALOG_NAME}.ecommerce.random_events_sampled"

DUPLICATE_EVENTS_TABLE = f"{CATALOG_NAME}.ecommerce.random_events_duplicated"

DE_EVENTS_TABLE = f"{CATALOG_NAME}.ecommerce.random_events_de_duplicated"

def remove_duplicate_events(df):

"""

Removes duplicate rows from the specified DataFrame.

Args:

df (pyspark.sql.DataFrame): The input DataFrame.

Returns:

pyspark.sql.DataFrame: The DataFrame without duplicate rows.

"""

try:

# Create a window specification to partition by all columns and order by a dummy column

window_spec = Window.partitionBy(*[col(c) for c in df.columns]).orderBy(lit(0))

# Assign a row number to each row within each partition

df_with_rownum = df.withColumn("rownum", row_number().over(window_spec))

# Filter out rows where row number is not 1 (i.e., keep only the first occurrence of each duplicate)

df_without_duplicates = df_with_rownum.filter(col("rownum") == 1).drop("rownum")

return df_without_duplicates

except Exception as e:

print(f"Error removing duplicates: {e}")

raise e

# --- SparkSession Initialization ---

# Create a SparkSession with the necessary Iceberg and BigQuery configurations.

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `9946c2ed65102f85` | Provenance: `visible_rise_state_not_full_coverage`

spark = (

SparkSession.builder.appName("RandomlySampledEvents")

.config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")

.config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.catalog-impl", CATALOG_BIGQUERY_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.warehouse", WAREHOUSE_PATH)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_project", GCP_PROJECT)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_location", GCP_LOCATION)

# Ensure Iceberg extensions are enabled for Spark SQL

.config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

.getOrCreate()

)

spark.sparkContext.setLogLevel("WARN")

try:

# --- Read Data ---

print(f"Reading data from {INPUT_EVENTS_TABLE}")

source_df = spark.table(INPUT_EVENTS_TABLE)

# --- Duplicate Data (x2) ---

print(f"Duplicating data (x2) and writing to {DUPLICATE_EVENTS_TABLE}")

duplicated_df = source_df.union(source_df)

duplicated_df.writeTo(DUPLICATE_EVENTS_TABLE).using("iceberg").createOrReplace()

# --- Read Data from Duplicated table ---

print(f"Reading data from {DUPLICATE_EVENTS_TABLE}")

duplicated_rep_df = spark.table(DUPLICATE_EVENTS_TABLE)

# --- Removing duplicates from duplicated table ---

print(f"Removing duplicates from {DUPLICATE_EVENTS_TABLE} AND written to {DE_EVENTS_TABLE}")

deduplicated_original_df = remove_duplicate_events(duplicated_rep_df)

deduplicated_original_df.writeTo(DE_EVENTS_TABLE).using("iceberg").createOrReplace()

print(f"Processing finished successfully")

except Exception as e:

print(f"An error occurred: {e}")

raise e

finally:

# Stop the SparkSession

spark.stop()

Demo Execution Steps

### Estado visible: Demo Execution Steps

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `f6a370e928ec61b4` | Provenance: `visible_rise_state_not_full_coverage`

Demo code: duplicate_data.py
Demo Execution Steps

export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar

export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

gcloud dataproc batches submit pyspark duplicate_data.py     --deps-bucket=gs://<your-bucket-name>    --network=<your-network>     --region=<your-region>     --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR   --version=2.2 --project google.com:hadoop-cloud-dev

## Bloque `cmesp1u5k003m08eqa1to1tjy`

*(sin texto visible)*

## Bloque `cmfx0ud7300x107gl6s524oem`

Review

## Bloque `cmfx0ud3h002007clb8k14e4r`

Your data engineering team is tasked with building a reliable master customer list by combining data from multiple sources, including a website, a mobile app, and third-party partners.

The process often results in duplicate records, which compromises the integrity of analytics. To resolve this, the team implements a scalable and efficient deduplication pattern.

What is the foundational first step in this pattern for isolating identical records?

Assigning a sequence number to each row to determine which one to keep.

Logically partitioning the data so that all identical rows are grouped together.

Filtering the dataset to remove all rows that have been flagged as duplicates.

Enriching the data by joining it with another dataset to add more columns.

SUBMIT

Incorrect

### [rise_deep_observation] Observación: 592808
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `d6954421c501b08a` | Provenance: `visible_rise_state_not_full_coverage`

Logically partitioning is the correct first step.  Before you can remove duplicates, you must first define them by grouping all identical records together. This partitioning creates distinct "buckets" for each unique record, placing all its duplicates into the same bucket. This is the essential foundation for the entire deduplication process.

Assigning a sequence number is the second step. This step, known as ranking, happens after the data has been partitioned into groups. You need the groups first before you can rank the records within them.

Filtering is the final step of the process. You can only remove the duplicate records after they have been both grouped (to identify them) and ranked (to decide which one to keep).

Enriching the data is a different data transformation process called data enrichment. Enrichment is about adding more contextual data to a dataset, not removing duplicates.

TAKE AGAIN

Imagen visible: `images/0bbc293274e6db43.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 19. Deduplication with Dataflow (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809

### [page] Control data quality in batch data pipelines - Deduplication with Dataflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `dec1a99534aa1017` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Deduplication with Dataflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `4825ba5532a8303a` | Provenance: `recovered_local_resource`

## Deduplication with Dataflow

Deduplication with Dataflow

Handling source duplicates in batch pipelines

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

This works in three steps:

Click each button to expand the 3 items and learn more.

Extract a Unique Key
Apply the Transform
Windowing

Code example: Deduplicating a Batch PCollection

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
    raw_data = p | 'Create' >> beam.Create([
        {'id': 1, 'value': 'A'},
        {'id': 2, 'value': 'B'},
        {'id': 1, 'value': 'A'}, # Duplicate record
        {'id': 3, 'value': 'C'},
        {'id': 2, 'value': 'B'}  # Another duplicate
    ])

# Deduplicate based on the 'id' field
    deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `bd1f5f5f48bc3325` | Provenance: `recovered_local_resource`

# Log the results
    deduplicated_data | 'Log' >> beam.Map(print)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

Method 2: Post-processing deduplication in BigQuery

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

This works in three steps:

Click each button to expand the 3 items and learn more.

Load All Data
Execute a SQL Query
Deduplicate with SQL

Code example: Using MERGE in BigQuery

MERGE INTO `<project>.<dataset>.final_table` T
USING (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
  FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
  INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `708fdb50733d52eb` | Provenance: `recovered_local_resource`

Adds latency between the initial data load and when the final, clean data is available.

Choosing the right method

Consideration

Apache Beam
Deduplicate

BigQuery
Post-processing

Primary advantage

Simplicity and clarity within the pipeline code.

Leverages BigQuery's processing power, which is often more cost-effective for large batch loads.

Pipeline logic

Data is cleansed before it reaches the sink.

Keeps the Dataflow pipeline logic as simple as possible (e.g., just load the data).

Ideal use case

Pipelines writing to sinks that lack powerful deduplication features (like flat files in Cloud Storage).

Use cases where a slight delay between the initial data load and its availability in a final, clean table is acceptable.

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Deduplication with Dataflow

Handling source duplicates in batch pipelines

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `8a748f7e698acf4b` | Provenance: `recovered_local_resource`

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

This works in three steps:

Click each button to expand the 3 items and learn more.

Extract a Unique Key
Apply the Transform
Windowing

Code example: Deduplicating a Batch PCollection

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
    raw_data = p | 'Create' >> beam.Create([
        {'id': 1, 'value': 'A'},
        {'id': 2, 'value': 'B'},
        {'id': 1, 'value': 'A'}, # Duplicate record
        {'id': 3, 'value': 'C'},
        {'id': 2, 'value': 'B'}  # Another duplicate
    ])

# Deduplicate based on the 'id' field
    deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

# Log the results
    deduplicated_data | 'Log' >> beam.Map(print)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

Method 2: Post-processing deduplication in BigQuery

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `1ffca4dfadd79323` | Provenance: `recovered_local_resource`

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

This works in three steps:

Click each button to expand the 3 items and learn more.

Load All Data
Execute a SQL Query
Deduplicate with SQL

Code example: Using MERGE in BigQuery

MERGE INTO `<project>.<dataset>.final_table` T
USING (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
  FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
  INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

Choosing the right method

Consideration

Apache Beam
Deduplicate

BigQuery
Post-processing

Primary advantage

Simplicity and clarity within the pipeline code.

Leverages BigQuery's processing power, which is often more cost-effective for large batch loads.

Pipeline logic

Data is cleansed before it reaches the sink.

Keeps the Dataflow pipeline logic as simple as possible (e.g., just load the data).

Ideal use case

### [recovered_html_bundle] html_bundle: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `854fc83dccdebe3a` | Provenance: `recovered_local_resource`

Pipelines writing to sinks that lack powerful deduplication features (like flat files in Cloud Storage).

Use cases where a slight delay between the initial data load and its availability in a final, clean table is acceptable.

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `c4e6a5c660517aba` | Provenance: `visible_rise_state_not_full_coverage`

# Deduplication with Dataflow

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
Identificador Rise: `otS02DydWgmdYlD00iIv-q1czxI-rENO`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmeuatd4j012u07jh02k9eep5`

Handling source duplicates in batch pipelines

## Bloque `cmeuatd1v002c07efgfiw1fnd`

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

## Bloque `cmeuatjzo002f07fm74i8fsj7`

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

## Bloque `cmeuatvwd015607g2gpmz0cnk`

This works in three steps:

Click each button to expand the 3 items and learn more.

## Bloque `cmeuatvwd015707g2f6fw277o`

Extract a Unique Key
Apply the Transform
Windowing

### Estado visible: Extract a Unique Key

Extract a Unique Key

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `58b3a1e720a262f9` | Provenance: `visible_rise_state_not_full_coverage`

You'll first need to derive a unique key from each data record that identifies it. This could be a single field like a transaction_id or a composite key made from multiple fields.

For a collection of complex objects (like dictionaries), you provide a function (lambda) to extract a unique key.

Apply the Transform
Windowing

### Estado visible: Apply the Transform

Extract a Unique Key
Apply the Transform

Use the Deduplicate transform (e.g., Deduplicate.by(key_function)) to filter out records with a key that has already been processed.

Windowing

### Estado visible: Windowing

Extract a Unique Key
Apply the Transform
Windowing

For batch pipelines, you don't need to specify a time duration. The transform will operate over the entire input PCollection.

## Bloque `cmeuaup9h010a07luf05t2381`

Code example: Deduplicating a Batch PCollection

## Bloque `cmeuau8ha002t07cr9xuc32bg`

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
 raw_data = p | 'Create' >> beam.Create([
 {'id': 1, 'value': 'A'},
 {'id': 2, 'value': 'B'},
 {'id': 1, 'value': 'A'}, # Duplicate record
 {'id': 3, 'value': 'C'},
 {'id': 2, 'value': 'B'} # Another duplicate
 ])

# Deduplicate based on the 'id' field
 deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

# Log the results
 deduplicated_data | 'Log' >> beam.Map(print)

## Bloque `cmeubfcbc002i07g06fhyb3jm`

The benefits and drawbacks of this method

## Bloque `cmeubcpw700tf347htg4wdg49`

Click each flashcard to learn more.

## Bloque `cmeuaup9h010b07lu316g8k6v`

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `9f3d804f4964ea97` | Provenance: `visible_rise_state_not_full_coverage`

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

### Estado visible: control 0

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

### Estado visible: control 1

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

### Estado visible: control 2

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

### Estado visible: control 3

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `44a045e5a96c652d` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmeuaxgtx002g07b98cp2amx0`

Method 2: Post-processing deduplication in BigQuery

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

## Bloque `cmeuaxr9s014r07jh51osd2js`

This works in three steps:

Click each button to expand the 3 items and learn more.

## Bloque `cmeuaxr9s014s07jh59d51khv`

Load All Data
Execute a SQL Query
Deduplicate with SQL

### Estado visible: Load All Data

Load All Data

Run your Dataflow pipeline to load all records—including duplicates—into a staging table in BigQuery.

Execute a SQL Query
Deduplicate with SQL

### Estado visible: Execute a SQL Query

Load All Data
Execute a SQL Query

Use a process like a BigQuery scheduled query, Dataform, or Cloud Composer to periodically run a SQL query on the staging table.

Deduplicate with SQL

### Estado visible: Deduplicate with SQL

Load All Data
Execute a SQL Query
Deduplicate with SQL

This SQL query will copy only unique records from the staging table into your final production table. A common and powerful way to do this is with a MERGE statement, which can update existing records and insert new ones while ignoring duplicates.

## Bloque `cmeuaxzjc002h07ef0mjtbwa8`

Code example: Using MERGE in BigQuery

## Bloque `cmeuayk97002i07ef49rjdnby`

MERGE INTO `<project>.<dataset>.final_table` T
USING (
 SELECT *,
 ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
 FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
 INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

## Bloque `cmeuc6zqi00an347hc9nkhwkc`

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `99294373c9583311` | Provenance: `visible_rise_state_not_full_coverage`

The benefits and drawbacks of this method

## Bloque `cmeuayuzt016z07g2fmx8bvbq`

Click each flashcard to learn more.

## Bloque `cmeuayuzt017007g28604hubl`

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

### Estado visible: control 0

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

### Estado visible: control 1

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

### Estado visible: control 2

Click to flip

Benefits

Click to flip

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `f273f6c1bf80fb15` | Provenance: `visible_rise_state_not_full_coverage`

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

### Estado visible: control 3

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

## Bloque `cmeudn8v300nr347hohoaq8nk`

Choosing the right method

## Bloque `cmeudnwa8023e07lu3we3hnk1`

Consideration

Apache Beam
Deduplicate

BigQuery
Post-processing

Primary advantage

Simplicity and clarity within the pipeline code.

Leverages BigQuery's processing power, which is often more cost-effective for large batch loads.

Pipeline logic

Data is cleansed before it reaches the sink.

Keeps the Dataflow pipeline logic as simple as possible (e.g., just load the data).

Ideal use case

Pipelines writing to sinks that lack powerful deduplication features (like flat files in Cloud Storage).

Use cases where a slight delay between the initial data load and its availability in a final, clean table is acceptable.

## Bloque `cmeuawkmh002907g9f8im6gq5`

*(sin texto visible)*

## Bloque `cmfxa5qkx001207ep38la0i24`

### [rise_deep_observation] Observación: 592809
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
ID: `4ae28de59c29da06` | Provenance: `visible_rise_state_not_full_coverage`

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 20. Validate Data Quality for a Batch Data Pipeline using Serverless for Apache Spark (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/53/labs/592810

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `965816ae2f0cd465` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/53/labs/592810

#### Checkpoints

Enable the Dataproc API

Check my progress

/ 20

Create a BigQuery dataset

Check my progress

/ 20

Prepare the PySpark Data Quality Script

Check my progress

/ 20

Run the Batch Pipeline

Check my progress

/ 20

Verify the Data in BigQuery

Check my progress

/ 20

Enable the Dataproc API

Check my progress

/ 20

Create a BigQuery dataset

Check my progress

/ 20

Prepare the PySpark Data Quality Script

Check my progress

/ 20

Run the Batch Pipeline

Check my progress

/ 20

Verify the Data in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark from Google Cloud is a fully-managed service that simplifies running Spark batch workloads without managing infrastructure. This pattern provides a robust approach for ETL (Extract, Transform, Load) workflows, ensuring that only high-quality data lands in your analytical systems.

### The challenge

Raw data ingested into a data lake often contains imperfections such as missing values, incorrect formats, or invalid entries. Loading this data directly into an analytical warehouse can corrupt reports and lead to poor business decisions.

### The solution

Create an automated data quality pipeline. This pipeline intercepts raw data, applies a set of validation rules, and then intelligently routes the data. Clean records are sent to the production data warehouse, while records that fail validation are sent to a "dead-letter queue" (DLQ) for inspection and remediation.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `5e21471f415b2f44` | Provenance: `extracted_page`

In this lab, you will build this solution by running a custom PySpark job on Serverless for Apache Spark. The job will:

1. Read a raw CSV file from a Cloud Storage bucket.
2. Apply data quality rules to validate each record.
3. Load the clean, valid records into a BigQuery table.
4. Write the invalid records to a separate DLQ bucket in Cloud Storage.

This pattern ensures that your data warehouse remains pristine and provides a clear, auditable process for handling data errors.

### Enterprise use cases

- **E-commerce**: A pipeline validates incoming order data, ensuring product IDs are valid and customer emails are correctly formatted before loading into a sales analytics BigQuery table. Invalid orders are routed to a DLQ for manual review.
- **Healthcare**: A system processes patient records, validating that medical codes exist and dates are in the correct format. Records with errors are sent to a secure DLQ bucket for data stewardship review to ensure compliance.
- **Finance**: A daily pipeline ingests stock market data, checking for null values in critical fields like `close_price`. Incomplete ticker data is sent to a DLQ, preventing corruption of time-series analysis models.

### Objectives

In this lab, you will learn how to:

- Explore the pre-configured lab environment provisioned by Terraform.
- Complete the environment setup by creating a BigQuery dataset.
- Write a commented, custom PySpark script with data quality and routing logic.
- Configure and execute a Spark batch job on a custom, secure VPC network.
- Verify the clean data output in a BigQuery table.
- Review the invalid records in the Cloud Storage DLQ.

---

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `85ca145b9737ccb6` | Provenance: `extracted_page`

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

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `d014870291d85439` | Provenance: `extracted_page`

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

---

## Your Lab Environment

When you begin this lab, a Terraform script runs to automatically provision most of the necessary infrastructure and resources. The following have been created for you:

- **Project ID** =
- **Region** =
- **Zone** =
- **A custom VPC Network** (`spark-network`) and Subnet (`spark-subnet`) configured with the required network access for Serverless for Apache Spark.
- **Two Cloud Storage buckets**:

1. A **main bucket** (gs://-main-bucket) used for storing your PySpark script (`scripts/`), the raw input data (`source/`), and as a temporary staging area for the BigQuery connector.
  2. A **DLQ bucket** (gs://-dlq-bucket) dedicated to storing invalid records.
- **A raw data file**: A Python script has automatically generated and uploaded a **1,000-record CSV file** (`source/customer_contacts_1000.csv`) to the main bucket. Approximately **20%** of these records contain intentional imperfections (e.g., missing IDs, invalid emails) to test your pipeline.

Your goal is to write a script that can identify and separate the good records from the bad ones and then load them into the correct destinations.

#### Note on Bucket Strategy:

For simplicity in this lab, the main bucket is used for scripts, source data, and BigQuery temporary staging. In production environments, it is a best practice to use three separate buckets: one for raw/input data, one for the dead-letter queue, and a dedicated bucket for temporary staging data used by connectors like the BigQuery connector. This provides better isolation, security, and lifecycle management.

---

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `4c440714c49bfea9` | Provenance: `extracted_page`

## Task 1. Explore the Environment and Prepare Services

First, you'll confirm that the lab resources were created correctly and preview the source data you will be working with.

### Confirm the Cloud Storage buckets

1. In the Google Cloud Console, use the **Navigation menu** (☰) to go to **Cloud Storage > Buckets**.
2. Confirm that you see two buckets listed: one ending in `-main-bucket` and another ending in `-dlq-bucket`.

### Preview the raw data and enable the API

1. **Activate Cloud Shell**.
2. Run the following command to view the header and the first 10 records of the raw CSV file located in your main bucket.

gsutil cat gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/source/customer\_contacts\_1000.csv | head -n 11
3. Before you can run a job, you must enable the Dataproc API. Run the following command in Cloud Shell to enable it:

gcloud services enable dataproc.googleapis.com

Click **Check my progress** to verify your performed task.

Enable the Dataproc API.

## Task 2. Prepare the BigQuery Environment

Your Terraform script has set up the network and storage, but you still need to create the destination BigQuery dataset where your clean data will be loaded.

### Create the dataset

1. In **Cloud Shell**, run the following command to create a new BigQuery dataset named `customer_data_clean`.

bq mk customer\_data\_clean
2. You can now validate that the dataset was created successfully in the console. Use the **Navigation Menu** (☰) to go to **BigQuery**. In the **Classic explorer** panel, click the arrow next to your project ID to expand its contents, and you should see your new `customer_data_clean` dataset.

Click **Check my progress** to verify your performed task.

Create a BigQuery dataset.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `b46c0779ea7f6fdc` | Provenance: `extracted_page`

## Task 3. Prepare the PySpark Data Quality Script

Now, create the custom PySpark script that contains the logic for validating the data. The script's logic is straightforward:

- it reads the source CSV file from Cloud Storage into a DataFrame,
- applies a series of validation rules to check for null IDs and valid email formats,
- splits the DataFrame into two—one with clean records and one with invalid records, and finally,
- writes the clean data to BigQuery and the invalid data to the DLQ bucket in Cloud Storage.

### Write and upload the script

1. In **Cloud Shell**, create the PySpark script file named `customer_dq.py`.

nano customer\_dq.py
2. Paste the following commented Python code into the `nano` editor.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `b587c59512b7f1c2` | Provenance: `extracted_page`

# Import necessary libraries
   import sys
   from pyspark.sql import SparkSession
   from pyspark.sql.functions import col, when
   # This script expects 1 command-line argument:
   # 1. The destination BigQuery table path in format 'dataset.table'
   if len(sys.argv) != 2:
   print("Usage: customer\_dq.py <bq\_dataset\_table>")
   sys.exit(-1)
   # Assign command-line argument to variable
   bq\_dataset\_table = sys.argv[1]
   # Lab variables are substituted here when the lab runs
   bq\_project = "{{{project\_0.project\_id|Project\_ID}}}"
   gcs\_source\_path = f"gs://{bq\_project}-main-bucket/source/customer\_contacts\_1000.csv"
   gcs\_dlq\_path = f"gs://{bq\_project}-dlq-bucket/errors/"
   # Initialize a new Spark Session
   spark = SparkSession.builder.appName("Customer DQ Check").getOrCreate()
   # Step 1: Read the source CSV data from the GCS bucket
   df = spark.read.option("header", "true").option("inferSchema", "true").csv(gcs\_source\_path)
   # Step 2: Define the Data Quality rules
   # Rule 1: The 'id' column must not be null.
   dq\_rule\_id = col("id").isNotNull()
   # Rule 2: The 'email' column must not be null and must match a valid email format regex.
   email\_regex = r"^[a-zA-Z0-9.\_%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
   dq\_rule\_email = col("email").isNotNull().\_\_and\_\_(col("email").rlike(email\_regex))
   # Step 3: Apply rules and split the DataFrame into clean and error records
   df\_with\_dq = df.withColumn("dq\_passed", when(dq\_rule\_id.\_\_and\_\_(dq\_rule\_email), True).otherwise(False))
   clean\_df = df\_with\_dq.filter(col("dq\_passed") == True).drop("dq\_passed")
   error\_df = df\_with\_dq.filter(col("dq\_passed") == False).drop("dq\_passed")
   # Step 4: Write the clean records to the specified BigQuery table
   # The BigQuery

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `0dc520513397d2ad` | Provenance: `extracted_page`

connector requires a temporary GCS bucket NAME.
   temp\_gcs\_bucket\_name = f"{bq\_project}-main-bucket"
   clean\_df.write \
   .format("bigquery") \
   .option("table", bq\_dataset\_table) \
   .option("temporaryGcsBucket", temp\_gcs\_bucket\_name) \
   .option("project", bq\_project) \
   .mode("overwrite") \
   .save()
   # Step 5: Write the error records to the DLQ bucket in GCS as a single CSV file
   error\_df.repartition(1).write \
   .option("header", "true") \
   .mode("overwrite") \
   .csv(gcs\_dlq\_path)
   # Stop the Spark session
   spark.stop()

**Critical Note** Ensure the final line of the script is `spark.stop()`. Delete anything that is below it, such as `</bq_dataset_table>`.

3. Press **CTRL+X**, then **Y**, and then **Enter** to save and exit `nano`.
4. Upload your new PySpark script to the main Cloud Storage bucket.

# The command below uploads the script to a 'scripts' folder in the main data bucket
   gcloud storage cp customer\_dq.py gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/scripts/

Click **Check my progress** to verify your performed task.

Prepare the PySpark Data Quality Script.

## Task 4. Configure and Run the Batch Pipeline

With the script uploaded, you can now configure and submit the job to Serverless for Apache Spark.

### Execute the Spark job

1.  Set the following environment variables in **Cloud Shell**. These variables create shortcuts to the resources provisioned by Terraform.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `bfdbe1e6a8612ca0` | Provenance: `extracted_page`

# The name for the final table in BigQuery
export BQ\_TABLE="valid\_customers"
# The BigQuery table path in 'dataset.table' format
export BQ\_DATASET\_TABLE="customer\_data\_clean.${BQ\_TABLE}"
# The path to the 1000-record source CSV file
export GCS\_SOURCE\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/source/customer\_contacts\_1000.csv"
# The GCS path where error records will be written
export GCS\_DLQ\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-dlq-bucket/errors/"
# The GCS path to the PySpark script you just uploaded
export PYSPARK\_SCRIPT\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/scripts/customer\_dq.py"
# The full URI of the custom subnet created by Terraform
export SUBNET\_URI="projects/{{{project\_0.project\_id |PROJECT\_ID}}}/regions/{{{project\_0.default\_region |REGION}}}/subnetworks/spark-subnet"

2. Review the command below before running it. It submits your script as a batch job and passes your environment variables as arguments.

- `--subnet`: This flag is critical. It tells the job to run within the secure, custom `spark-subnet` created by Terraform, which is a security best practice.
   - `--deps-bucket`: This flag specifies a GCS bucket for staging job dependencies.
   - `--`: This double-dash separates the `gcloud` command's flags from the arguments that will be passed directly to your PySpark script.
3. Run the command to submit the job:

gcloud dataproc batches submit pyspark $PYSPARK\_SCRIPT\_PATH \
   --version=2.1 \
   --batch="customer-dq-job-$(date +%s)" \
   --region={{{project\_0.default\_region |REGION}}} \
   --subnet=$SUBNET\_URI \
   --deps-bucket=gs://{{{project\_0.project\_id |PROJECT\_ID}}}-main-bucket \
   -- \
   $BQ\_DATASET\_TABLE

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `707329ae8fed83df` | Provenance: `extracted_page`

**Note:** The job will take 3-5 minutes to complete. You can monitor its progress in the Google Cloud Console by navigating to **Managed Apache Spark > Serverless > Batches**.

Click **Check my progress** to verify your performed task.

Run the Batch Pipeline.

## Task 5. Verify the Clean Data in BigQuery

Now that the pipeline has run, verify that only the clean records were loaded into BigQuery.

### Query the results table

1. In **Cloud Shell**, run a query to count the clean records in the BigQuery table. The count should be approximately 800.

bq query \
   --use\_legacy\_sql=false \
   'SELECT count(\*) as total\_clean\_records FROM `customer\_data\_clean.valid\_customers`;'
2. To view a sample of the clean data, run the following command. The output will show records that all have valid IDs and email formats.

bq query \
   --use\_legacy\_sql=false \
   'SELECT \* FROM `customer\_data\_clean.valid\_customers` LIMIT 10;'

Click **Check my progress** to verify your performed task.

Verify the Data in BigQuery.

## Task 6. Review the Invalid Records in the DLQ

Finally, verify that the records that failed the data quality checks were correctly routed to the DLQ bucket for later analysis.

### Inspect the error files via Cloud Shell

1. In **Cloud Shell**, view a sample of the invalid records in the DLQ bucket. The `head -n 11` command will show the header row plus the first 10 error records.

gcloud storage cat gs://{{{project\_0.project\_id |PROJECT\_ID}}}-dlq-bucket/errors/\*.csv | head -n 11
2. The command should return a sample of the approximately 200 records that failed validation. You will see rows with missing IDs or malformed emails.

Example output:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592810
ID: `dd2d5de86c6b759f` | Provenance: `extracted_page`

id,first\_name,last\_name,email
   ,Isabella,Smith,<REDACTED\_EMAIL>
   12,Michael,Johnson,
   21,Sophia,Williams,sophia.williams@example

### (Optional) Inspect the error files via the console

You can also view the error file directly in the Google Cloud Console:

1. In the **Navigation Menu** (☰), go to **Cloud Storage > Buckets**.
2. Click on the name of the bucket ending in **-dlq-bucket**.
3. Navigate into the `errors/` folder.
4. Click on the name of the `.csv` file to open and view its contents in the browser.

---

## Congratulations!

You have successfully built and tested a production-grade, batch data quality pipeline!

In this lab, you wrote a custom PySpark job to validate and process a file from Cloud Storage, loaded the clean results into a BigQuery table, and routed the invalid records to a DLQ bucket, all within a pre-provisioned, secure network environment. This pattern is a foundational component of modern, reliable data platforms.

### Next steps / Learn more

- Learn more about the BigQuery Connector for Spark in the official [Google Cloud documentation](https://cloud.google.com/dataproc/docs/concepts/connectors/bigquery).
- Discover pre-built solutions for common data tasks in the [Managed Service for Spark Templates GitHub repository](https://github.com/GoogleCloudPlatform/dataproc-templates).

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 21. Orchestration for batch processing (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811

### [page] Orchestrate and monitor batch data pipelines - Orchestration for batch processing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811
ID: `647a28598f49c543` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Orchestration for batch processing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592811

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [recovered_html_bundle] html_bundle: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

### [rise_deep_observation] Observación: 592811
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

## 22. Cloud Composer (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812

### [page] Orchestrate and monitor batch data pipelines - Cloud Composer | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `87d48474b1a44f16` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Cloud Composer | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `48bacd1921240a15` | Provenance: `recovered_local_resource`

## Cloud Composer

Cloud Composer

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. However, some documents will refer to the previous name.

Best practice for orchestration

On Google Cloud, the premier service for workflow orchestration is Cloud Composer, a fully managed service for Apache Airflow.

The anti-pattern

A common error is to use Airflow's generic BashOperator to run a gcloud command-line tool command.

gcloud dataflow jobs run...

gcloud dataproc batches submit pyspark...

Relying on BashOperator to trigger cloud services is a common anti-pattern. However, this approach treats the orchestrator as a simple cron scheduler and misses the deep integration benefits that make Airflow so powerful.

The modern, production-grade approach is to use provider-specific operators.

Provider-specific operators

Provider specific operators are special, pre-built integrations that know exactly how to interact with other Google Cloud services, like Dataflow, Serverless for Apache Spark, and BigQuery. They provide a superior development experience and lead to more secure, reliable, and observable pipelines.

Task

Anti-pattern
(BashOperator)

Best practice
(Provider Operator)

Why it's better

Run a Dataflow job

BashOperator(bash_command
='gcloud ...')

DataflowTemplated
JobStartOperator(...)

Native integration, better error checking, cleaner code.

Run a Spark job

BashOperator(bash_command
='gcloud ...')

DataprocSubmit
JobOperator(...)

Securely manages connections, tracks job status within Airflow.

Run a BigQuery job

BashOperator(bash_command
='bqquery ...')

BigQueryInsert
JobOperator(...)

Handles authentication automatically, can return results to other tasks.

Technical breakdown of production DAG

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `1062f3d590a6febd` | Provenance: `recovered_local_resource`

Now that you've covered the core principles of orchestration and the best practice of using Provider Operators, the best way to solidify that knowledge is to walk through a complete, production-grade DAG line by line.

Step through the following Python script for the cymbal_financial_daily_processing workflow to see exactly how these concepts are put into practice.

Click each button to expand the items and learn more.

DAG Imports and Configuration
import pendulum

from airflow import DAG
from airflow.models.variable import Variable
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from airflow.providers.google.cloud.operators.dataflow import DataflowTemplatedJobStartOperator
from airflow.providers.google.cloud.operators.dataproc import DataprocSubmitJobOperator

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `b5a5e4dd15da7dd2` | Provenance: `recovered_local_resource`

--- CONFIGURATION ---
GCP_PROJECT_ID = Variable.get("gcp_project_id")
GCP_REGION = Variable.get("gcp_region", default_var="us-central1")
GCS_BUCKET = Variable.get("gcp_bucket")
# Dataflow Template details for raw transaction validation
DATAFLOW_TEMPLATE_PATH = f"gs://dataflow-templates-{GCP_REGION}/latest/GCS_Text_to_BigQuery"
DATAFLOW_PY_TRANSFORM = f"gs://{GCS_BUCKET}/dataflow/transforms/validate_transactions.py"
# Serverless Spark PySpark file for aggregation
SPARK_AGG_SCRIPT = f"gs://{GCS_BUCKET}/spark/aggregate_sales.py"
# BigQuery dataset and tables
BQ_DATASET = "cymbal_financials"
BQ_RAW_TABLE = "raw_transactions"
BQ_AGG_TABLE = "daily_aggregated_sales"
BQ_FINAL_REPORT_TABLE = "daily_sales_report"
DAG Definition
--- DAG DEFINITION ---
with DAG(
    dag_id="cymbal_financial_daily_processing",
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
    tags=["cymbal_superstore", "dataflow", "spark"],
    default_args={
        "owner": "Cymbal Data Engineering",
        "retries": 2,
        "retry_delay": pendulum.duration(minutes=5),
    },
) as dag:
Task 1: Ingest and Validate with Dataflow
# Task 1: Ingest and validate raw sales data from GCS to BigQuery using a Dataflow Template.
    ingest_raw_transactions = DataflowTemplatedJobStartOperator(
        task_id="ingest_raw_transactions",
        project_id=GCP_PROJECT_ID,
        location=GCP_REGION,
        template=DATAFLOW_TEMPLATE_PATH,
        parameters={
            "inputFilePattern": f"gs://{GCS_BUCKET}/sales/raw/{{{{ ds }}}}/transactions.csv",
            "JSONPath": f"gs://{GCS_BUCKET}/dataflow/schemas/transaction_schema.json",
            "outputTable": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}",
            "bigQueryLoadingTemporaryDirectory":

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `4c1b4793d6062627` | Provenance: `recovered_local_resource`

f"gs://{GCS_BUCKET}/temp/bq-load/",
            "pythonUserDefinedFunctions": DATAFLOW_PY_TRANSFORM,
            "userDefinedFunctionName": "validateAndTransform",
            "BQ_RAW_TABLE_ID": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}".
        },
    )
Task 2: Aggregate with Serverless Spark
# Task 2: Run a Serverless Spark job to perform complex aggregations on the raw data.
    aggregate_with_spark = DataprocSubmitJobOperator(
        task_id="aggregate_with_spark",
        project_id=GCP_PROJECT_ID,
        region=GCP_REGION,
        job={
            "placement": {"cluster_name": "ephemeral-spark-cluster-{{ ds_nodash }}"},
            "reference": {"project_id": GCP_PROJECT_ID},
            "pyspark_job": {
                "main_python_file_uri": SPARK_AGG_SCRIPT,
                "args": [
                    f"--date={{{{ ds }}}}",
                    f"--source_table={BQ_RAW_TABLE_ID}",
                    f"--destination_table={GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}"
                ],
            },
        },
         gcp_conn_id="google_cloud_default" # Explicitly define connection
    )
Task 3: Load Final Report with BigQuery
# Task 3: Load the final, aggregated data into the main reporting table.
    load_to_reporting_table = BigQueryInsertJobOperator(
        task_id="load_to_reporting_table",
        gcp_conn_id="google_cloud_default",
        sql=f"""
            MERGE `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_FINAL_REPORT_TABLE}` T
            USING `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}` S
            ON T.transaction_date = S.transaction_date AND T.product_id = S.product_id -- Or other unique key
            WHEN NOT MATCHED BY TARGET THEN
              INSERT (transaction_date, product_id, total_sales, total_quantity)

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `b339fb8b9aba10eb` | Provenance: `recovered_local_resource`

VALUES(S.transaction_date, S.product_id, S.total_sales, S.total_quantity)
            WHEN MATCHED THEN
              UPDATE SET
                T.total_sales = S.total_sales,
                T.total_quantity = S.total_quantity
        """,
    )
Defining Task Dependencies
# --- TASK DEPENDENCIES ---
    ingest_raw_transactions >> aggregate_with_spark >> load_to_reporting_table

Cloud Composer 3

Welcome to this episode of "The Deep Dive" podcast.  Now that you have a solid understanding of DAGs, the following podcast episode is a deep dive conversation on understanding Cloud Composer 3 and orchestration best practices.

6:34
1x

Deep dive into Cloud Composer 3

Transcript

The following table summarized the key points from the podcast conversation about Cloud Composer 3. However, for more detailed information, check out the official Cloud Composer 3 documentation
(opens in a new tab)
.

Topic

Key takeaways

What is Cloud Composer 3?

Cloud Composer 3 abstracts away the underlying infrastructure (like Kubernetes), allowing data engineers to focus on defining workflows using Python DAGs.

Cost management

Pricing is based on Data Compute Units (DCUs). While it's a managed service, it's not fully serverless. Right-sizing environments and shutting them down when not in use is critical for cost control.

Observability and troubleshooting

Involves using a combination of the improved Airflow UI, Cloud Monitoring, and Cloud Logging. Proactive monitoring of worker CPU and memory (keeping usage below 80%) is a key best practice.

Security Best Practices

Key practices include using IAM roles with the principle of least privilege, storing secrets in Secret Manager instead of code, and isolating environments with private IP networking.

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `756db93494ea130b` | Provenance: `recovered_local_resource`

The big picture is that modern data orchestration is moving beyond simple time-based scheduling toward more intelligent, auditable, and event-driven reactive pipelines.

The business challenge

The primary business challenge for Cymbal Superstore is that manually managing its complex and interconnected data pipelines is inefficient and error-prone.

The company needs to analyze sales data on a strict hourly basis to identify trending products for its website. Relying on an individual to trigger this critical job every hour, 24/7, is not a reliable or scalable solution.

This demo addresses Cymbal's business need for hourly updates, and therefore hourly batch data pipeline runs.

Cloud Composer solves the challenge

Cloud Composer is the orchestration tool that solves this operational challenge by providing a platform to author, schedule, and monitor these workflows automatically.  For Cymbal Superstore's pipeline, it provides:

Cymbal needs frequent data updates.

Automated scheduling: It ensures the Spark aggregation job runs precisely on its hourly schedule without any manual intervention.

Reliable triggering: It automatically starts the Serverless for Apache Spark batch job at the scheduled time.

Resilience and monitoring: It oversees the job's execution, handles retries if a failure occurs, and provides a central place to monitor the health of the entire data workflow, ensuring the business gets its critical data on time.

To implement this, the pipeline is orchestrated by Cloud Composer and executed by your data processing engine, allowing you to focus on the transformation logic rather than infrastructure management.

Setting up the environment

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `91038d9159bba5ba` | Provenance: `recovered_local_resource`

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click the video below to learn more.

Transcript
ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Apache Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

The batch interval

The batch interval, or the frequency of triggers that run a batch pipeline, is configured within the DAG (Directed Acyclic Graph) of an orchestration tool like Google Cloud Composer, not directly in the Spark code.

The DAG's schedule determines how often the batch job runs. The core idea is to separate the scheduling (the "when") from the execution (the "what"). Cloud Composer handles the scheduling for many different services. You simply change the task operator in your DAG file depending on which service you want to run.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK
DATAFLOW

Use the DataprocCreateBatchOperator in your Cloud Composer DAG. The DAG's schedule_interval tells Composer when to kick off your Spark job, and the operator tells Dataproc exactly which job to run.

For more information on Airflow operators for Serverless for Apache Spark, check out Airflow's official Dataproc documentation
(opens in a new tab)
.

The schedule_interval in the DAG definition remains the same. You'd still use '@hourly', '@daily', or a cron expression to define your batch interval. The only part that changes is the task that gets executed.

Here is a simplified example of a Cloud Composer DAG code that runs a Spark batch job every hour.

Sample DAG code

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `fdc7ab03f32d7c14` | Provenance: `recovered_local_resource`

Watch the video below to see how this code is used to resolve business challenge, by executing an automated batch data pipeline using Cloud Composer.

Click the play button to watch the video.

Transcript

DAGs in Cloud Storage

To run a job in Cloud Composer, you must define your workflow in a DAG (Directed Acyclic Graph) file and upload it to a specific Cloud Storage bucket. Every Composer environment has an associated DAGs folder, which is a Cloud Storage bucket that holds all your job configuration files.

Once you upload your job file to this bucket, Airflow automatically syncs and begins to execute your DAG based on its defined schedule. By default, this folder contains a pre-built `airflow_monitoring` DAG that provides a snapshot of your environment's health.

Your DAG code contains all the instructions needed to run the pipeline. You must specify several key parameters:

Click each flashcard to learn more.

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

After you upload the DAG file to the appropriate Cloud Storage folder, you can monitor its execution in the Cloud Composer UI.

•

Job history: The UI displays a schedule showing the dates and times the job was triggered, confirming it's running at the intended interval.

•

Viewing Logs: You can view logs for a specific job run by clicking on its task ID in the Composer UI. You can also find relevant logs directly in the data processing engine's UI.

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `529500111e34f3c6` | Provenance: `recovered_local_resource`

Production grade systems

The demo above outlines a basic orchestration foundation; however, for a full production grade system, you would typically add the following components:

Click the 3 buttons below to learn more.

CI/CD automation
Data Quality Checks
Monitoring and Alerting

Review

Match the data orchestration concept on the right with its correct description on the left.

A. Defining the execution order of the workflow to ensure data integrity, such as making sure raw data is ingested before it is aggregated.
Selectable item
B. Separating pipeline logic from settings (like project IDs or bucket names) by retrieving these values from a central system, allowing the same code to run in different environments.
Selectable item
C. Designing a task so it can be safely re-run without causing duplicate data or errors, often by using MERGE statements or processing data only for a specific date.
Selectable item
Configuration Management
Selectable item
Task Dependencies
Selectable item
Idempotent Design
Selectable item
SUBMIT

Correct

A: Task dependency defines the "Graph" in your DAG, ensuring the pipeline runs in the correct order. Setting dependencies guarantees that a task only runs after the steps it depends on have successfully completed.

B: Configuration management makes your workflow portable. By retrieving settings (like a project ID) from a central variable system, the same DAG can run in development, staging, and production without code changes.

C: Idempotent design ensures data integrity by allowing a task to be safely retried after a failure. Using a MERGE statement, for example, prevents duplicate records because it will only insert new data or update what's already there.

---

## Estado visible 1

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `65c73a2f1dfeaa6b` | Provenance: `recovered_local_resource`

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Cloud Composer

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. However, some documents will refer to the previous name.

Best practice for orchestration

On Google Cloud, the premier service for workflow orchestration is Cloud Composer, a fully managed service for Apache Airflow.

The anti-pattern

A common error is to use Airflow's generic BashOperator to run a gcloud command-line tool command.

gcloud dataflow jobs run...

gcloud dataproc batches submit pyspark...

Relying on BashOperator to trigger cloud services is a common anti-pattern. However, this approach treats the orchestrator as a simple cron scheduler and misses the deep integration benefits that make Airflow so powerful.

The modern, production-grade approach is to use provider-specific operators.

Provider-specific operators

Provider specific operators are special, pre-built integrations that know exactly how to interact with other Google Cloud services, like Dataflow, Serverless for Apache Spark, and BigQuery. They provide a superior development experience and lead to more secure, reliable, and observable pipelines.

Task

Anti-pattern
(BashOperator)

Best practice
(Provider Operator)

Why it's better

Run a Dataflow job

BashOperator(bash_command
='gcloud ...')

DataflowTemplated
JobStartOperator(...)

Native integration, better error checking, cleaner code.

Run a Spark job

BashOperator(bash_command
='gcloud ...')

DataprocSubmit
JobOperator(...)

Securely manages connections, tracks job status within Airflow.

Run a BigQuery job

BashOperator(bash_command
='bqquery ...')

BigQueryInsert
JobOperator(...)

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `45fab0163e614286` | Provenance: `recovered_local_resource`

Handles authentication automatically, can return results to other tasks.

Technical breakdown of production DAG

Now that you've covered the core principles of orchestration and the best practice of using Provider Operators, the best way to solidify that knowledge is to walk through a complete, production-grade DAG line by line.

Step through the following Python script for the cymbal_financial_daily_processing workflow to see exactly how these concepts are put into practice.

Click each button to expand the items and learn more.

DAG Imports and Configuration
import pendulum

from airflow import DAG
from airflow.models.variable import Variable
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from airflow.providers.google.cloud.operators.dataflow import DataflowTemplatedJobStartOperator
from airflow.providers.google.cloud.operators.dataproc import DataprocSubmitJobOperator

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `07470272e7e15ef7` | Provenance: `recovered_local_resource`

--- CONFIGURATION ---
GCP_PROJECT_ID = Variable.get("gcp_project_id")
GCP_REGION = Variable.get("gcp_region", default_var="us-central1")
GCS_BUCKET = Variable.get("gcp_bucket")
# Dataflow Template details for raw transaction validation
DATAFLOW_TEMPLATE_PATH = f"gs://dataflow-templates-{GCP_REGION}/latest/GCS_Text_to_BigQuery"
DATAFLOW_PY_TRANSFORM = f"gs://{GCS_BUCKET}/dataflow/transforms/validate_transactions.py"
# Serverless Spark PySpark file for aggregation
SPARK_AGG_SCRIPT = f"gs://{GCS_BUCKET}/spark/aggregate_sales.py"
# BigQuery dataset and tables
BQ_DATASET = "cymbal_financials"
BQ_RAW_TABLE = "raw_transactions"
BQ_AGG_TABLE = "daily_aggregated_sales"
BQ_FINAL_REPORT_TABLE = "daily_sales_report"
DAG Definition
--- DAG DEFINITION ---
with DAG(
    dag_id="cymbal_financial_daily_processing",
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
    tags=["cymbal_superstore", "dataflow", "spark"],
    default_args={
        "owner": "Cymbal Data Engineering",
        "retries": 2,
        "retry_delay": pendulum.duration(minutes=5),
    },
) as dag:
Task 1: Ingest and Validate with Dataflow
# Task 1: Ingest and validate raw sales data from GCS to BigQuery using a Dataflow Template.
    ingest_raw_transactions = DataflowTemplatedJobStartOperator(
        task_id="ingest_raw_transactions",
        project_id=GCP_PROJECT_ID,
        location=GCP_REGION,
        template=DATAFLOW_TEMPLATE_PATH,
        parameters={
            "inputFilePattern": f"gs://{GCS_BUCKET}/sales/raw/{{{{ ds }}}}/transactions.csv",
            "JSONPath": f"gs://{GCS_BUCKET}/dataflow/schemas/transaction_schema.json",
            "outputTable": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}",
            "bigQueryLoadingTemporaryDirectory":

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `c3d335b5d6cde4f7` | Provenance: `recovered_local_resource`

f"gs://{GCS_BUCKET}/temp/bq-load/",
            "pythonUserDefinedFunctions": DATAFLOW_PY_TRANSFORM,
            "userDefinedFunctionName": "validateAndTransform",
            "BQ_RAW_TABLE_ID": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}".
        },
    )
Task 2: Aggregate with Serverless Spark
# Task 2: Run a Serverless Spark job to perform complex aggregations on the raw data.
    aggregate_with_spark = DataprocSubmitJobOperator(
        task_id="aggregate_with_spark",
        project_id=GCP_PROJECT_ID,
        region=GCP_REGION,
        job={
            "placement": {"cluster_name": "ephemeral-spark-cluster-{{ ds_nodash }}"},
            "reference": {"project_id": GCP_PROJECT_ID},
            "pyspark_job": {
                "main_python_file_uri": SPARK_AGG_SCRIPT,
                "args": [
                    f"--date={{{{ ds }}}}",
                    f"--source_table={BQ_RAW_TABLE_ID}",
                    f"--destination_table={GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}"
                ],
            },
        },
         gcp_conn_id="google_cloud_default" # Explicitly define connection
    )
Task 3: Load Final Report with BigQuery
# Task 3: Load the final, aggregated data into the main reporting table.
    load_to_reporting_table = BigQueryInsertJobOperator(
        task_id="load_to_reporting_table",
        gcp_conn_id="google_cloud_default",
        sql=f"""
            MERGE `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_FINAL_REPORT_TABLE}` T
            USING `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}` S
            ON T.transaction_date = S.transaction_date AND T.product_id = S.product_id -- Or other unique key
            WHEN NOT MATCHED BY TARGET THEN
              INSERT (transaction_date, product_id, total_sales, total_quantity)

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `7e0fe74d0c0a2bdc` | Provenance: `recovered_local_resource`

VALUES(S.transaction_date, S.product_id, S.total_sales, S.total_quantity)
            WHEN MATCHED THEN
              UPDATE SET
                T.total_sales = S.total_sales,
                T.total_quantity = S.total_quantity
        """,
    )
Defining Task Dependencies
# --- TASK DEPENDENCIES ---
    ingest_raw_transactions >> aggregate_with_spark >> load_to_reporting_table

Cloud Composer 3

Welcome to this episode of "The Deep Dive" podcast.  Now that you have a solid understanding of DAGs, the following podcast episode is a deep dive conversation on understanding Cloud Composer 3 and orchestration best practices.

6:34
1x

Deep dive into Cloud Composer 3

Transcript

The following table summarized the key points from the podcast conversation about Cloud Composer 3. However, for more detailed information, check out the official Cloud Composer 3 documentation
(opens in a new tab)
.

Topic

Key takeaways

What is Cloud Composer 3?

Cloud Composer 3 abstracts away the underlying infrastructure (like Kubernetes), allowing data engineers to focus on defining workflows using Python DAGs.

Cost management

Pricing is based on Data Compute Units (DCUs). While it's a managed service, it's not fully serverless. Right-sizing environments and shutting them down when not in use is critical for cost control.

Observability and troubleshooting

Involves using a combination of the improved Airflow UI, Cloud Monitoring, and Cloud Logging. Proactive monitoring of worker CPU and memory (keeping usage below 80%) is a key best practice.

Security Best Practices

Key practices include using IAM roles with the principle of least privilege, storing secrets in Secret Manager instead of code, and isolating environments with private IP networking.

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `95a5a77db06e938b` | Provenance: `recovered_local_resource`

The big picture is that modern data orchestration is moving beyond simple time-based scheduling toward more intelligent, auditable, and event-driven reactive pipelines.

The business challenge

The primary business challenge for Cymbal Superstore is that manually managing its complex and interconnected data pipelines is inefficient and error-prone.

The company needs to analyze sales data on a strict hourly basis to identify trending products for its website. Relying on an individual to trigger this critical job every hour, 24/7, is not a reliable or scalable solution.

This demo addresses Cymbal's business need for hourly updates, and therefore hourly batch data pipeline runs.

Cloud Composer solves the challenge

Cloud Composer is the orchestration tool that solves this operational challenge by providing a platform to author, schedule, and monitor these workflows automatically.  For Cymbal Superstore's pipeline, it provides:

Cymbal needs frequent data updates.

Automated scheduling: It ensures the Spark aggregation job runs precisely on its hourly schedule without any manual intervention.

Reliable triggering: It automatically starts the Serverless for Apache Spark batch job at the scheduled time.

Resilience and monitoring: It oversees the job's execution, handles retries if a failure occurs, and provides a central place to monitor the health of the entire data workflow, ensuring the business gets its critical data on time.

To implement this, the pipeline is orchestrated by Cloud Composer and executed by your data processing engine, allowing you to focus on the transformation logic rather than infrastructure management.

Setting up the environment

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `a919cdc892b4016d` | Provenance: `recovered_local_resource`

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click the video below to learn more.

Transcript
ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Apache Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

The batch interval

The batch interval, or the frequency of triggers that run a batch pipeline, is configured within the DAG (Directed Acyclic Graph) of an orchestration tool like Google Cloud Composer, not directly in the Spark code.

The DAG's schedule determines how often the batch job runs. The core idea is to separate the scheduling (the "when") from the execution (the "what"). Cloud Composer handles the scheduling for many different services. You simply change the task operator in your DAG file depending on which service you want to run.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK
DATAFLOW

Use the DataprocCreateBatchOperator in your Cloud Composer DAG. The DAG's schedule_interval tells Composer when to kick off your Spark job, and the operator tells Dataproc exactly which job to run.

For more information on Airflow operators for Serverless for Apache Spark, check out Airflow's official Dataproc documentation
(opens in a new tab)
.

The schedule_interval in the DAG definition remains the same. You'd still use '@hourly', '@daily', or a cron expression to define your batch interval. The only part that changes is the task that gets executed.

Here is a simplified example of a Cloud Composer DAG code that runs a Spark batch job every hour.

Sample DAG code

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `49a5088c1ee558a8` | Provenance: `recovered_local_resource`

Watch the video below to see how this code is used to resolve business challenge, by executing an automated batch data pipeline using Cloud Composer.

Click the play button to watch the video.

Transcript

DAGs in Cloud Storage

To run a job in Cloud Composer, you must define your workflow in a DAG (Directed Acyclic Graph) file and upload it to a specific Cloud Storage bucket. Every Composer environment has an associated DAGs folder, which is a Cloud Storage bucket that holds all your job configuration files.

Once you upload your job file to this bucket, Airflow automatically syncs and begins to execute your DAG based on its defined schedule. By default, this folder contains a pre-built `airflow_monitoring` DAG that provides a snapshot of your environment's health.

Your DAG code contains all the instructions needed to run the pipeline. You must specify several key parameters:

Click each flashcard to learn more.

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

After you upload the DAG file to the appropriate Cloud Storage folder, you can monitor its execution in the Cloud Composer UI.

•

Job history: The UI displays a schedule showing the dates and times the job was triggered, confirming it's running at the intended interval.

•

Viewing Logs: You can view logs for a specific job run by clicking on its task ID in the Composer UI. You can also find relevant logs directly in the data processing engine's UI.

### [recovered_html_bundle] html_bundle: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `50957fcc8d4cfa7f` | Provenance: `recovered_local_resource`

Production grade systems

The demo above outlines a basic orchestration foundation; however, for a full production grade system, you would typically add the following components:

Click the 3 buttons below to learn more.

CI/CD automation
Data Quality Checks
Monitoring and Alerting

Review

Match the data orchestration concept on the right with its correct description on the left.

A. Defining the execution order of the workflow to ensure data integrity, such as making sure raw data is ingested before it is aggregated.
Selectable item
B. Separating pipeline logic from settings (like project IDs or bucket names) by retrieving these values from a central system, allowing the same code to run in different environments.
Selectable item
C. Designing a task so it can be safely re-run without causing duplicate data or errors, often by using MERGE statements or processing data only for a specific date.
Selectable item
Task Dependencies
Selectable item
Idempotent Design
Selectable item
Configuration Management
Selectable item
SUBMIT

Correct

A: Task dependency defines the "Graph" in your DAG, ensuring the pipeline runs in the correct order. Setting dependencies guarantees that a task only runs after the steps it depends on have successfully completed.

B: Configuration management makes your workflow portable. By retrieving settings (like a project ID) from a central variable system, the same DAG can run in development, staging, and production without code changes.

C: Idempotent design ensures data integrity by allowing a task to be safely retried after a failure. Using a MERGE statement, for example, prevents duplicate records because it will only insert new data or update what's already there.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `02ec9e5d1c7c05dd` | Provenance: `visible_rise_state_not_full_coverage`

# Cloud Composer

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
Identificador Rise: `iE-yVjNJvP7jiTGF9Ymcl-AQTTd1aChT`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmej15ys5008p07c6ber29r7h`

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. However, some documents will refer to the previous name.

## Bloque `nR7qGtj0ZSZNoJdzhP8Z2ysE1N5nfmKY`

Best practice for orchestration

## Bloque `cmejf0g6q001q07gx55wu4cw0`

On Google Cloud, the premier service for workflow orchestration is Cloud Composer, a fully managed service for Apache Airflow.

## Bloque `cmejgfa1r007q07d04f269qyp`

The anti-pattern

## Bloque `cmejgf23h00o6347fmug33lcx`

A common error is to use Airflow's generic BashOperator to run a gcloud command-line tool command.

gcloud dataflow jobs run...

gcloud dataproc batches submit pyspark...

Relying on BashOperator to trigger cloud services is a common anti-pattern. However, this approach treats the orchestrator as a simple cron scheduler and misses the deep integration benefits that make Airflow so powerful.

## Bloque `cmejf59ec000q07fg6xebgdda`

The modern, production-grade approach is to use provider-specific operators.

## Bloque `cmejglgfz007j08f13dje5c2y`

Provider-specific operators

## Bloque `cmejf4fkg02zl347gy68ysehc`

Provider specific operators are special, pre-built integrations that know exactly how to interact with other Google Cloud services, like Dataflow, Serverless for Apache Spark, and BigQuery. They provide a superior development experience and lead to more secure, reliable, and observable pipelines.

## Bloque `cmejgovsq020i07kf9xblcv6r`

Task

Anti-pattern
(BashOperator)

Best practice
(Provider Operator)

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `c1a3411d91525c65` | Provenance: `visible_rise_state_not_full_coverage`

Why it's better

Run a Dataflow job

BashOperator(bash_command
='gcloud ...')

DataflowTemplated
JobStartOperator(...)

Native integration, better error checking, cleaner code.

Run a Spark job

BashOperator(bash_command
='gcloud ...')

DataprocSubmit
JobOperator(...)

Securely manages connections, tracks job status within Airflow.

Run a BigQuery job

BashOperator(bash_command
='bqquery ...')

BigQueryInsert
JobOperator(...)

Handles authentication automatically, can return results to other tasks.

## Bloque `cmejh0f2l000107esats06fri`

Technical breakdown of production DAG

## Bloque `cmeitdag9028t07mm8n1bgi9m`

Now that you've covered the core principles of orchestration and the best practice of using Provider Operators, the best way to solidify that knowledge is to walk through a complete, production-grade DAG line by line.

Step through the following Python script for the cymbal_financial_daily_processing workflow to see exactly how these concepts are put into practice.

## Bloque `cmejhcqtn003v07kmgfcmgwqh`

Click each button to expand the items and learn more.

## Bloque `cmejhcqtn003w07km2s77dglf`

DAG Imports and Configuration

### Estado visible: DAG Imports and Configuration

DAG Imports and Configuration

Every DAG file begins by importing the necessary components. This section brings in the core DAG object, the pendulum library for easier date/time management, the Variable class for retrieving configurations, and the specific provider operators needed to interact with Google Cloud services like BigQuery, Dataflow, and Serverless for Apache Spark.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `a59c39343ebdda78` | Provenance: `visible_rise_state_not_full_coverage`

Following the imports, we define our configuration. A key best practice is to separate configuration from logic. Instead of hardcoding values like the project ID or the path to a script directly in the DAG's tasks, we retrieve them from Airflow's built-in Variables system.

This makes the DAG portable—you can deploy the same code to development, staging, and production environments, and it will use the correct settings for each, which you manage in the Airflow UI.

## Bloque `cmejheybt000d07fcgflc2fjz`

import pendulum

from airflow import DAG
from airflow.models.variable import Variable
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from airflow.providers.google.cloud.operators.dataflow import DataflowTemplatedJobStartOperator
from airflow.providers.google.cloud.operators.dataproc import DataprocSubmitJobOperator

--- CONFIGURATION ---
GCP_PROJECT_ID = Variable.get("gcp_project_id")
GCP_REGION = Variable.get("gcp_region", default_var="us-central1")
GCS_BUCKET = Variable.get("gcp_bucket")
# Dataflow Template details for raw transaction validation
DATAFLOW_TEMPLATE_PATH = f"gs://dataflow-templates-{GCP_REGION}/latest/GCS_Text_to_BigQuery"
DATAFLOW_PY_TRANSFORM = f"gs://{GCS_BUCKET}/dataflow/transforms/validate_transactions.py"
# Serverless Spark PySpark file for aggregation
SPARK_AGG_SCRIPT = f"gs://{GCS_BUCKET}/spark/aggregate_sales.py"
# BigQuery dataset and tables
BQ_DATASET = "cymbal_financials"
BQ_RAW_TABLE = "raw_transactions"
BQ_AGG_TABLE = "daily_aggregated_sales"
BQ_FINAL_REPORT_TABLE = "daily_sales_report"

## Bloque `cmejhgu4x00y4347fm8jisdyv`

DAG Definition

### Estado visible: DAG Definition

DAG Definition

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `d257d3483dcef29f` | Provenance: `visible_rise_state_not_full_coverage`

This section creates the DAG object itself, which acts as a container for all the tasks in the workflow. We define its core properties here:

dag_id: A unique identifier for the DAG across the entire Airflow environment.

start_date: The date from which the DAG is eligible to run.

schedule: Defines when the DAG should run. @daily is a preset for once a day, but you can also use cron expressions (e.g., '0 5 * * *' for 5:00 AM daily).

catchup=False: This is an important setting. If set to True, Airflow would try to run the DAG for all the missed schedules between the start_date and today. We set it to False to only run for the current schedule.

default_args: These are parameters that will be applied to every task in the DAG, reducing repetitive code. Here, we specify that each task should be retried twice upon failure, with a 5-minute delay between retries.

## Bloque `cmejhgr3t00xn347f521yl8af`

--- DAG DEFINITION ---
with DAG(
 dag_id="cymbal_financial_daily_processing",
 start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
 schedule="@daily",
 catchup=False,
 tags=["cymbal_superstore", "dataflow", "spark"],
 default_args={
 "owner": "Cymbal Data Engineering",
 "retries": 2,
 "retry_delay": pendulum.duration(minutes=5),
 },
) as dag:

## Bloque `cmejhpypy00cl347hhcbey4gi`

Task 1: Ingest and Validate with Dataflow

### Estado visible: Task 1: Ingest and Validate with Dataflow

Task 1: Ingest and Validate with Dataflow

This task uses the DataflowTemplatedJobStartOperator to run a pre-built Dataflow template. The template reads CSV files from Google Cloud Storage (GCS), validates each record using a custom Python user-defined function (UDF), and loads the valid data into a BigQuery table.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `13080720af64d0cc` | Provenance: `visible_rise_state_not_full_coverage`

Notice the inputFilePattern parameter. The value {{ ds }} is a Jinja template macro that Airflow automatically replaces with the DAG's logical execution date (in YYYY-MM-DD format). This is key to making your pipeline process each day's data separately and ensures the task is idempotent.

## Bloque `cmejhq56d00dn347htqzr88be`

# Task 1: Ingest and validate raw sales data from GCS to BigQuery using a Dataflow Template.
 ingest_raw_transactions = DataflowTemplatedJobStartOperator(
 task_id="ingest_raw_transactions",
 project_id=GCP_PROJECT_ID,
 location=GCP_REGION,
 template=DATAFLOW_TEMPLATE_PATH,
 parameters={
 "inputFilePattern": f"gs://{GCS_BUCKET}/sales/raw/{{{{ ds }}}}/transactions.csv",
 "JSONPath": f"gs://{GCS_BUCKET}/dataflow/schemas/transaction_schema.json",
 "outputTable": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}",
 "bigQueryLoadingTemporaryDirectory": f"gs://{GCS_BUCKET}/temp/bq-load/",
 "pythonUserDefinedFunctions": DATAFLOW_PY_TRANSFORM,
 "userDefinedFunctionName": "validateAndTransform",
 "BQ_RAW_TABLE_ID": f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_RAW_TABLE}".
 },
 )

## Bloque `cmejhty3200el347h7rqm0thx`

Task 2: Aggregate with Serverless Spark

### Estado visible: Task 2: Aggregate with Serverless Spark

Task 2: Aggregate with Serverless Spark

The second task uses the DataprocSubmitJobOperator to run a PySpark script on Serverless for Apache Spark. This script performs more complex aggregations on the raw data that was just loaded by Dataflow.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `c801c9199036e2a5` | Provenance: `visible_rise_state_not_full_coverage`

Use the {{ ds }} macro to pass the execution date to the Spark script via a named command-line argument (--date). This approach makes the script more robust and readable. You can also pass the full source and destination BigQuery table IDs as arguments, decoupling the Spark logic from the Airflow configuration and making it more reusable.

## Bloque `cmejhu33x00fn347hxbsp71yn`

# Task 2: Run a Serverless Spark job to perform complex aggregations on the raw data.
 aggregate_with_spark = DataprocSubmitJobOperator(
 task_id="aggregate_with_spark",
 project_id=GCP_PROJECT_ID,
 region=GCP_REGION,
 job={
 "placement": {"cluster_name": "ephemeral-spark-cluster-{{ ds_nodash }}"},
 "reference": {"project_id": GCP_PROJECT_ID},
 "pyspark_job": {
 "main_python_file_uri": SPARK_AGG_SCRIPT,
 "args": [
 f"--date={{{{ ds }}}}",
 f"--source_table={BQ_RAW_TABLE_ID}",
 f"--destination_table={GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}"
 ],
 },
 },
 gcp_conn_id="google_cloud_default" # Explicitly define connection
 )

## Bloque `cmejhvujd00h2347he9gqv3f1`

Task 3: Load Final Report with BigQuery

### Estado visible: Task 3: Load Final Report with BigQuery

Task 3: Load Final Report with BigQuery

The final task uses the BigQueryInsertJobOperator with a clean, direct SQL parameter to run a MERGE statement. This statement idempotently takes the aggregated data from the Spark job and upserts it into the final reporting table.

By using MERGE with a unique key (like transaction_date and product_id), the operation can be safely retried. It will update records for the current execution date if they already exist or insert them if they are new, which prevents duplicate data and ensures data integrity.

## Bloque `cmejhvqhr00gl347hofibr5hc`

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `2c757a567dcc51ce` | Provenance: `visible_rise_state_not_full_coverage`

# Task 3: Load the final, aggregated data into the main reporting table.
 load_to_reporting_table = BigQueryInsertJobOperator(
 task_id="load_to_reporting_table",
 gcp_conn_id="google_cloud_default",
 sql=f"""
 MERGE `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_FINAL_REPORT_TABLE}` T
 USING `{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_AGG_TABLE}` S
 ON T.transaction_date = S.transaction_date AND T.product_id = S.product_id -- Or other unique key
 WHEN NOT MATCHED BY TARGET THEN
 INSERT (transaction_date, product_id, total_sales, total_quantity)
 VALUES(S.transaction_date, S.product_id, S.total_sales, S.total_quantity)
 WHEN MATCHED THEN
 UPDATE SET
 T.total_sales = S.total_sales,
 T.total_quantity = S.total_quantity
 """,
 )

## Bloque `cmejhyp5400in347h4mn49lgr`

Defining Task Dependencies

### Estado visible: Defining Task Dependencies

Defining Task Dependencies

This single line of code is where the "Graph" in DAG comes to life. It defines the order of execution for the entire workflow. The >> bitwise shift operator is used by Airflow to set dependencies.

This line reads as: Run ingest_raw_transactions first. Once it completes successfully, run aggregate_with_spark. Once that completes successfully, run load_to_reporting_table. This ensures the pipeline runs in the correct order and maintains data integrity.

## Bloque `cmejhyk8u00i6347h2mlnwvk1`

# --- TASK DEPENDENCIES ---
 ingest_raw_transactions >> aggregate_with_spark >> load_to_reporting_table

## Bloque `cmeji3dwk000i06e55bx447ln`

Cloud Composer 3

## Bloque `cmeixjb1e021u347h42z2k106`

Welcome to this episode of "The Deep Dive" podcast.  Now that you have a solid understanding of DAGs, the following podcast episode is a deep dive conversation on understanding Cloud Composer 3 and orchestration best practices.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `91ef32120f6b48ce` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmeitfopi02gf07lqg3jpddl5`

6:34
1x

Deep dive into Cloud Composer 3

## Bloque `cmeitdag9028u07mmabr94j4k`

Transcript

### Estado visible: Transcript

Transcript

Okay, so imagine your batch data pipelines. They're probably getting pretty complex, right? And you're, you're likely deep into orchestration on Google Cloud, maybe wrestling with Dataflow or Serverless for Apache Spark. Yeah, that sounds familiar for a lot of folks. Well, if that's you, you're definitely in the right place. Today, we're doing a deep dive into Cloud Composer 3, looking at how it can, well, sort of redefine things for your workflows. And it's important to stress, this isn't just like a nice-to-have upgrade anymore. There's actually a pretty critical deadline coming up.

Oh, yeah. Tell us about that.

So, all Cloud Composer 1 versions and the older Cloud Composer 2 version sets, the 2.0.x series, they're hitting their planned end-of-life on September 15th, 2026.

Wow. Okay, so migrating to Composer 3 isn't just an option, it's a, it's pretty much essential to keep things running.

Exactly, it's becoming necessary, right? So our mission today is really to cut through the noise. We want to show you not just what Composer 3 is, but how it directly helps with, you know, common headaches in batch workflows, especially around scale, cost, or security. It's a fully managed Apache Airflow service, right, built for this kind of robust orchestration.

Absolutely. And I think the most compelling part, especially if you're already using Dataflow or services for Apache Spark, is that Composer 3 offers really seamless integration. It lets you explicitly launch Dataflow pipelines and run Serverless for Apache Spark workloads directly with Cloud Composer.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `034df074498be5ae` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so that means you get that granular control right from within your DAGs, your workflow definition.

Precisely, complete control from your Python code, your DAGs.

Yeah, which is, you know, what you want. Makes sense. So beyond just connecting things smoothly, what about the engine itself? Is Composer 3 built differently? Is it inherently more reliable?

Yeah, that's a great point. There's a real architectural leap here. Composer 3 actually has separate DAG processors and schedulers. Now, think of them as like the brain and the traffic cop for Airflow. They're more isolated now, which boosts reliability. Plus, and this is significant, there's a tenfold increase in storage for the Airflow workers.

10 times! Wow. So the workers, the things actually running the tasks, have much more space.

Exactly, more breathing room for complex jobs. So the insight there is, hopefully, less time firefighting pipeline issues and more time actually building things. It's designed to just work.

Okay, impressive. But, you know, robustness can sometimes mean higher costs or maybe performance hits. How do you manage performance and concurrently the costs with Composer 3?

Right. So, Composer 3 uses something called Data Compute Units, or DCUs, for pricing. It's a bit of an abstraction, kind of. Yeah, v-CPU hours or RAM hours, kind of. Yeah. It represents computational resources. The key idea isn't just the billing metric, though. It pushes you to think more about the efficiency of your workload, not just raw VMs. It's more workload-centric.

And how do you keep an eye on that?

The monitoring dashboard in the Google Cloud console is your best friend here. You really want to watch scheduler CPU and memory usage and keep an eye on total DAG parse time.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `f04ad8d42df64b34` | Provenance: `visible_rise_state_not_full_coverage`

Definitely aim for under five minutes.

Under five minutes for DAG parsing, got it. And if it starts creeping up, any quick wins?

Yeah, definitely. Look at tuning worker concurrency and DAG concurrency, things like the max_active_tasks_per_dag parameter. And another big one, watch out for excessive logging. It can really drag performance down.

Logging, right? Maybe sample data instead of logging everything?

Exactly, consider sampling if you can. It helps a lot.

Okay, let's switch gears a bit. Security, always critical. I've heard some talk about how Composer 3 handles service accounts differently. What's the key thing there?

You heard right. This is important. For the environment service account, the strong recommendation is to use a user-managed service account and give it just the Composer Worker role.

Okay, a user-managed one with just the Composer Worker role? Why not the default?

Well, the default Compute Engine service account often has really broad editor permissions. It's just way too much access, frankly, a security risk.

Right, least privilege principle.

Exactly. And this isn't just advice anymore. Starting April 13th, 2025, any new Composer environments won't use that default account anymore. You'll have to specify one.

Okay, good heads-up. So be explicit, use a user-managed account, keep permissions tight.

What about users accessing the UI?

Same principle for users. Grant only what's needed. The Composer User role, for instance, just gives access to the DAG UI and the Airflow UI. Nothing more.

Makes sense. And what about really sensitive stuff, like API keys or connection strings? Where should those live?

Definitely not your DAG files or environment variables. Yeah, they should always, always be stored securely using Secret Manager.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `a0fac028e1ab297e` | Provenance: `visible_rise_state_not_full_coverage`

Secret Manager. Okay, so a dedicated, secure vault.

Precisely. Keeps them encrypted and out of your code. And for network security, you should definitely be using private IP networking for your environments. That's the standard recommendation.

Good, good. Okay, looking ahead now. Composer 3 is also kind of a gateway to Apache Airflow 3, right? What's exciting down the line there?

Yeah, we're getting an early preview. Airflow 3 is bringing some really nice features like DAG versioning.

DAG versioning, so you can roll back workflows easily?

Exactly. Great for auditability, fantastic for debugging. There's also scheduler-managed backfills, which should make reprocessing historical data much, much simpler than it is now.

That sounds like a lifesaver for anyone who's wrestled with backfills before.

Totally. Plus, they're planning a new React-based UI. It should be a much smoother experience. And looking further out, things like event-driven scheduling and data assets are planned for truly reactive pipelines.

Wow, okay, lots to look forward to. So, bringing it all together, what does this mean for someone managing batch pipelines today?

It means Cloud Composer 3 really sets you up well. You get more robust, efficient, and secure batch pipelines on Google Cloud, especially with that tight integration for Dataflow and Serverless for Apache Spark. If you understand the architecture, optimize your performance, follow the security best practices, especially with IAM and Secret Manager, and keep an eye on Airflow 3, you're really well-equipped.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `395627f2bf056784` | Provenance: `visible_rise_state_not_full_coverage`

Absolutely. You're building on a more solid foundation for the future of your data orchestration, right? And maybe as we wrap up here, something to think about. As data processing keeps getting faster, more real-time, more complex, how will these evolving orchestration tools, like Composer 3 and eventually Airflow 3, fundamentally change how you design and manage your most critical batch workflows over the next few years?

That's a great question to ponder. How does it shift your thinking beyond just scheduling tasks? Food for thought.

## Bloque `cmeji41sl00k8347hugg3oxw8`

The following table summarized the key points from the podcast conversation about Cloud Composer 3. However, for more detailed information, check out the official Cloud Composer 3 documentation
(opens in a new tab)
.

## Bloque `cmeixiwux03pu07mm49u61017`

Topic

Key takeaways

What is Cloud Composer 3?

Cloud Composer 3 abstracts away the underlying infrastructure (like Kubernetes), allowing data engineers to focus on defining workflows using Python DAGs.

Cost management

Pricing is based on Data Compute Units (DCUs). While it's a managed service, it's not fully serverless. Right-sizing environments and shutting them down when not in use is critical for cost control.

Observability and troubleshooting

Involves using a combination of the improved Airflow UI, Cloud Monitoring, and Cloud Logging. Proactive monitoring of worker CPU and memory (keeping usage below 80%) is a key best practice.

Security Best Practices

Key practices include using IAM roles with the principle of least privilege, storing secrets in Secret Manager instead of code, and isolating environments with private IP networking.

## Bloque `cmej1y625006i347g58zkwhze`

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `dfe490384f9c8c5f` | Provenance: `visible_rise_state_not_full_coverage`

The big picture is that modern data orchestration is moving beyond simple time-based scheduling toward more intelligent, auditable, and event-driven reactive pipelines.

## Bloque `cmf7hbd2v004h07d2ak4y5knm`

The business challenge

## Bloque `cmf7hb0dw02an07jg7p76aulw`

The primary business challenge for Cymbal Superstore is that manually managing its complex and interconnected data pipelines is inefficient and error-prone.

The company needs to analyze sales data on a strict hourly basis to identify trending products for its website. Relying on an individual to trigger this critical job every hour, 24/7, is not a reliable or scalable solution.

This demo addresses Cymbal's business need for hourly updates, and therefore hourly batch data pipeline runs.

## Bloque `cmf7hb0dw02ao07jgch33965h`

Cloud Composer solves the challenge

## Bloque `cmf7hb0dw02ap07jg09gwgj8n`

Cloud Composer is the orchestration tool that solves this operational challenge by providing a platform to author, schedule, and monitor these workflows automatically.  For Cymbal Superstore's pipeline, it provides:

## Bloque `cmf7hb0dw02aq07jg1wiphgki`

Cymbal needs frequent data updates.

Automated scheduling: It ensures the Spark aggregation job runs precisely on its hourly schedule without any manual intervention.

Reliable triggering: It automatically starts the Serverless for Apache Spark batch job at the scheduled time.

Resilience and monitoring: It oversees the job's execution, handles retries if a failure occurs, and provides a central place to monitor the health of the entire data workflow, ensuring the business gets its critical data on time.

## Bloque `cmf7hb0dw02ar07jga007dtm3`

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `df2d01d39d48ccc3` | Provenance: `visible_rise_state_not_full_coverage`

To implement this, the pipeline is orchestrated by Cloud Composer and executed by your data processing engine, allowing you to focus on the transformation logic rather than infrastructure management.

## Bloque `cmf7hb0dw02as07jg62ifapzk`

Setting up the environment

## Bloque `cmf7hb0dw02at07jgctc6gttg`

Before you write any code or DAGs, you need to ensure your Google Cloud environment is set up correctly. Think of this as preparing your workspace.

Click the video below to learn more.

## Bloque `cmhp5x0tf08cp07i347rb4x0y`

*(sin texto visible)*

## Bloque `cmf7hb0dw02av07jg3a5ha3c8`

Transcript

### Estado visible: Transcript

Transcript

In this demo, you will execute a simple orchestration for data ingestion with Cloud Composer.

In order to schedule a job in Cloud Composer, you need to create an environment.

Go to Cloud Composer.

Then click on create an environment. You can choose which Composer you will use. For this demo, we'll use Cloud Composer 3, which is recommended.

Specify the environment name.

And specify the service account that you will be using.

I have already specified these details and created an environment, which we will be using for this demo.

Now, once this is done, check and ensure that you have all the required permissions for your orchestration to work.

For this demo, your service account needs permission to read Google Cloud Storage buckets. Since this is where the Iceberg tables, which were the data source and data sync in the previous demo, are kept.

The service account also needs the Dataproc Editor permission in order to use the Dataproc API and run jobs for Cloud Composer.

No additional permissions are required, but to write to BigQuery, you'll need BigQuery User permission.

Let's take a closer look at these permissions.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `4b5aeb856f0e51aa` | Provenance: `visible_rise_state_not_full_coverage`

Go to the IAM & Admin section.

Go to Grant access, provide your service account in the principal, and select GCS bucket User role and click save. This will give the permission to the user.

Remember, service account details go in the new principals field.

## Bloque `cmf7hb0dw02aw07jgatpgcjmy`

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Go to the Google Cloud Console.

Search for and enable:

Dataproc API (for Serverless Apache Spark)

Cloud Composer API

BigQuery API (usually enabled by default, but good to check)

### Estado visible: ORCHESTRATION

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Create a Cloud Composer Environment.

From the console, search for 'Composer'.

Click 'Create Environment'.

Choose Composer version 3 (latest and recommended) and keep the default settings for now. It takes a few minutes to provision.

### Estado visible: PERMISSIONS

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Ensure your Composer service account has the necessary permissions to:

Read from the input Cloud Storage bucket (Storage Object Viewer).

Write to the output BigQuery table (BigQuery Data Editor, BigQuery User).

Submit Serverless for Apache Spark jobs (Dataproc Editor, Dataproc Worker).

(Optional but recommended) Set up a Persistent History Server
(opens in a new tab)
 to view Spark job logs and metrics.

Ensure the project's service account has permission to access the bucket objects or data source where the ingested data will come from.

### Estado visible: ADDITIONAL SETUP

ENABLE APIS
ORCHESTRATION
PERMISSIONS
ADDITIONAL SETUP

Create a Cloud Storage bucket for your input data and your PySpark script.

Create a BigQuery dataset where the processed data will be loaded.

Setup VPC network
(opens in a new tab)

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `7a22628cdcf16e6c` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7hb0dw02ax07jgc38ub93k`

The batch interval

The batch interval, or the frequency of triggers that run a batch pipeline, is configured within the DAG (Directed Acyclic Graph) of an orchestration tool like Google Cloud Composer, not directly in the Spark code.

The DAG's schedule determines how often the batch job runs. The core idea is to separate the scheduling (the "when") from the execution (the "what"). Cloud Composer handles the scheduling for many different services. You simply change the task operator in your DAG file depending on which service you want to run.

## Bloque `cmf7hb0dw02ay07jg4jzpem3s`

Click each tab to learn more.

## Bloque `cmf7hb0dw02az07jgf5mw1az6`

SERVERLESS FOR APACHE SPARK
DATAFLOW

Use the DataprocCreateBatchOperator in your Cloud Composer DAG. The DAG's schedule_interval tells Composer when to kick off your Spark job, and the operator tells Dataproc exactly which job to run.

For more information on Airflow operators for Serverless for Apache Spark, check out Airflow's official Dataproc documentation
(opens in a new tab)
.

### Estado visible: DATAFLOW

SERVERLESS FOR APACHE SPARK
DATAFLOW

For Dataflow, the process is identical, but you use a different operator. You would swap out the Dataproc operator for a Dataflow-specific one, such as:

DataflowStartFlexTemplateOperator: A modern and flexible way to run Dataflow jobs.

DataflowCreatePythonJobOperator: To run a batch pipeline written with the Apache Beam Python SDK.

For more information on Airflow operators for Dataflow, check out Airflow's official Dataflow documentation
(opens in a new tab)
.

## Bloque `cmf7hb0dw02b007jgc9m08k5t`

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `40f1f69f6a956a69` | Provenance: `visible_rise_state_not_full_coverage`

The schedule_interval in the DAG definition remains the same. You'd still use '@hourly', '@daily', or a cron expression to define your batch interval. The only part that changes is the task that gets executed.

Here is a simplified example of a Cloud Composer DAG code that runs a Spark batch job every hour.

## Bloque `cmf7hb0dw02b107jg6ja23itv`

Sample DAG code

### Estado visible: Sample DAG code

Sample DAG code

from airflow import DAG

from airflow.providers.google.cloud.operators.dataproc import DataprocCreateBatchOperator

from airflow.utils.dates import days_ago

with DAG(

dag_id='hourly_spark_batch_pipeline',

start_date=days_ago(1),

schedule_interval='@hourly',

catchup=False,

tags=['dataproc', 'spark', 'batch'],

) as dag:

start_spark_batch_job = DataprocCreateBatchOperator(

task_id='run_spark_transformation',

project_id='your-gcp-project-id',

region='your-gcp-region',

batch={

"pyspark_batch": {

"main_python_file_uri": "gs://your-code-bucket/spark_job.py",

},

"environment_config": {

"execution_config": {

"service_account": "your-service-account@your-project.iam.gserviceaccount.com",

},

},

},

)

## Bloque `cmf7hb0dw02b207jghh8t4yl7`

Watch the video below to see how this code is used to resolve business challenge, by executing an automated batch data pipeline using Cloud Composer.

Click the play button to watch the video.

## Bloque `cmhp5ys7g077b07i4arnu71n5`

*(sin texto visible)*

## Bloque `cmf7hb0dw02b407jg3iyxfi69`

Transcript

### Estado visible: Transcript

Transcript

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `97e502ab05130bfb` | Provenance: `visible_rise_state_not_full_coverage`

In this demo, you will need to define a config that you will upload to Cloud Composer to create a job. Every Composer environment has an associated DAGs folder, and the DAGs folder is where all your job configuration information sits. By default, every DAG folder will have an Airflow monitoring DAG to provide a snapshot of the environment's health, which helps in monitoring the Airflow job.

Your DAG code will need to specify a project ID and region. To trigger the job at the needed frequency, you have to specify the name of the DAG when it starts running and the interval schedule. There are a number of options for defining and customizing the interval. In this very basic example, you're scheduling a job to run on an hourly basis. This executes the logic and solves the business challenge, showing the trending orders on an hourly basis.

You'll extend the DAG's functionality with the statement with DAG and specify what the DAG does. You create a unique batch ID using a random function. Then you'll define the submit Spark batch functionality using a batch operator. This is a predefined functionality, which Airflow needs to create a Serverless for Apache Spark batch operator.

You'll need to specify the following:

The project ID and region where the batch will be executed.

The batch URI and argument.

The network configs, or any other environment configs required for the batch execution in the environment config section.

A link to your Spark history server, if you need detailed and persistent historical data for deeper analysis and troubleshooting.

Finally, the runtime config.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `360313e943cb4805` | Provenance: `visible_rise_state_not_full_coverage`

If you go back to the DAG folder for the job, in the left-hand side panel is a job execution schedule that shows the dates and times the job was triggered. This job started a while ago and based on the execution schedule, the job is being triggered on an hourly basis as intended. If you click on the job's task ID, the log for this job will be shown on the lower part of the screen. You can also see this job at the Dataproc UI and find the relevant logs.

But how exactly did we schedule this in the Composer environment?

Click on the open DAGs folder.

Upload your Airflow job file in this Cloud Storage bucket.

After a few minutes, this will be synced by Airflow and your DAG will be executed.

## Bloque `cmf7hb0dw02b507jgdd2h8ysw`

DAGs in Cloud Storage

To run a job in Cloud Composer, you must define your workflow in a DAG (Directed Acyclic Graph) file and upload it to a specific Cloud Storage bucket. Every Composer environment has an associated DAGs folder, which is a Cloud Storage bucket that holds all your job configuration files.

Once you upload your job file to this bucket, Airflow automatically syncs and begins to execute your DAG based on its defined schedule. By default, this folder contains a pre-built `airflow_monitoring` DAG that provides a snapshot of your environment's health.

Your DAG code contains all the instructions needed to run the pipeline. You must specify several key parameters:

## Bloque `cmf7hb0dw02b607jg90ek1uet`

Click each flashcard to learn more.

## Bloque `cmf7hb0dw02b707jghoybf9nq`

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `2fa1d5d526b55b78` | Provenance: `visible_rise_state_not_full_coverage`

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 0

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 1

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 2

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 3

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `e4d49fc13fc04bc5` | Provenance: `visible_rise_state_not_full_coverage`

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 4

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

### Estado visible: control 5

Click to flip

Basic Details

Click to flip

Include the project ID and region where the job will run.

Click to flip

Scheduling

Click to flip

Define the DAG's name, start time, and batch schedule interval.

Click to flip

Batch Operator

Click to flip

A batch operator defines and submits the job, based on the batch file URI, any arguments, and required network or environment configurations.

## Bloque `cmf7hb0dw02b807jgbu73bfbi`

After you upload the DAG file to the appropriate Cloud Storage folder, you can monitor its execution in the Cloud Composer UI.

## Bloque `cmf7hb0dx02b907jg1aie4ppo`

•

Job history: The UI displays a schedule showing the dates and times the job was triggered, confirming it's running at the intended interval.

•

Viewing Logs: You can view logs for a specific job run by clicking on its task ID in the Composer UI. You can also find relevant logs directly in the data processing engine's UI.

## Bloque `cmf7hb0dx02ba07jg6xgzh9un`

Production grade systems

## Bloque `cmf7hb0dx02bb07jgb7gv4259`

The demo above outlines a basic orchestration foundation; however, for a full production grade system, you would typically add the following components:

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `18e7b2f1f1ad7c21` | Provenance: `visible_rise_state_not_full_coverage`

Click the 3 buttons below to learn more.

## Bloque `cmf7haztu005007bq2bs2a7rf`

CI/CD automation
Data Quality Checks
Monitoring and Alerting

### Estado visible: CI/CD automation

CI/CD automation

Store the PySpark and Composer DAG code in a repository (like GitHub or Artifact Registry
(opens in a new tab)
) and set up a CI/CD pipeline (e.g., using Cloud Build
(opens in a new tab)
) to automatically test and deploy changes.

Data Quality Checks
Monitoring and Alerting

### Estado visible: Data Quality Checks

CI/CD automation
Data Quality Checks

Integrate data quality validation steps into your Spark job or Composer DAG to ensure the raw data is valid and the transformations produce expected results.

Monitoring and Alerting

### Estado visible: Monitoring and Alerting

CI/CD automation
Data Quality Checks
Monitoring and Alerting

Configure detailed logging in Cloud Logging 
(opens in a new tab)
and set up alerts in Cloud Monitoring 
(opens in a new tab)
to notify you if a pipeline run fails or if performance degrades.

## Bloque `bVO4KdojwckaI3OBduWU8VCbdfExK_0U`

*(sin texto visible)*

## Bloque `cmhp63nve00mc07a6286tbosg`

Review

## Bloque `cmfx9f8wp000o07cl0n6yfj59`

Match the data orchestration concept on the right with its correct description on the left.

### [rise_deep_observation] Observación: 592812
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `326457b5abd3a780` | Provenance: `visible_rise_state_not_full_coverage`

A. Defining the execution order of the workflow to ensure data integrity, such as making sure raw data is ingested before it is aggregated.
Selectable item
B. Separating pipeline logic from settings (like project IDs or bucket names) by retrieving these values from a central system, allowing the same code to run in different environments.
Selectable item
C. Designing a task so it can be safely re-run without causing duplicate data or errors, often by using MERGE statements or processing data only for a specific date.
Selectable item
Configuration Management
Selectable item
Task Dependencies
Selectable item
Idempotent Design
Selectable item
SUBMIT

Correct

A: Task dependency defines the "Graph" in your DAG, ensuring the pipeline runs in the correct order. Setting dependencies guarantees that a task only runs after the steps it depends on have successfully completed.

B: Configuration management makes your workflow portable. By retrieving settings (like a project ID) from a central variable system, the same DAG can run in development, staging, and production without code changes.

C: Idempotent design ensures data integrity by allowing a task to be safely retried after a failure. Using a MERGE statement, for example, prevents duplicate records because it will only insert new data or update what's already there.

Imagen visible: `images/47ac7e9de6961057.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 23. Module 4 Quiz: Orchestrations and DAGs (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/53/quizzes/592813

### [page] Module 4 Quiz: Orchestrations and DAGs
Source: https://www.skills.google/paths/16/course_templates/53/quizzes/592813
ID: `8c0cfe3ecc9b8e2e` | Provenance: `extracted_page`

# Module 4 Quiz: Orchestrations and DAGs

Origen: https://www.skills.google/paths/16/course_templates/53/quizzes/592813

# Module 4 Quiz: Orchestrations and DAGs

4 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967479/quizzes/592813/start)

Previous

Next

## 24. Unified observability (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814

### [page] Orchestrate and monitor batch data pipelines - Unified observability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814
ID: `29dfe48b8760a640` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Unified observability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592814

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [recovered_html_bundle] html_bundle: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

### [rise_deep_observation] Observación: 592814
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

## 25. Alerts and troubleshooting (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815

### [page] Orchestrate and monitor batch data pipelines - Alerts and troubleshooting | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815
ID: `fe7234e1d998ddfd` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Alerts and troubleshooting | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592815

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [recovered_html_bundle] html_bundle: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

### [rise_deep_observation] Observación: 592815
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

## 26. Module 4 Quiz: Observability (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/53/quizzes/592816

### [page] Module 4 Quiz: Observability
Source: https://www.skills.google/paths/16/course_templates/53/quizzes/592816
ID: `3ce676f8696642c6` | Provenance: `extracted_page`

# Module 4 Quiz: Observability

Origen: https://www.skills.google/paths/16/course_templates/53/quizzes/592816

# Module 4 Quiz: Observability

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967479/quizzes/592816/start)

Previous

Next

## 27. Visual pipeline management (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817

### [page] Orchestrate and monitor batch data pipelines - Visual pipeline management | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `a050cf60087dd173` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Visual pipeline management | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `ad688f53bde1cf4f` | Provenance: `recovered_local_resource`

## Visual pipeline management

Visual pipeline management

Visual ETL/ELT pipeline design

Cymbal Superstore's marketing team has just signed up for a new SaaS platform for campaign analytics. They need to integrate this new data source into BigQuery as quickly as possible.

Cloud Data Fusion is a low-code pipeline tool.

The core data engineering team is busy optimizing the financial pipelines, and their backlog is full.

Waiting for them to hand-code a new ingestion pipeline could take weeks.

This is a perfect scenario for a visual approach.

It allows a data analyst on the marketing team, who is an expert in the data and proficient in SQL but not in Python or Spark, to build the integration pipeline themselves, drastically reducing the time to insight.

Data Fusion

Data Fusion
(opens in a new tab)
 is Google Cloud's fully managed, cloud-native data integration service. Its primary purpose is to help you build and manage scalable ETL/ELT data pipelines with minimal coding.

It achieves this through a visual, drag-and-drop interface and a large library of pre-built connectors. This empowers data engineers and analysts to quickly ingest, transform, and blend data from hundreds of different systems.

Behind the scenes, Data Fusion translates these visual designs into optimized open-source frameworks like Apache Spark, abstracting away the underlying complexity.

Check out this short video on Data Fusion.

Click the play button to watch the video.

Transcript

Where Data Fusion fits

It's common to wonder how Data Fusion compares to Dataflow and understanding the difference is key to choosing the right tool for the job, because they are two distinct, alternative services that do not work together.

The key difference is the approach:

Click each tab to learn more.

### [recovered_html_bundle] html_bundle: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `9d2b2ee740192567` | Provenance: `recovered_local_resource`

DATA FUSION
DATAFLOW

Data Fusion is a visual-first service. You design pipelines in a graphical user interface (GUI), and Data Fusion runs them on a managed Dataproc cluster.

It's built for rapid development and accessibility for those on your team (or other stakeholders) who may not be expert coders. It's ideal when your team is building connector-heavy integration workflows.

Navigating the interface: Console versus Studio

Data Fusion has two main interfaces and each serves a distinct role in the pipeline development lifecycle.

Click each flashcard to learn more.

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

Data Fusion use cases

Click each button to expand the 3 items and learn more.

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

For more information of the full capabilities and features available in Data Fusion, check out the official documentation
(opens in a new tab)
.

Next up: Build a batch pipeline with Cloud Data Fusion

In the next hands-on lab, you will practice using Cloud Data Fusion to build a complete batch data pipeline. You'll extract data from a standard CSV file, apply powerful transformations with the interactive Wrangler tool, and load the clean data into a BigQuery table, making it ready for analysis.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

### [recovered_html_bundle] html_bundle: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `985ba21a28829541` | Provenance: `recovered_local_resource`

SKIP TO LESSON
Visual pipeline management

Visual ETL/ELT pipeline design

Cymbal Superstore's marketing team has just signed up for a new SaaS platform for campaign analytics. They need to integrate this new data source into BigQuery as quickly as possible.

Cloud Data Fusion is a low-code pipeline tool.

The core data engineering team is busy optimizing the financial pipelines, and their backlog is full.

Waiting for them to hand-code a new ingestion pipeline could take weeks.

This is a perfect scenario for a visual approach.

It allows a data analyst on the marketing team, who is an expert in the data and proficient in SQL but not in Python or Spark, to build the integration pipeline themselves, drastically reducing the time to insight.

Data Fusion

Data Fusion
(opens in a new tab)
 is Google Cloud's fully managed, cloud-native data integration service. Its primary purpose is to help you build and manage scalable ETL/ELT data pipelines with minimal coding.

It achieves this through a visual, drag-and-drop interface and a large library of pre-built connectors. This empowers data engineers and analysts to quickly ingest, transform, and blend data from hundreds of different systems.

Behind the scenes, Data Fusion translates these visual designs into optimized open-source frameworks like Apache Spark, abstracting away the underlying complexity.

Check out this short video on Data Fusion.

Click the play button to watch the video.

Transcript

Where Data Fusion fits

It's common to wonder how Data Fusion compares to Dataflow and understanding the difference is key to choosing the right tool for the job, because they are two distinct, alternative services that do not work together.

The key difference is the approach:

Click each tab to learn more.

DATA FUSION
DATAFLOW

### [recovered_html_bundle] html_bundle: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `78b3568c9635bba4` | Provenance: `recovered_local_resource`

Data Fusion is a visual-first service. You design pipelines in a graphical user interface (GUI), and Data Fusion runs them on a managed Dataproc cluster.

It's built for rapid development and accessibility for those on your team (or other stakeholders) who may not be expert coders. It's ideal when your team is building connector-heavy integration workflows.

Navigating the interface: Console versus Studio

Data Fusion has two main interfaces and each serves a distinct role in the pipeline development lifecycle.

Click each flashcard to learn more.

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

Data Fusion use cases

Click each button to expand the 3 items and learn more.

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

For more information of the full capabilities and features available in Data Fusion, check out the official documentation
(opens in a new tab)
.

Next up: Build a batch pipeline with Cloud Data Fusion

In the next hands-on lab, you will practice using Cloud Data Fusion to build a complete batch data pipeline. You'll extract data from a standard CSV file, apply powerful transformations with the interactive Wrangler tool, and load the clean data into a BigQuery table, making it ready for analysis.

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `f3a5673321551b30` | Provenance: `visible_rise_state_not_full_coverage`

# Visual pipeline management

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
Identificador Rise: `YgHRhM6eM-lF8fB1IzIyBBY9rtD46w-J`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmejiiejt008k07kmfnxwgwrb`

Visual ETL/ELT pipeline design

## Bloque `cmejiiejt008l07kmcy8s2y9e`

Cymbal Superstore's marketing team has just signed up for a new SaaS platform for campaign analytics. They need to integrate this new data source into BigQuery as quickly as possible.

## Bloque `cmejiiejt008m07kmfoyg86ht`

Cloud Data Fusion is a low-code pipeline tool.

The core data engineering team is busy optimizing the financial pipelines, and their backlog is full.

Waiting for them to hand-code a new ingestion pipeline could take weeks.

This is a perfect scenario for a visual approach.

It allows a data analyst on the marketing team, who is an expert in the data and proficient in SQL but not in Python or Spark, to build the integration pipeline themselves, drastically reducing the time to insight.

## Bloque `cmejjz8g1009r07d0f2ba88r9`

Data Fusion

## Bloque `cmejiiejt008n07km22n03acx`

Data Fusion
(opens in a new tab)
 is Google Cloud's fully managed, cloud-native data integration service. Its primary purpose is to help you build and manage scalable ETL/ELT data pipelines with minimal coding.

It achieves this through a visual, drag-and-drop interface and a large library of pre-built connectors. This empowers data engineers and analysts to quickly ingest, transform, and blend data from hundreds of different systems.

Behind the scenes, Data Fusion translates these visual designs into optimized open-source frameworks like Apache Spark, abstracting away the underlying complexity.

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `8f5230d52088aa72` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmejjr8x202e307kfew5n4isf`

Check out this short video on Data Fusion.

Click the play button to watch the video.

## Bloque `cmejjr8x202e407kf6pdq9tkj`

*(sin texto visible)*

## Bloque `cmg7ae8dp0c5507of8fso71wg`

Transcript

### Estado visible: Transcript

Transcript

Give me one minute, and I'll show you

how Cloud Data Fusion can help you build

data marts, data warehouses, and data lakes fast.

Data Fusion is a fully managed,

cloud-native enterprise data integration service

for ETL developers, data analysts, and data engineers.

It provides a visual point-and-click interface to easily design,

deploy, and manage data pipelines.

Data Fusion improves business IT collaboration by providing

a unified user experience for data wrangling and pipeline design.

It's powered by the open source project CDAP,

making it a flexible and portable solution

for hybrid and multi-cloud environments.

Data Fusion offers broad connectivity options

to on-prem or cloud data from databases, mainframes, SaaS,

and enterprise applications.

With built-in features around metadata, Data Fusion helps with governance

by providing insights into pipelines through end-to-end pipeline lineage.

To get started with Data Fusion,

create an Instance in the Cloud Console

and then head into the UI to visually wrangle data

and design your pipelines, as you profile, prepare, blend,

enrich, and transform data.

Finally, deploy and run your pipeline

on automatically provisioned Dataproc clusters with just a click.

You can also schedule, monitor, and manage your pipelines.

Next time you're looking to accelerate

the building of data marts, data warehouses, and data lakes,

take a look at Data Fusion.

To learn more, check out cloud.google.com/data-fusion

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `9ebf211e4e746ad3` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmejj9dfy008x08f1cfjdgvhg`

Where Data Fusion fits

It's common to wonder how Data Fusion compares to Dataflow and understanding the difference is key to choosing the right tool for the job, because they are two distinct, alternative services that do not work together.

The key difference is the approach:

## Bloque `cmejldxai02ky07kff1spe6jj`

Click each tab to learn more.

## Bloque `cmejldxai02kz07kfarpu0y2p`

DATA FUSION
DATAFLOW

Data Fusion is a visual-first service. You design pipelines in a graphical user interface (GUI), and Data Fusion runs them on a managed Dataproc cluster.

It's built for rapid development and accessibility for those on your team (or other stakeholders) who may not be expert coders. It's ideal when your team is building connector-heavy integration workflows.

### Estado visible: DATAFLOW

DATA FUSION
DATAFLOW

Dataflow is a code-first service. You write your pipeline logic in Python (or Java) using the Apache Beam SDK.

It's great for when you need fine-grained control over your pipeline logic for complex batch (or streaming) transformations.

## Bloque `cmejiiejt008o07km1jsihnru`

Navigating the interface: Console versus Studio

## Bloque `cmejiiejt008p07kmfebm161w`

Data Fusion has two main interfaces and each serves a distinct role in the pipeline development lifecycle.

## Bloque `cmejmzgpg007u08kz7n6w7whd`

Click each flashcard to learn more.

## Bloque `cmejmzgpg007v08kzc88nblsh`

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `689be2e49636490e` | Provenance: `visible_rise_state_not_full_coverage`

Using the preview feature to test it.

Deploying or running the final job.

### Estado visible: control 0

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

### Estado visible: control 1

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

### Estado visible: control 2

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

### Estado visible: control 3

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

## Bloque `cmejn4rne00bb07d0ca1lf8fy`

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `1fec259b6cfd0621` | Provenance: `visible_rise_state_not_full_coverage`

Data Fusion use cases

## Bloque `cmejlkaar00mn07km5f6698qe`

Click each button to expand the 3 items and learn more.

## Bloque `cmejlkaar00mo07km2e00aggq`

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

### Estado visible: Pipeline Design

Pipeline Design

Challenge:  A financial services company needs to create a unified customer profile in their BigQuery data warehouse. To do this, they must ingest customer support ticket data from Salesforce Service Cloud and join it with transaction data from an on-premises Oracle database.

Their data analytics team, skilled in SQL but not Java or Spark, is tasked with building this pipeline.

Solution: In Data Fusion Studio, an analyst:

Drags the 'Salesforce' and 'Oracle' source plugins onto the canvas and configures the connections.

Uses a 'Joiner' transform to combine the two datasets on customer_id.

Connects the output to a 'BigQuery' sink plugin, mapping the joined fields to the target table schema.

A production-grade integration pipeline is designed and deployed in hours, not weeks.

Build for Reusability
Automated Data Lineage
From Deployment to Production

### Estado visible: Build for Reusability

Pipeline Design
Build for Reusability

Challenge:  A SaaS provider must process daily usage logs for each of its 500+ enterprise customers. The logs for each customer are dropped into a unique, dated folder in a Cloud Storage bucket.

Building a separate pipeline for each customer is not a scalable or maintainable solution.

Solution: A reusable pipeline is designed with placeholders, called macros, for key configuration values. These values are supplied as runtime arguments when the pipeline is executed, allowing a single, generic workflow to handle many different contexts.

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `e8e37ee687e49748` | Provenance: `visible_rise_state_not_full_coverage`

The data engineer configures the Cloud Storage source path to use macros.

An external orchestrator, like Cloud Composer, can then trigger this single pipeline in a loop, passing the correct customer_id and date as runtime arguments for each customer.

Automated Data Lineage
From Deployment to Production

### Estado visible: Automated Data Lineage

Pipeline Design
Build for Reusability
Automated Data Lineage

Challenge:  For regulatory compliance, a company must be able to prove the exact origin and transformation history of any Personally Identifiable Information (PII) stored in its data warehouse.

When a customer requests data deletion, the governance team must verify its removal from all downstream systems.

Solution: Data lineage automatically tracks the complete lifecycle of data. Data Fusion captures both high-level dataset lineage (which pipelines affect which tables) and granular, field-level lineage (how a specific column was calculated), providing an essential, auditable trail for compliance.

When a compliance request comes in, the governance officer uses the lineage graph to see that a customer_email field in a BigQuery table originated from a specific Salesforce object.

They can also see that the pipeline transformed the field by masking parts of it.

This provides an immediate, definitive audit trail without manually inspecting code.

From Deployment to Production

### Estado visible: From Deployment to Production

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

Challenge:  A critical nightly pipeline that aggregates sales data for executive dashboards fails. This pipeline has been stable for months.

In the morning, the BI team reports that all dashboards are showing stale data from the previous day.

### [rise_deep_observation] Observación: 592817
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592817
ID: `5cc463d6ab8e1e6f` | Provenance: `visible_rise_state_not_full_coverage`

Solution:  Production operations require robust monitoring, rapid diagnostics via logs, and automated execution. Data Fusion provides detailed logs for every run and allows you to automate workflows using triggers, which can run pipelines on a schedule or in response to events.

The on-call data engineer opens the pipeline's run history in the Studio and sees the "Failed" status.

They navigate to the Logs and find a clear error message: Access Denied: Service Account does not have bigquery.jobs.create permission on project-123.

This immediately points to a recent IAM policy change, allowing for a rapid resolution with the cloud security team.

## Bloque `cmejnqltf001606eycxqk4i0i`

For more information of the full capabilities and features available in Data Fusion, check out the official documentation
(opens in a new tab)
.

## Bloque `cmejiie4u008s07d0h5nw40km`

*(sin texto visible)*

## Bloque `cmffskaei00pi07kt9x2wcnv8`

Next up: Build a batch pipeline with Cloud Data Fusion

In the next hands-on lab, you will practice using Cloud Data Fusion to build a complete batch data pipeline. You'll extract data from a standard CSV file, apply powerful transformations with the interactive Wrangler tool, and load the clean data into a BigQuery table, making it ready for analysis.

Imagen visible: `images/1bcfd52d1c4967ee.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 28. Building Batch Pipelines in Cloud Data Fusion (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/53/labs/592818

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `3db08306eee1e24d` | Provenance: `extracted_page`

# GSP807

Origen: https://www.skills.google/paths/16/course_templates/53/labs/592818

#### Checkpoints

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP807

## Overview

ETL stands for Extract Transform and Load. There are various other mutations of this concept
including EL, ELT, and ELTL.

This lab will teach you how to use the Pipeline Studio in Cloud Data Fusion to build an ETL pipeline. Pipeline Studio exposes the building blocks and built-in plugins for you to build your batch pipeline, one node at a time. You will also use the Wrangler plugin to build and apply transformations to your data that goes through the pipeline.

The most common source of data for ETL applications is typically data stored in comma separated value (CSV) format text files, as many database systems export and import data in this fashion. For the purposes of this lab you’ll be using a CSV file, but the same techniques can be applied to DB sources as well as any other data source that you have available.

The output will be written to a BigQuery table and you’ll use standard SQL to perform data analytics against this target data set.

### Objectives

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `0606896e1b1ade0c` | Provenance: `extracted_page`

In this lab, you will learn how to:

- Create a batch pipeline with Pipeline Studio in Cloud Data Fusion.
- Use Wrangler to interactively transform data.
- Write output into BigQuery.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, 02:00:00), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.

**Note:** Once you click **Start lab**, it will take about **15 - 20 minutes** for the lab to provision necessary resources and create a Data Fusion instance.
   During that time, you can read through the steps below to get familiar with the goals of the lab.When you see lab credentials (**Username** and **Password**) in the left panel, the instance is created and you can continue logging into the console.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud console.
5. Click **Open Google console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### How to start your lab and sign in to the Google Cloud console

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `367c2c456bf43296` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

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

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `42a880e63e3651ed` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin working on Google Cloud, you must ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `3ab8e44eeb1131ca` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), click **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu** > **Cloud overview**.

If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud overview**.
2. From the **Project info** card, copy the **Project number**.
3. On the **Navigation menu**, click **IAM & Admin** > **IAM**.
4. At the top of the **IAM** page, click **Add**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

Replace `{project-number}` with your project number.

6. For **Select a role**, select **Basic** (or Project) > **Editor**.
7. Click **Save**.

## Task 1. Load the data

In this task, you create a Cloud Storage bucket in your project and stage a CSV file. Cloud Data Fusion later reads data out of this storage bucket.

1. In Cloud Shell, execute the following commands to create a new bucket and copy the relevant data into it:

export BUCKET=$GOOGLE\_CLOUD\_PROJECT
gcloud storage buckets create gs://$BUCKET

The created bucket name is your Project ID.

2. To copy the data files (a CSV and an XML file) into your bucket, run the following command:

gsutil cp gs://cloud-training/OCBL163/titanic.csv gs://$BUCKET

Click *Check my progress* to verify the objective.
Load the data

## Task 2. Add the necessary permissions for your Cloud Data Fusion instance

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `97203ea92e29ffec` | Provenance: `extracted_page`

In this task, you grant the necessary IAM roles to the service account associated with the Cloud Data Fusion instance.

1. In the Google Cloud console, on the **Navigation menu** click **View All Products**, from **Analytics** Categories, select **Data Fusion > Instances**. You should see a Cloud Data Fusion instance already setup and ready for use.

**Note**: Creation of the instance takes around 10 minutes. Please wait for it to be ready.

2. In the Google Cloud console, on the Navigation menu, click **IAM & Admin > IAM**.
3. Locate the Compute Engine default service account `{project-number}-compute@developer.gserviceaccount.com`, and then copy the **Service Account** to your clipboard.
4. On the IAM Permissions page, click **+Grant Access**.
5. In the New principals field paste the service account.
6. For **Select a role**, type **Cloud Data Fusion API Service Agent**, then select it.
7. Click **+ Add another role**.
8. For **Select a role**, type **Dataproc Administrator**, then select it.
9. Click **Save**.

Click *Check my progress* to verify the objective.
Add Cloud Data Fusion API Service Agent role to service account

### Grant service account user permission

1. In the console, on the **Navigation menu**, click **IAM & admin > IAM**.
2. Select the **Include Google-provided role grants** checkbox.
3. Scroll down the list to find the Google-managed Cloud Data Fusion service account that looks like `service-{project-number}@gcp-sa-datafusion.iam.gserviceaccount.com` and then copy the service account name to your clipboard.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `d0927cabd7174e7b` | Provenance: `extracted_page`

4. Next, navigate to the **IAM & admin > Service Accounts**.
5. Click on the default compute engine account that looks like `{project-number}-compute@developer.gserviceaccount.com`, and select the **Principals with access** tab on the top navigation.
6. Click on the **Grant Access** button.
7. In the **New Principals** field, paste the service account you copied earlier.
8. In the **Role** dropdown menu, select **Service Account User**.
9. Click **Save**.

## Task 3. Build a batch pipeline

In this task, you use the Wrangler component in Cloud Data Fusion to prepare and clean raw data. This iterative process allows you to visualize transformations in real time.

1. In the Google Cloud console, on the **Navigation menu**, click **Data Fusion > Instances**.
2. For your instance, click **View Instance**. If prompted, use your lab credentials to sign in. If prompted to take a tour, click **No, Thanks**.
3. In the Cloud Data Fusion UI, on the **Navigation menu**, click **Wrangler**.
4. On the left panel, click **(GCS) Google Cloud Storage**, select **Cloud Storage Default**.
5. Click on the bucket corresponding to your project ID.
6. Click on **titanic.csv**.
7. In the **Parsing Options** dialog box, for **Format**, select **text**, and then click **Confirm**.

The data is loaded into the Wrangler screen. You can now start applying the data transformations iteratively.

8. To parse the raw CSV data into a tabular format, click the **arrow** next to the **body** column heading, select **Parse**, and then select **CSV**.
9. In the **Parse as CSV dialog** box, select the **Set first row as header** checkbox, and then click **Apply**.

**Note:** You may ignore the **deprecation** warning next to the **Set first row as header** checkbox.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `8631cfd992d68276` | Provenance: `extracted_page`

10. At this stage, the raw data is parsed and you can see the columns generated by this operation (columns to the right of the *body* column). On the far right, you see the list of all column names.

11. To remove the raw data column, click the **arrow** next to the **body** column heading, and then click **Delete column**.

**Note:** To apply transformations, you can also use the command line interface (CLI). The CLI is the black bar at the bottom of the screen (with the green **$** prompt). As you start typing commands the autofill feature kicks in and presents you with a matching option. For example, to drop the body column, you could have alternatively used the directive: `drop :body`.

12. On the right side of the Wrangler UI, click the **Transformation steps** tab to view your current recipe.

**Note:** Both the menu selections and the CLI create directives that are visible on the **Transformation steps**
tab on the right of the screen. Directives are individual transformations that are collectively referred to as a recipe.

For the purpose of this lab, the two transformations, or recipe, are sufficient to create the ETL pipeline. The next step is to bring this recipe into a pipeline building step where the recipe represents the T in ETL.

13. Click on the **Create a Pipeline** button to jump into the next section to create a pipeline, where you’ll see how the ETL pipeline comes together.
14. When presented with the next dialog, select **Batch pipeline** to continue.

**Note:** A batch pipeline can be run interactively or scheduled to run as frequently as every 5 minutes or as little as once a year.

## Task 4. Configure the BigQuery sink

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `d10abe6f9202781d` | Provenance: `extracted_page`

The rest of the pipeline building tasks will take in the pipeline studio, the UI that lets you compose data pipelines visually. You should now see the primary building blocks of your ETL pipeline in the studio.

At this point, you will see two nodes in your pipeline: the **GCS File** plugin that will read the CSV file from Google Cloud Storage and the **Wrangler** plugin that contains the recipe with the transformations.

**Note:** A node in a pipeline is an object that is connected in a sequence to produce a Directed Acyclic Graph. E.g. Source, Sink, Transform, Action, etc.

These two plugins (nodes) represent the E and the T in your ETL pipeline. To complete this pipeline add the BigQuery sink, the L portion of our ETL.

1. To add the BigQuery sink to the pipeline, navigate to the **Sink** section on the left panel and click on the **BigQuery** icon to place it on the canvas.

2. Once the BigQuery sink has been placed on the canvas, connect the Wrangler node with the BigQuery node. Do this by dragging the arrow from the Wrangler node to connect to the BigQuery node as illustrated below. All that’s left to do now is to specify some configuration options so that you can write the data to the dataset you want.

## Task 5. Configure the pipeline

Now it’s time to configure the pipeline. You can do this by opening each of the nodes' properties to verify its settings and/or make any additional changes.

1. Hover your mouse over the **GCS** node and a **Properties** button will be displayed. Click on this button to open up the configuration settings.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `093cdf1ab7e96134` | Provenance: `extracted_page`

Each plugin has a few mandatory fields that must be present and they are marked with an asterisk ( \* ). Depending on the plugin you are using, you may see an **Input** **Schema**, on the left, a **Configuration** section in the middle, and an **Output** **Schema** on the right.

You will notice that Sink plugins don’t have an output schema and Source plugins don’t have an input schema. Both Sink and Source plugins will have a mandatory **Reference Name** field as well to identify the data source/sink for lineage.

Each plugin will have a **Label** field. This is the label of the node you see on the canvas where your pipeline is displayed.

2. Click the **X** on the top right of the Properties box to close it.
3. Next, hover over your **Wrangler** node and click on **Properties**.

**Note:** 
Plugins like Wrangler that contain an input schema. These are the fields that are being passed in to the plugin to be processed. Once they are processed by the plugin outgoing data may be sent out in the output schema to the next node in the pipeline, or in the case of a sink written to a dataset.

4. Click on **X** on the top right of the Properties box to close it.
5. Hover your mouse over your BigQuery node, click on **Properties** and enter the following configuration settings:

- For **Reference Name**, enter `Titanic_BQ`.
   - For **Dataset**, enter `demo`.
   - For **Table**, enter `titanic`.
6. Click on **X** on the top right of the Properties box to close it.

## Task 6. Test the pipeline

All that’s left to do now is to test your pipeline to see that it works as expected, but before you do that make sure to name and save your draft so you won’t lose any of your work.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `0bb282925b977134` | Provenance: `extracted_page`

1. Now click **Save** from the upper-right corner menu. You will be prompted to give a **Name** and add a **description** to the pipeline.

- Enter `ETL-batch-pipeline` as the name of your **pipeline**.
   - Enter `ETL pipeline to parse CSV, transform and write output to BigQuery` for the **description**.
2. Click on **Save**.
3. To test your pipeline, click on the **Preview** icon. The button bar will now show a run icon that you can click to run the pipeline in preview mode.
4. Click on the **Run** icon. While the pipeline is running in preview mode, no data is actually written to the BigQuery table, but you will be able to confirm that data is being read properly and that it will be written as expected once the pipeline is deployed. The preview button is a toggle so be sure to click it again to get out of preview mode when done.
5. When your pipeline completes running, hover your mouse over your **Wrangler** node and click on **Properties**.Then click on **Preview** tab. If all went well you should see the raw data that came in from the input, the node to the left, and the parsed records that will be emitted as output, to the node on the right.Click on **X** on the top right of the Properties box to close it.

**Note:** Each node that operates on data should show you similar output. This is a good way to prove your work to make sure you are on the right track before deploying your pipeline. If you encounter any errors you can easily fix it while in draft mode.

6. Click on the **Preview** icon again, this time to toggle out of Preview mode.
7. If everything looks good so far, you can proceed to deploy the pipeline. Click on the **Deploy** icon on the top right to deploy the pipeline.

You will see a confirmation dialog that your pipeline is being deployed:

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `796077e1fce51b50` | Provenance: `extracted_page`

8. Once your pipeline has successfully deployed, you’re now ready to run your ETL pipeline and load some data into BigQuery.
9. Click on the **Run** icon to execute the ETL job.
10. When done, you should see pipeline status changes to **Succeeded** indicating that the pipeline ran successfully.
11. As data is processed by the pipeline, you will see metrics being emitted by each node in the pipeline indicating how many records have been processed.
    In the parse operation it displays 892 records whereas in the source there were 893 records, so what happened? The parse operation took the first row and consumed it to set the column headings, so the remaining 892 records are what was left to process.

Click *Check my progress* to verify the objective
Deploy and execute batch pipeline

## Task 7. View the results

The pipeline writes output into a BigQuery table. You can verify that using the following steps.

1. In a new tab, open the [BigQuery UI in the Cloud Console](https://console.cloud.google.com/bigquery) or right-click on the Console tab and select **Duplicate**, then use the **Navigation menu** to select **BigQuery**. When prompted, click **Done**.
2. In the left pane, in the **Classic Explorer** section, click your `Project ID` (it will start with `qwiklabs`).
3. Under the **demo** dataset in your project, click the **titanic** table and click **"+"** (SQL query), then run a simple query, such as:

SELECT \* FROM `demo.titanic` LIMIT 10

Click *Check my progress* to verify the objective
View the results

## Congratulations!

You have now learned to use the building blocks available in Cloud Data Fusion's *Pipeline Studio* to build a batch pipeline. You also learned to use Wrangler to create transformation steps for your data.

### Take your next lab

### [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `aee4e89f8938f00d` | Provenance: `extracted_page`

Continue with [Building Transformations and Preparing Data with Wrangler in Cloud Data Fusion](https://skills.google/catalog_lab/2725).

**Manual Last Updated September 3, 2026**

**Lab Last Tested September 3, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 29. Congratulations: Course summary (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819

### [page] Orchestrate and monitor batch data pipelines - Congratulations: Course summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `41e425276e1753c9` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Congratulations: Course summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `515e0d117e0ea3d5` | Provenance: `recovered_local_resource`

## Congratulations: Course summary

Congratulations: Course summary

Welcome to the final episode of "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines!

In this episode, we're celebrating your accomplishment in completing the Build Batch Data Pipelines on Google Cloud course, where you mastered designing, building, and optimizing pipelines using powerful tools like Dataflow and Serverless for Apache Spark.

You'll hear about how the course focused on real-world scenarios, from managing high-volume data for a retail superstore to ensuring data quality, orchestrating complex workflows, and monitoring for operational excellence.

Click the play button to listen to the audio clip.

3:57
1x
Transcript

What you've accomplished

You've mastered the core concepts of building scalable, reliable batch data pipelines. Here’s a quick recap of the key skills you've developed throughout this course.

Topic

Key concept

Why it matters

Data processing engines

You worked with Dataflow for Apache Beam and Serverless for Apache Spark, learning how to select the right engine for the job based on team expertise and workload requirements.

Choosing the right tool is key for efficiency and leveraging your team’s existing skills, ensuring the pipeline is a good fit.

Data quality and transformation

You learned to build trust in data by implementing solid validation rules and using the Dead Letter Queue (DLQ) pattern to handle problematic records. You also covered schema evolution and deduplication using functions like Dataflow's Combine and Spark's window functions.

Data quality is crucial for accurate reporting and reliable business decisions, and building trust in data is the number one priority.

Orchestration

### [recovered_html_bundle] html_bundle: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `ed5ea140786347e5` | Provenance: `recovered_local_resource`

You explored Cloud Composer (managed Apache Airflow) to automate complex workflows using Directed Acyclic Graphs (DAGs). This approach promotes clean and robust pipelines by using best-practice provider-specific operators.

Orchestration automates your processes, making pipelines more robust and easier to manage.

Monitoring and optimization

You gained skills in monitoring pipeline health and performance using Cloud Monitoring and Cloud Logging. This included identifying and resolving bottlenecks like data skew, as well as optimizing for cost and speed.

Proactive monitoring ensures your data is always available on time, helps identify bottlenecks, and is a strategic imperative for operational efficiency.

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

•

Continue learning: Explore more advanced topics on Google Skills, like streaming data pipelines, or machine learning pipelines with Vertex AI.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

What new challenge will you tackle next? We’re excited to see what you build!

Congratulations on completing this training!

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Congratulations: Course summary

Welcome to the final episode of "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines!

### [recovered_html_bundle] html_bundle: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `b294f77c1af890db` | Provenance: `recovered_local_resource`

In this episode, we're celebrating your accomplishment in completing the Build Batch Data Pipelines on Google Cloud course, where you mastered designing, building, and optimizing pipelines using powerful tools like Dataflow and Serverless for Apache Spark.

You'll hear about how the course focused on real-world scenarios, from managing high-volume data for a retail superstore to ensuring data quality, orchestrating complex workflows, and monitoring for operational excellence.

Click the play button to listen to the audio clip.

0:00
1x
Transcript

What you've accomplished

You've mastered the core concepts of building scalable, reliable batch data pipelines. Here’s a quick recap of the key skills you've developed throughout this course.

Topic

Key concept

Why it matters

Data processing engines

You worked with Dataflow for Apache Beam and Serverless for Apache Spark, learning how to select the right engine for the job based on team expertise and workload requirements.

Choosing the right tool is key for efficiency and leveraging your team’s existing skills, ensuring the pipeline is a good fit.

Data quality and transformation

You learned to build trust in data by implementing solid validation rules and using the Dead Letter Queue (DLQ) pattern to handle problematic records. You also covered schema evolution and deduplication using functions like Dataflow's Combine and Spark's window functions.

Data quality is crucial for accurate reporting and reliable business decisions, and building trust in data is the number one priority.

Orchestration

You explored Cloud Composer (managed Apache Airflow) to automate complex workflows using Directed Acyclic Graphs (DAGs). This approach promotes clean and robust pipelines by using best-practice provider-specific operators.

### [recovered_html_bundle] html_bundle: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `df9dd982cf767f5f` | Provenance: `recovered_local_resource`

Orchestration automates your processes, making pipelines more robust and easier to manage.

Monitoring and optimization

You gained skills in monitoring pipeline health and performance using Cloud Monitoring and Cloud Logging. This included identifying and resolving bottlenecks like data skew, as well as optimizing for cost and speed.

Proactive monitoring ensures your data is always available on time, helps identify bottlenecks, and is a strategic imperative for operational efficiency.

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

•

Continue learning: Explore more advanced topics on Google Skills, like streaming data pipelines, or machine learning pipelines with Vertex AI.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

What new challenge will you tackle next? We’re excited to see what you build!

Congratulations on completing this training!

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `64b3458b26296db7` | Provenance: `visible_rise_state_not_full_coverage`

# Congratulations: Course summary

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
Identificador Rise: `SzAcucdyQoGq1InwEhDF4fLJXHNptE5E`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf12ok1003qc07ix7oej40eq`

Welcome to the final episode of "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines!

In this episode, we're celebrating your accomplishment in completing the Build Batch Data Pipelines on Google Cloud course, where you mastered designing, building, and optimizing pipelines using powerful tools like Dataflow and Serverless for Apache Spark.

You'll hear about how the course focused on real-world scenarios, from managing high-volume data for a retail superstore to ensuring data quality, orchestrating complex workflows, and monitoring for operational excellence.

## Bloque `cmf12ok1003qd07ixb7rgg8hb`

Click the play button to listen to the audio clip.

## Bloque `cmf12ok1003qe07ixekpmc8x6`

0:00
1x

## Bloque `cmf12ok1003qf07ixhkrvhztc`

Transcript

### Estado visible: Transcript

Transcript

WEBVTT

00:00:00.000 --> 00:00:05.100

Welcome back to the deep dive, and first off, a huge congratulations directly to you. Absolutely,

00:00:05.100 --> 00:00:12.300

well done! You just, you know, wrapped up the "Build Batch Data Pipelines on Google Cloud" course. That's, that's really something. It is. It's

00:00:12.300 --> 00:00:20.600

fantastic to think about what you can do. Now, you're really set up to design, build, and crucially, optimize these pipelines on Google Cloud.

00:00:20.900 --> 00:00:26.400

Yeah, "optimize" is key. It's not just about making it work once. Exactly, and you tackled some

00:00:26.400 --> 00:00:36.600

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `b62f8903b0c39d37` | Provenance: `visible_rise_state_not_full_coverage`

real-world stuff, right? Like that "Cymbal Superstore" scenario. Oh yeah, dealing with all that high-volume, sometimes messy, transaction data, that's proper hands-on experience.

00:00:36.600 --> 00:00:40.200

That really makes it stick, doesn't it? Right. So, okay, you understand why you need good

00:00:40.200 --> 00:00:52.400

pipelines? Then comes the "how." You really got into two very powerful engines: Dataflow for Apache Beam, and Serverless for Apache Spark. I mean, mastering those must feel pretty good.

00:00:52.400 --> 00:01:05.800

Oh, definitely! And they're complementary, you know? With Dataflow, you saw that unified model: batch and streams. Same code, basically. That's a big plus, and the dynamic work rebalancing, how it just sorts itself out to

00:01:05.800 --> 00:01:18.000

run efficiently. Yeah, smart stuff. Then with Serverless Spark, you got into native Spark using data frames, Spark SQL, maybe for more complex, specific transformations. So, it's about picking the right tool

00:01:18.000 --> 00:01:20.300

for the job, not just one being better.

00:01:20.700 --> 00:01:39.100

Precisely. It's about what fits, you know? Maybe your team knows Spark really well or Python for analytics; that could speed things up. Dataflow might be simpler for those, let's say, complex mixed workloads. It really comes down to the team and the specific use case. Makes sense. Okay, so beyond just

00:01:39.400 --> 00:01:44.300

like moving the data around, the course hit hard on data quality. That seems absolutely critical.

00:01:44.300 --> 00:01:51.600

It is. Probably the number one headache if you don't get it right. Assuming the data is perfect is, well, usually wrong. Yeah, I can imagine. So, what'd you learn to do

00:01:51.600 --> 00:01:59.800

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `a64ca15eec1017c1` | Provenance: `visible_rise_state_not_full_coverage`

about that? Well, you really learned how to build trust in the data, implementing solid validation rules and handling... Yeah, you used the Dead Letter Queue

00:02:00.000 --> 00:02:07.700

pattern, you know, DLQ? Yeah, like a holding area for bad records. Exactly, that with Dataflow's `Pardo` transforms or Spark's `dataframe` API,

00:02:08.100 --> 00:02:29.800

plus tackling schema evolution, knowing additive versus breaking changes. Oh, that's a tricky one! It can be, and you even looked at the facade view pattern to kind of shield downstream users from those changes. And of course, deduplication, making sure you process things exactly once using things like Dataflow's `Combine` or Spark's `Window` functions, super important.

00:02:29.900 --> 00:02:40.000

Okay, so you've got quality data flowing through the right engine, but making it all run automatically, reliably, that's orchestration, right? You covered that, too? Absolutely, Cloud Composer was the star there. Google Cloud's managed Apache Airflow.

00:02:40.000 --> 00:02:59.800

You learn to build DAGs—the workflow directed acyclic graph. Got it. Yep. Using those best-practice provider-specific operators, so direct integrations for Dataflow, for Spark, not just running scripts off a `BashOperator`. Exactly, avoiding that anti-pattern leads to much cleaner, much more robust pipelines that are actually

00:03:00.000 --> 00:03:08.500

easier to manage. Okay, engine, quality, orchestration. Yeah, the final piece feels like, well, knowing if it's actually working properly day-to-day: monitoring.

00:03:08.500 --> 00:03:15.900

You nailed it. That's the operational excellence part: unified observability.

00:03:15.900 --> 00:03:29.800

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `2b321771533ed6f5` | Provenance: `visible_rise_state_not_full_coverage`

Using Cloud Monitoring and Cloud Logging so you can see everything in one place, pretty much, setting up alerts, so you know immediately if a DAG fails, tracking metrics. It's about building that long-term reliability and trust. It just runs. Fantastic. What?

00:03:29.900 --> 00:03:40.000

Seriously, again, huge congratulations on getting through all that. It's a comprehensive course, it really is, and definitely keep going. Keep building those skills. Google Cloud Skills Boost is right there, you know, a great resource for development. Absolutely. And

00:03:40.000 --> 00:03:56.500

just think, the skills you have now—they don't just build pipelines, they build data trust, they build business agility. That's fundamental today. Imagine what you'll tackle next with this knowledge, what complex problem are you going to solve? That's the exciting part.

## Bloque `cmf12ok1003qg07ixd7gxd5br`

What you've accomplished

You've mastered the core concepts of building scalable, reliable batch data pipelines. Here’s a quick recap of the key skills you've developed throughout this course.

## Bloque `cmf12ok1003qh07ix9hlah2yp`

Topic

Key concept

Why it matters

Data processing engines

You worked with Dataflow for Apache Beam and Serverless for Apache Spark, learning how to select the right engine for the job based on team expertise and workload requirements.

Choosing the right tool is key for efficiency and leveraging your team’s existing skills, ensuring the pipeline is a good fit.

Data quality and transformation

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `30be0febbdb5ff94` | Provenance: `visible_rise_state_not_full_coverage`

You learned to build trust in data by implementing solid validation rules and using the Dead Letter Queue (DLQ) pattern to handle problematic records. You also covered schema evolution and deduplication using functions like Dataflow's Combine and Spark's window functions.

Data quality is crucial for accurate reporting and reliable business decisions, and building trust in data is the number one priority.

Orchestration

You explored Cloud Composer (managed Apache Airflow) to automate complex workflows using Directed Acyclic Graphs (DAGs). This approach promotes clean and robust pipelines by using best-practice provider-specific operators.

Orchestration automates your processes, making pipelines more robust and easier to manage.

Monitoring and optimization

You gained skills in monitoring pipeline health and performance using Cloud Monitoring and Cloud Logging. This included identifying and resolving bottlenecks like data skew, as well as optimizing for cost and speed.

Proactive monitoring ensures your data is always available on time, helps identify bottlenecks, and is a strategic imperative for operational efficiency.

## Bloque `cmf13khni002e06ft0loh5q47`

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

## Bloque `cmf13llk703yd07ix9eu780df`

•

Continue learning: Explore more advanced topics on Google Skills, like streaming data pipelines, or machine learning pipelines with Vertex AI.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

## Bloque `cmf13ni9a00bp07fxh7nhhu1b`

### [rise_deep_observation] Observación: 592819
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592819
ID: `28f8e2f26de257f3` | Provenance: `visible_rise_state_not_full_coverage`

What new challenge will you tackle next? We’re excited to see what you build!

## Bloque `cmf12pnm906k007m9gzkb5fhx`

Congratulations on completing this training!

## Bloque `cmezfpoyg001h06bfhms4gz2f`

*(sin texto visible)*

Imagen visible: `images/4e20c0091069e3ad.png`
Descripción:

Imagen visible: `images/f7dd50f5665cc03b.png`
Descripción:

## 99. Progress (`badge`)
Sources: https://www.skills.google/paths/16/course_templates/53/badge

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/53/badge
ID: `05f0cedff3ec0e06` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/53/badge

### Building Batch Pipelines in Cloud Data Fusion

access\_time
1 hour 30 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

