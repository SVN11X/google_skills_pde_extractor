# Data connections and orchestration

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592798` (kind: `html_bundle`, order: 8)
- Chunks: 29 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798

## [page] Design and build batch data pipelines - Data connections and orchestration | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798
ID: `33b9f4e0a2330eec` | Provenance: `extracted_page`

# Design and build batch data pipelines - Data connections and orchestration | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592798

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [recovered_html_bundle] html_bundle: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

## [rise_deep_observation] Observación: 592798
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

