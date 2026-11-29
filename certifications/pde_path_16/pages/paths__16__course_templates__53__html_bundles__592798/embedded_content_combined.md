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