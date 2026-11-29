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
            "bigQueryLoadingTemporaryDirectory": f"gs://{GCS_BUCKET}/temp/bq-load/",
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
            "bigQueryLoadingTemporaryDirectory": f"gs://{GCS_BUCKET}/temp/bq-load/",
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