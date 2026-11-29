# Log and analyze errors

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592804` (kind: `html_bundle`, order: 14)
- Chunks: 22 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804

## [page] Control data quality in batch data pipelines - Log and analyze errors | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `e9530c92eaf2b56b` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Log and analyze errors | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [recovered_html_bundle] html_bundle: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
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

## [rise_deep_observation] Observación: 592804
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592804
ID: `085d915eb2f87d4c` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

