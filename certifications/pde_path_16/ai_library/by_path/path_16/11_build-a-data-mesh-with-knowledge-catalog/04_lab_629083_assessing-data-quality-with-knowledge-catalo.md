# Assessing Data Quality with Knowledge Catalog

- Module: Build a Data Mesh with Knowledge Catalog (`course_templates_681`)
- Submodule: `lab_629083` (kind: `lab`, order: 4)
- Chunks: 11 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/681/labs/629083

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `9934df66bb3870a0` | Provenance: `extracted_page`

# GSP1158

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629083

#### Checkpoints

Create a lake, zone, and asset

Check my progress

/ 20

Query BigQuery table to review data quality

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

Review data quality results in BigQuery

Check my progress

/ 20

Create a lake, zone, and asset

Check my progress

/ 20

Query BigQuery table to review data quality

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

Review data quality results in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1158

## Overview

[Knowledge Catalog](https://cloud.google.com/products/knowledge-catalog) is an intelligent data fabric that enables organizations to centrally discover, manage, monitor, and govern their data across data lakes, data warehouses, and data marts to power analytics at scale.

A valuable feature of Knowledge Catalog is the ability to define and run data quality checks on Knowledge Catalog assets such as BigQuery tables and Cloud Storage files. Using [Data quality tasks](https://cloud.google.com/dataplex/docs/data-quality-tasks-overview), you can integrate data quality checks into everyday workflows by validating data that is part of a data production pipeline, regularly monitoring the quality of your data against a set of criteria, and building data quality reports for regulatory requirements.

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a1649067ab27227b` | Provenance: `extracted_page`

In this lab, you learn how to assess data quality using Knowledge Catalog by creating a custom data quality specification file and using it to define and run a data quality job on BigQuery data.

### What you'll do

- Create a Knowledge Catalog lake, zone, and asset.
- Query a BigQuery table to review data quality.
- Create and upload a data quality specification file.
- Define and run a data quality job.
- Review the results of a data quality job.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `43b69afff85a0697` | Provenance: `extracted_page`

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `6fee53704b479987` | Provenance: `extracted_page`

Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources.

1. Click **Activate Cloud Shell** at the top of the Google Cloud console.
2. Click through the following windows:

- Continue through the Cloud Shell information window.
   - Authorize Cloud Shell to use your credentials to make Google Cloud API calls.

When you are connected, you are already authenticated, and the project is set to your **Project\_ID**, . The output contains a line that declares the **Project\_ID** for this session:

Your Cloud Platform project in this session is set to {{{project\_0.project\_id | "PROJECT\_ID"}}}

`gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

3. (Optional) You can list the active account name with this command:

gcloud auth list

4. Click **Authorize**.

**Output:**

ACTIVE: \*
ACCOUNT: {{{user\_0.username | "ACCOUNT"}}}
To set the active account, run:
$ gcloud config set account `ACCOUNT`

5. (Optional) You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project = {{{project\_0.project\_id | "PROJECT\_ID"}}}

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Enable Dataproc API

1. In the Google Cloud console title bar, enter **Cloud Dataproc API** in the **Search** field and then click **Cloud Dataproc API** from the search results.
2. Click **Enable** if it isn't already enabled.

## Task 1. Create a lake, zone, and asset in Knowledge Catalog

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `5b6dbd1a0a990c90` | Provenance: `extracted_page`

To define and run data quality tasks, you need some Knowledge Catalog resources.

In this task, you create a new Knowledge Catalog lake to store ecommerce customer information, add a raw zone to the lake, and then attach a pre-created BigQuery dataset as a new asset in the zone.

### Create a lake

1. In the Google Cloud console, in the **Navigation menu** () > View All Products, navigate to **Analytics** > **Knowledge Catalog**.

If prompted `Welcome to the new Knowledge Catalog experience`, click **Close**.

2. Under **Manage lakes**, click **Manage**.
3. Click **Create lake**.
4. Enter the required information below to create a new lake. Leave all other fields as the default values:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | `Ecommerce Lake` |
| **Region** |  |

5. Click **Create**.

It can take up to 3 minutes for the lake to be created.

### Add a zone to the lake

1. On the **Manage** tab, click the name of your lake.
2. Click **Add Zone**.
3. Enter the required information below to create a new zone. Leave all other fields as the default values:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **Customer Contact Raw Zone** |
| **Type** | **Raw zone** |
| **Data locations** | **Regional** |

4. Click **Create**.

It can take up to 2 minutes for the zone to be created.

**Note:** You can perform the next task once the status of the zone is **Active**.

### Attach an asset to a zone

1. On the **Zones** tab, click **Customer Contact Raw Zone**.
2. On the **Assets** tab, click **Add Asset**.
3. Click **Add an asset**.
4. Enter the required information below to attach a new asset. Leave other fields as the default values.

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a8659bffdd20d4d4` | Provenance: `extracted_page`

| **Property** | **Value** |
| --- | --- |
| **Type** | **BigQuery dataset** |
| **Display Name** | **Contact Info** |
| **Dataset** | **.customers** |

5. Click **Done**.
6. Click **Continue**.
7. For **Discovery settings**, select **Inherit** to inherit the Discovery settings from the zone level, and then click **Continue**.
8. Click **Submit**.

Click **Check my progress** to verify the objective.
Create a lake, zone, and asset in Knowledge Catalog

## Task 2. Query a BigQuery table to review data quality

This lab uses two pre-created BigQuery datasets:

- **customers**: Contains one table named **contact\_info**, which contains contact information for customers such as a customer ID, name, email, and more. This is the table that you explore and check for data quality issues throughout this lab.
- **customers\_dq\_dataset**: Does not contain any tables. When you define a data quality job in a later task, you use this dataset as the destination for a new table containing the data quality job results.

In this task, you query the **customers** dataset to identify data quality issues to include as checks in a data quality job. You also specify the **customers\_dq\_dataset** dataset to store data quality job results in a later task.

### Open the BigQuery console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

The BigQuery console opens.

### Query the **contact\_info** table

1. In the **Data Explorer** pane, click the expander arrow next to your project ID, (), to list the contents.

You should see the three datasets:

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `4dc39ec4dfda567a` | Provenance: `extracted_page`

- **customer\_contact\_raw\_zone**
- **customers**
- **customers\_dq\_dataset**

2. In the SQL Editor, click **SQL query** (+). Paste the following query, and then click **Run**:

SELECT \* FROM `{{{project\_0.project\_id}}}.customers.contact\_info`
ORDER BY id
LIMIT 50

This query selects 50 records from the original table and orders the records by the customer id in the results.

3. Scroll through the results in the **Results** pane.

Notice that some records are missing customer IDs or have incorrect emails, which can make it difficult to manage customer orders.

Click **Check my progress** to verify the objective.
Query BigQuery table to review data quality

## Task 3. Create and upload a data quality specification file

Knowledge Catalog data quality check requirements are defined using the [CloudDQ](https://github.com/GoogleCloudPlatform/cloud-data-quality) YAML specification files. Once created, the YAML specification file is uploaded to a Cloud Storage bucket that is made accessible to the data quality job.

The [YAML file](https://github.com/GoogleCloudPlatform/cloud-data-quality/blob/main/REFERENCE.md) has four keys sections:

- A list of rules to run (either pre-defined or customized rules).
- Row filters to select a subset of data for validation.
- Rule bindings to apply the defined rules to the table(s).
- Optional rule dimensions to specify the types of the rules that the YAML file can contain.

In this task, you define a new YAML specification file for data quality checks that identify null customer IDs and emails in the specified BigQuery table. You also specify a pre-created BigQuery dataset named **customer\_dq\_dataset** to store the data quality results in a table named **dq\_results**.

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `35fdeb6a30b1a50e` | Provenance: `extracted_page`

After you define the file, you upload it to a pre-created Cloud Storage bucket for use in a later task to run the data quality job.

### Create the data quality specification file

1. In Cloud Shell, run the following command to create a new empty file for the data quality specification:

nano dq-customer-raw-data.yaml

2. Paste the following code into the file:

rules:
- nonNullExpectation: {}
column: id
dimension: COMPLETENESS
threshold: 1
- regexExpectation:
regex: '^[^@]+[@]{1}[^@]+$'
column: email
dimension: CONFORMANCE
ignoreNull: true
threshold: .85
postScanActions:
bigqueryExport:
resultsTable: projects/{{{project\_0.project\_id | Project ID}}}/datasets/customers\_dq\_dataset/tables/dq\_results

3. Review the code to identify the two primary data quality rules that are defined in this file.

The `dq-customer-raw-data.yaml` specifies two rules:

- The first rule refers to the completeness dimension such as null values.
- The second rule refers to the conformance dimension such as invalid values.

In this file, the two rules are bound to specific table columns:

- The first rule binding binds a **notNullExpectation** rule to the **id** column of the **contact\_info** table with a threshold of 100%, which validates if the ID column has any NULL values.
- The second rule binding binds a **regexExpectation** rule to the **email** column of the **contact\_info** table with a threshold of 85%, which checks for valid emails.

4. Enter `CTRL+X`, then `Y`, to save and close the file.

### Upload the file to Cloud Storage

- In Cloud Shell, run the following command to upload the file to a Cloud Storage bucket:

gcloud storage cp dq-customer-raw-data.yaml gs://{{{project\_0.project\_id | Project ID}}}-bucket

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `06d0935ba950c686` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create and upload a data quality specification file

## Task 4. Define and run an auto data quality job in Knowledge Catalog

The data quality process uses a data quality specification YAML file to run a data quality job and generates data quality metrics that are written to a BigQuery dataset.

In this task, you define and run an [auto data quality](https://cloud.google.com/dataplex/docs/use-auto-data-quality#gcloud) job using the data quality specification YAML file in Cloud Storage. When you define the job, you also specify the **customer\_dq\_dataset** dataset to store the data quality results.

1. In Cloud Shell, run the following command to create a data quality scan:

gcloud dataplex datascans create data-quality customer-orders-data-quality-job \
--project={{{project\_0.project\_id | Project ID}}} \
--location={{{project\_0.default\_region | Region}}} \
--data-source-resource="//bigquery.googleapis.com/projects/{{{project\_0.project\_id | Project ID}}}/datasets/customers/tables/contact\_info" \
--data-quality-spec-file="gs://{{{project\_0.project\_id | Project ID}}}-bucket/dq-customer-raw-data.yaml"

**Note:** In this lab, the Compute Engine default service account has been preconfigured to have the appropriate IAM roles and permissions. For more information, review the Knowledge Catalog documentation titled [Create a service account](https://cloud.google.com/dataplex/docs/check-data-quality#create-a-service-account).

2. Return to the console and navigate to **Knowledge Catalog**.
3. Under **Govern**, click **Data profiling & quality**.
4. Click **customer-orders-data-quality-job**.
5. Click **Run Now**.

**Note:** It can take several minutes for the job to run.

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a3d67ae5725b910d` | Provenance: `extracted_page`

Once the job is complete, notice that it's status is **1 dimension 1 rule failed**.

6. Click **View results**.

Notice that data quality rule for the **email** column is **Passed**, but for the **id** column, it is **Failed**. This is expected because:

- The rule for the **id** column is a `Null Check` with a threshold of `100%`. This means that for the rule to pass, all rows must have a value for the id. In this case, `10%` rows of **id** column of the **contact\_info** table are having `null` values. Hence, this rule is getting **Failed**.
- The rule for the **email** column is a `Regex Check` with a threshold of `85%`. This means that the rule will fail, if `15%` of the records have an invalid email format. In this case, `~10.5%` rows of **email** column of the **contact\_info** table are having invalid email. Hence this rule is getting **Passed**.

Click **Check my progress** to verify the objective.
Define and run a data quality job in Knowledge Catalog

## Task 5. Review data quality results in BigQuery

In this task, you review the tables in the **customers\_dq\_dataset** to identify records that are missing customer ID values or have an invalid values for emails.

1. Return to **BigQuery**, and in the **Data Explorer** pane, expand the arrow next to your project ID to list the contents:
2. Click the expander arrow next to the **customer\_dq\_dataset** dataset.
3. Click the **dq\_results** table.
4. Click the **Preview** tab to see the results.
5. Scroll to the column named **rule\_failed\_records\_query**.
6. Copy the first query; it starts with `WITH`.
7. Click **SQL query** (+). Copy and paste the query into the SQL Editor and click **Run**.

## [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `7f2cacca251f6f37` | Provenance: `extracted_page`

The results of the query identify that there are 10 records in the **contact\_info** table that are missing ID values. Notice `null` in each entry in the id column.
8. Repeat steps 5-7 to copy and run the second query (for the **VALID\_EMAIL** rule results) from the **rule\_failed\_records\_query** column.

The results of the query provide the email values in the **contact\_info** table that are not valid. Notice the actual invalid entries (such as `"hicks"`, `"example.com"`, or `"@"`) in each row of the `email` column.

Click **Check my progress** to verify the objective.
Review data quality results in BigQuery table

## Congratulations!

You assessed data quality using Knowledge Catalog by creating a custom data quality specification file and using it to run a data quality job on a BigQuery table.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on November 3, 2026**

**Lab Last Tested November 3, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

