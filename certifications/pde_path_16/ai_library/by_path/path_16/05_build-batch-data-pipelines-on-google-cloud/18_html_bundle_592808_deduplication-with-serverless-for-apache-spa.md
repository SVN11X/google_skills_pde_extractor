# Deduplication with Serverless for Apache Spark

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592808` (kind: `html_bundle`, order: 18)
- Chunks: 13 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808

## [page] Control data quality in batch data pipelines - Deduplication with Serverless for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808
ID: `201942daa31e9a77` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Deduplication with Serverless for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592808

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592808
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

## [recovered_html_bundle] html_bundle: 592808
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

## [recovered_html_bundle] html_bundle: 592808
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

## [recovered_html_bundle] html_bundle: 592808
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

## [recovered_html_bundle] html_bundle: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

## [rise_deep_observation] Observación: 592808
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

