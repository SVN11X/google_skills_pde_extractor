# Execute an Apache Spark pipeline

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592799` (kind: `html_bundle`, order: 9)
- Chunks: 24 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799

## [page] Design and build batch data pipelines - Execute an Apache Spark pipeline | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `1d2bd631d3824ea8` | Provenance: `extracted_page`

# Design and build batch data pipelines - Execute an Apache Spark pipeline | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [recovered_html_bundle] html_bundle: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592799
ID: `fde9b5866d115f16` | Provenance: `visible_rise_state_not_full_coverage`

In this demo, we'll execute a simple Spark batch job on Serverless for Apache Spark for data ingestion with Cloud Composer. As a refresher, Cymbal Superstore is using Serverless for Apache Spark to run their batch workloads. They want to analyze the highest-selling products on an hourly basis to advertise the product in their trending section. They need a way to automatically trigger the batch workload every hour. This is a simple use case where Cloud Composer integration with Serverless for Apache Spark can help by automatically triggering the batch job for last-hour aggregation every hour.

Make sure you have selected the right project where the data is stored. Go to Buckets and filter on the bucket name. Let's go inside this bucket and see how our data is being stored. This is your warehouse directory where the Iceberg tables are reading data from. And this is the database where your Iceberg table is stored.

The information here includes tables, distribution centers, events, invalid event data, order items, and orders payments, and many more. For the current problem at hand, we need to join the order items and orders tables to get the required results.

Let's look at how we can run a job for this PySpark logic. Then we can upload this to Serverless for Apache Spark and submit a job. In order to run as a batch job, you need to provide the Iceberg Spark runtime JAR and the Iceberg BigQuery catalog JAR. You can download and upload these JARs from Google Cloud-specified locations to your own buckets, and then specify this path when submitting your batch job using the gcloud CLI.

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

## [rise_deep_observation] Observación: 592799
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

