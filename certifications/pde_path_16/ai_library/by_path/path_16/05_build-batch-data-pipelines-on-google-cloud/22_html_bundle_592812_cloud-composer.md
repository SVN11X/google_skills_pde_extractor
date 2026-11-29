# Cloud Composer

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592812` (kind: `html_bundle`, order: 22)
- Chunks: 42 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812

## [page] Orchestrate and monitor batch data pipelines - Cloud Composer | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812
ID: `87d48474b1a44f16` | Provenance: `extracted_page`

# Orchestrate and monitor batch data pipelines - Cloud Composer | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592812

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [recovered_html_bundle] html_bundle: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

## [rise_deep_observation] Observación: 592812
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

