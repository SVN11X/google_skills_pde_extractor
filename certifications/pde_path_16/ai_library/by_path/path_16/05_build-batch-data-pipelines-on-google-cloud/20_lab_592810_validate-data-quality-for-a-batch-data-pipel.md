# Validate Data Quality for a Batch Data Pipeline using Serverless for Apache Spark

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `lab_592810` (kind: `lab`, order: 20)
- Chunks: 11 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/53/labs/592810

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

