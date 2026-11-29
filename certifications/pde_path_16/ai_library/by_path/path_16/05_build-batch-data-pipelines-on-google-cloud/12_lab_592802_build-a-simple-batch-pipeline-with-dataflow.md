# Build a Simple Batch Pipeline with Dataflow Job Builder UI

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `lab_592802` (kind: `lab`, order: 12)
- Chunks: 8 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/53/labs/592802

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/53/labs/592802
ID: `dbe6d47dff47237e` | Provenance: `extracted_page`

- Now that you've mastered a simple pipeline, you're ready for a more advanced challenge. Try the next lab in this series: **Validate Data Quality in a Batch Pipeline with Dataflow job builder**, where you'll learn to use custom Python functions and handle data errors.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

