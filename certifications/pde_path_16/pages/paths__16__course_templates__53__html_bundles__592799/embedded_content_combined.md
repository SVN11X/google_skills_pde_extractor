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