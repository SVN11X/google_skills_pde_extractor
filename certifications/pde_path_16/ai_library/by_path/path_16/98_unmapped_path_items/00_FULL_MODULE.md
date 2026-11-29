# 98. Unmapped Path Items

- Path: `16` | Module ID: `unmapped_path_items`
- Submodules: 15 | Total chunks: 525

## Tabla de contenidos

- 99. GSP1040 (`page`, 13 chunks)
- 99. GSP1052 (`page`, 9 chunks)
- 99. GSP1246 (`page`, 20 chunks)
- 99. GSP1249 (`page`, 21 chunks)
- 99. GSP1257 (`page`, 12 chunks)
- 99. GSP1258 (`page`, 14 chunks)
- 99. GSP1259 (`page`, 14 chunks)
- 99. GSP1298 (`page`, 18 chunks)
- 99. GSP1342 (`page`, 14 chunks)
- 99. GSP1343 (`page`, 22 chunks)
- 99. GSP1345 (`page`, 9 chunks)
- 99. GSP247 (`page`, 8 chunks)
- 99. GSP294 (`page`, 15 chunks)
- 99. GSP807 (`page`, 13 chunks)
- 99. Overview (`page`, 323 chunks)

## 99. GSP1040 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `f65042c905d23ab4` | Provenance: `extracted_page`

# GSP1040

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794

#### Checkpoints

Create the connection resource

Check my progress

/ 20

Set up access to a Cloud Storage data lake

Check my progress

/ 30

Create the Lakehouse table

Check my progress

/ 20

Create the external table

Check my progress

/ 10

Update external table to Lakehouse table

Check my progress

/ 20

Create the connection resource

Check my progress

/ 20

Set up access to a Cloud Storage data lake

Check my progress

/ 30

Create the Lakehouse table

Check my progress

/ 20

Create the external table

Check my progress

/ 10

Update external table to Lakehouse table

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1040

## Overview

[Lakehouse](https://cloud.google.com/products/lakehouse) is a unified storage engine that simplifies data access for data warehouses and lakes by providing uniform fine-grained access control across multi-cloud storage and open formats.

Lakehouse extends BigQuery's fine-grained row- and column-level security to tables on data resident object stores such as Amazon S3, Azure Data Lake Storage Gen2, and Google Cloud Storage. Lakehouse decouples access to the table from the underlying cloud storage data through access delegation. This feature helps you to securely grant row- and column-level access to users and pipelines in your organization without providing them full access to the table.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `61cdc1d47a901ea6` | Provenance: `extracted_page`

After you create a Lakehouse table, you can query it like other BigQuery tables. BigQuery enforces row- and column-level access controls, and every user sees only the slice of data that they are authorized to see. Governance policies are enforced on all access to the data through BigQuery APIs. For example, the [BigQuery Storage API](https://cloud.google.com/bigquery/docs/reference/storage) lets users access authorized data using open source query engines such as Apache Spark, as the following diagram shows:

## Objectives

In this lab, you will:

- Create and view a connection resource.
- Set up access to a Cloud Storage data lake.
- Create a Lakehouse table.
- Query a Lakehouse table through BigQuery.
- Set up access control policies.
- Upgrade external tables to Lakehouse tables.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `ab75f055e174c88f` | Provenance: `extracted_page`

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `d706f74b83b39f11` | Provenance: `extracted_page`

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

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

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `9e650bf33d4e1279` | Provenance: `extracted_page`

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a connection resource

Lakehouse tables access Google Cloud Storage data using a [connection resource](https://cloud.google.com/bigquery/docs/working-with-connections). A connection resource can be associated with a single table or an arbitrary group of tables in the project.

1. From the Navigation Menu, go to **BigQuery** > **Studio**. Click **Done**.
2. To create a connection, switch to **Explorer** tab and click **+ Add data**. Then use the search bar for data sources to search for **Agent Platform**. Click on the result for **Agent Platform**.
3. In the Access external data in place, select **BigQuery Federation**.
4. In the Connection type list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
5. In the Connection ID field, type `my-connection`.
6. For Location type, choose **Multi-region** and select **US (multiple regions in United States)** from dropdown.
7. Click **Create connection**.
8. To view your connection information, select the connection in the navigation menu.

9. In the **Connection info** section, copy the Service Account ID. You will need this in the following section.

Click *Check my progress* to verify the objective.
Create the connection resource

## Task 2. Set up access to a Cloud Storage data lake

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `3ccf3b7893c78b93` | Provenance: `extracted_page`

In this section, you will give the new connection resource read-only access to the Cloud Storage data lake so that BigQuery can access Cloud Storage files on behalf of users. We recommend that you grant the connection resource service account the [Storage Object Viewer](https://cloud.google.com/storage/docs/access-control/iam-roles) IAM role, which lets the service account access Cloud Storage buckets.

1. From the Navigation Menu, go to **IAM & Admin** > **IAM**.
2. Click **+Grant access**.
3. In the **New principals** field, enter the service account ID that you copied earlier.
4. In the **Select a role** field, select **Cloud Storage**, and then select **Storage Object Viewer**.

5. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

**Note:** After you migrate users to Lakehouse tables, remove direct Cloud Storage permissions from existing users. Direct file access allows users to bypass governance policies (such as row- and column-level security) set on Lakehouse tables.

Click *Check my progress* to verify the objective.
Set up access to a Cloud Storage data lake

## Task 3. Create a Lakehouse table

The following example uses the CSV file format, but you can use any format supported by Lakehouse, as shown in <Limitations>. If you're familiar with creating tables in BigQuery, then this process should be similar. The only difference is that you specify the associated cloud resource connection.

**Note:** For optimal performance, we recommend using Cloud Storage single-region or dual-region buckets and not multi-region buckets.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `4e7b3627fcd03bc0` | Provenance: `extracted_page`

If no schema was provided and the service account was not granted access to the bucket in the previous step, this step will fail with an access denied message.

### Create a dataset

1. Navigate back to **BigQuery** > **Studio**.
2. Switch to **Classic Explorer** and click the three dots next to your project name, then select **Create dataset**.

3. For the **Dataset ID**, type `demo_dataset`.
4. For Location type, choose **Multi-region** and select **US (multiple regions in United States)** from dropdown.
5. Leave the rest of the fields as default and click **Create dataset**.

Now that you have a dataset created, you can copy an existing dataset from Cloud Storage into BigQuery.

### Create the table

1. Click on three dots next to **demo\_dataset**, then choose **Create table**.

2. For **Create table from**, select **Google Cloud Storage** from the dropdown.

**Note:** A Cloud Storage bucket has been created with two datasets that you will use in this lab.

3. Click **Browse** to select the dataset. Navigate to the bucket named  and then click `customer.csv` file to import it into BigQuery, and click **Select**.
4. For **Destination**, verify your lab project has been selected and you're using the **demo\_dataset**.
5. For the table name, type `biglake_table`.
6. Set the table type to **External Table**.
7. Select the box to **Create a Lakehouse table using a Cloud Resource connection**.

Verify that your connection ID **us.my-connection** is selected. Your configuration should resemble the following:

8. For **Schema**, enable **Edit as text** and copy and paste the following schema into the text box:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `61c4ce9b581c5bde` | Provenance: `extracted_page`

[
{
"name": "customer\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "first\_name",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "last\_name",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "company",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "address",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "city",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "state",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "country",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "postal\_code",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "phone",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "fax",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "email",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "support\_rep\_id",
"type": "INTEGER",
"mode": "NULLABLE"
}
]

**Note:** Typically data lakes **do not** have a predefined schema. For this lab's purposes, we are using one to make setting column-level policies clearer.

9. Click **Create Table**.

Click *Check my progress* to verify the objective.
Create the Lakehouse table

## Task 4. Query a Lakehouse table through BigQuery

Now that you've created the Lakehouse table, you can use any BigQuery client to submit a query.

1. Click on the **biglake\_table** from **demo\_dataset**.
2. From the **biglake\_table** preview toolbar, click **Query**.
3. Run the following to query the Lakehouse table through the BigQuery Editor:

SELECT \* FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

4. Click **Run**.
5. Verify you can see all of the columns and data in the resulting table.

## Task 5. Set up access control policies

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `3f39253645b807c7` | Provenance: `extracted_page`

Once a Lakehouse table has been created, it can be managed in a similar fashion to BigQuery tables. To create access control policies for Lakehouse tables, you'll first create a taxonomy of policy tags in [BigQuery](https://cloud.google.com/bigquery/docs/best-practices-policy-tags). Then, apply the policy tags to the sensitive rows or columns. In this section, you will create a column level policy. For directions on setting up row-level security, see the [row-level security guide](https://cloud.google.com/bigquery/docs/managing-row-level-security).

For these purposes, a BigQuery taxonomy named  and an associated policy tag named **biglake-policy** has been created for you.

### Add policy tags to columns

You will now use the policy tag you created to restrict access to certain columns within the BigQuery table. For this example, you will restrict access to sensitive information such as address, postal code, and phone number.

1. From the Navigation Menu, go to **BigQuery** > **Studio**.
2. Navigate to **demo-dataset** > **biglake\_table** and click the table to open the table schema page.
3. Click **Edit schema**.
4. Check the boxes next to the **address**, **postal\_code**, and **phone** fields.
5. Click **Add policy tag**.
6. Click  to expand it to select **biglake-policy**.

7. Click **Select**.

Your columns should now have the policy tags attached to them.

8. Click **Save**.
9. Verify your table schema now resembles the following.

**Note:** The warning signs on the columns signal you don't have access to those particular fields based on the security policies in place.

### Verify the column level security

1. Open the query editor for the **biglake\_table**.
2. Run the following to query the Lakehouse table through the BigQuery Editor:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `a717596b46d4226b` | Provenance: `extracted_page`

SELECT \* FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

3. Click **Run**.

You should receive an error access denied error:

4. Now, run the following query, omitting the columns you don't have access to:

SELECT \* EXCEPT(address, phone, postal\_code)
FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

The query should run without any issues and return the columns you have access to. This example shows that column level security enforced through BigQuery can also be applied to Lakehouse tables.

## Task 6. Upgrade external tables to Lakehouse tables

You can upgrade existing tables to Lakehouse tables by associating the existing table to a cloud resource connection. For a complete list of flags and arguments, see [`bq update`](https://cloud.google.com/bigquery/docs/reference/bq-cli-reference#bq_update) and [`bq mkdef`](https://cloud.google.com/bigquery/docs/reference/bq-cli-reference#bq_mkdef).

### Create the external table

1. Click three dots next to **demo\_dataset**, then choose **Create table**.
2. For **Create table from**, choose **Google Cloud Storage** from the dropdown.
3. Click **Browse** to select the dataset. Navigate to the bucket named  and then click `invoice.csv` file to import it into BigQuery, and click **Select**.
4. For **Destination**, verify your lab project has been selected and you're using the **demo\_dataset**.
5. For the table name, use `external_table`.
6. Set the table type to **External Table**.

**Note:** Do not specify a Cloud Resource connection yet.

7. For **Schema**, enable **Edit as text** and copy and paste the following schema into the text box:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `cd33016b5227a60c` | Provenance: `extracted_page`

[
{
"name": "invoice\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "customer\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "invoice\_date",
"type": "TIMESTAMP",
"mode": "REQUIRED"
},
{
"name": "billing\_address",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_city",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_state",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_country",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_postal\_code",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "total",
"type": "NUMERIC",
"mode": "REQUIRED"
}
]

8. Click **Create Table**.

Click *Check my progress* to verify the objective.
Create the external table

### Update external table to Lakehouse table

1. Open a new Cloud Shell window and run the following command to generate a new [external table definition](https://cloud.google.com/bigquery/external-table-definition#table-definition) that specifies the connection to use:

export PROJECT\_ID=$(gcloud config get-value project)
bq mkdef \
--autodetect \
--connection\_id=$PROJECT\_ID.US.my-connection \
--source\_format=CSV \
"gs://$PROJECT\_ID/invoice.csv" > /tmp/tabledef.json

2. Verify your table definition has been created:

cat /tmp/tabledef.json

3. Get the schema from your table:

bq show --schema --format=prettyjson demo\_dataset.external\_table > /tmp/schema

4. Update the table using the new external table definition:

bq update --external\_table\_definition=/tmp/tabledef.json --schema=/tmp/schema demo\_dataset.external\_table

Click *Check my progress* to verify the objective.
Update external table to Lakehouse table

### Verify the updated table

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `f5c79c8546847f58` | Provenance: `extracted_page`

1. From the Navigation Menu, go to **BigQuery** > **Studio**.
2. Navigate to **demo-dataset** > and click **external\_table**.
3. Open the **Details** tab.
4. Verify under External Data Configuration that the table is now using the proper Connection ID.

Great! You successfully upgraded the existing external table to a Lakehouse table by associating it to a cloud resource connection.

## Congratulations!

In this lab you created a connection resource, set up access to a Cloud Storage data lake, and created a Lakehouse table from it. You then queried the Lakehouse table through BigQuery, and set up column level access control policies. Lastly, you updated an existing external table to a Lakehouse table using the connection resource.

### Next Steps / Learn More

Be sure to check out the following documentation for more practice with Lakehouse:

- [Introduction to Lakehouse external tables](https://cloud.google.com/bigquery/docs/biglake-intro)
- [Query Cloud Storage data in Lakehouse tables](https://cloud.google.com/bigquery/docs/biglake-quickstart#query_a_biglake_table_using_connectors)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on October 30, 2026**

**Lab Last Tested August 10, 2026**

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650794
ID: `987deaffa2e06118` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1052 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `eec43e99bf7da86b` | Provenance: `extracted_page`

# GSP1052

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786

#### Checkpoints

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1052

## Overview

In today's competitive environment, organizations need to quickly and easily make decisions based on real-time data. [Datastream for BigQuery](https://cloud.google.com/datastream-for-bigquery) features seamless replication from operational database sources such as AlloyDB, MySQL, PostgreSQL, and Oracle, directly into BigQuery, Google Cloud's serverless data warehouse. With a serverless, auto-scaling architecture, Datastream allows you to easily set up an ELT (Extract, Load, Transform) pipeline for low-latency data replication enabling real-time insights.

In this hands-on lab you'll deploy Cloud SQL for PostgreSQL database and import a sample data set using the `gcloud` command line. In the UI you will create and start a Datastream stream and replicate data into BigQuery.

Although you can easily copy and paste commands from the lab to the appropriate place, students should type the commands themselves to reinforce their understanding of the core concepts

#### What you'll do

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `9c919cd9d1216705` | Provenance: `extracted_page`

- Prepare a Cloud SQL for PostgreSQL instance using the Google Cloud Console
- Import data into the Cloud SQL instance
- Create a Datastream connection profile for the PostgreSQL database
- Create a Datastream connection profile for the BigQuery destination
- Create a Datastream stream and start replication
- Validate that the existing data and changes are replicated correctly into BigQuery

### Prerequisites

- Familiarity with standard Linux environments
- Familiarity with change data capture (CDC) concepts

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

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `8c6e493a41b5549d` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `166d15668acfafd5` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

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

## Task 1. Create a database for replication

In this section you will prepare a Cloud SQL for PostgreSQL database for Datastream replication.

### Create the Cloud SQL database

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `896dbd70ce6723d5` | Provenance: `extracted_page`

1. Run the following command to enable the Cloud SQL API:

gcloud services enable sqladmin.googleapis.com

2. Run the following command to create a Cloud SQL for PostgreSQL database instance:

POSTGRES\_INSTANCE=postgres-db
DATASTREAM\_IPS={{{project\_0.startup\_script.ip\_Address | IP\_ADDRESS}}}
gcloud sql instances create ${POSTGRES\_INSTANCE} \
--database-version={{{project\_0.startup\_script.postgres\_id\_long | POSTGRES\_14}}} \
--cpu=2 --memory=10GB \
--authorized-networks=${DATASTREAM\_IPS} \
--region={{{project\_0.default\_region|REGION}}} \
--root-password pwd \
--database-flags=cloudsql.logical\_decoding=on
**Note:** This command creates the database in . For other regions, be sure to replace the **`DATASTREAM_IPS`** with the right  [Datastream Public IPs](https://cloud.google.com/datastream/docs/ip-allowlists-and-regions) for your region.
**Note:** Once the database instance is created, make a note of the **instance's public IP** - you'll need this later when creating Datastream's connection profile.

Click **Check my progress** to verify the objective.

Create a database for replication

### Populate the database with sample data

Connect to the PostgreSQL database by running the following command in Cloud Shell.

gcloud sql connect postgres-db --user=postgres

When prompted for the password, enter `pwd`.

Once connected to the database, run the following SQL command to create a sample schema and table:

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `4ab23d24b66189f7` | Provenance: `extracted_page`

CREATE SCHEMA IF NOT EXISTS test;
CREATE TABLE IF NOT EXISTS test.example\_table (
id SERIAL PRIMARY KEY,
text\_col VARCHAR(50),
int\_col INT,
date\_col TIMESTAMP
);
ALTER TABLE test.example\_table REPLICA IDENTITY DEFAULT;
INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('hello', 0, '2020-01-01 00:00:00'),
('goodbye', 1, NULL),
('name', -987, NOW()),
('other', 2786, '2021-01-01 00:00:00');

### Configure the database for replication

- Run the following SQL command to create a publication and a replication slot:

CREATE PUBLICATION test\_publication FOR ALL TABLES;
ALTER USER POSTGRES WITH REPLICATION;
SELECT PG\_CREATE\_LOGICAL\_REPLICATION\_SLOT('test\_replication', 'pgoutput');

## Task 2. Create the Datastream resources and start replication

Now that the database is ready, create the Datastream connection profiles and stream to begin replication.

1. From the **Navigation menu**, click on **View All Products** under **Analytics** select **Datastream**
2. Click **Enable** to enable the Datastream API.

### **Create connection profiles**

Create two connection profiles, one for the PostgreSQL source, and another for the BigQuery destination.

#### PostgreSQL connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.
2. Select the **PostgreSQL** connection profile type.

3. For connection profile name type `postgres-cp`.
4. Enter the database connection details:

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `e95aa3beee04d05d` | Provenance: `extracted_page`

- Region:
   - The IP and port of the Cloud SQL instance created earlier (Task 1)
     - To find the IP address of your Cloud SQL instance:
       - From the Navigation menu, click on Cloud SQL.
       - On the Cloud SQL page, locate your PostgreSQL instance named postgres-db.
       - Copy the public IP address of the instance.
   - Username: `postgres`
   - For password select **Enter password manually** and type `pwd`
   - Database: `postgres`
5. Click **Continue**.
6. For **Encryption type**, select **None**.
7. Select the **IP allowlisting** connectivity method, and click **Continue**.
8. Click **RUN TEST** to make sure that Datastream can reach the database.
9. Click **Create**.

#### BigQuery connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.

2. Select the **BigQuery** connection profile type.

3. For connection profile name type `bigquery-cp`.
4. Region
5. Click **Create**.

### **Create stream**

Create the stream which connects the connection profiles created above and defines the configuration for the data to stream from source to destination.

- In the Cloud console, navigate to the **Streams** tab and click **Create stream**.

#### Define the stream details

1. For connection stream name type `test-stream`.
2. Region
3. Select **PostgreSQL** as the source type
4. Select **BigQuery** as destination type
5. Click **Continue**.

#### Define and test the source

1. Select the **postgres-cp** connection profile created in the previous step.
2. [Optional] Test connectivity by clicking **Run Test**
3. Click **Continue**.

#### Configure the source

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `7b7b7077f87236e1` | Provenance: `extracted_page`

1. Specify the replication slot name as `test_replication`.
2. Specify the publication name as `test_publication`.
3. Select the **test** schema for replication.
4. Click **Continue**.

#### Define the destination

- Select the **bigquery-cp** connection profile created in the previous step, then click **Continue**.

#### Configure the destination

1. Choose Region and select  as the BigQuery dataset location.
2. Set the staleness limit to **0 seconds**.
3. Click **Continue**.

#### Review and create the stream

- Finally, validate the stream details by clicking **Run Validation**. Once validation completes successfully, click **Create & Start** then confirm **Create & Start**.

Wait approximately 1-2 minutes until the stream status is shown as running.

Click **Check my progress** to verify the objective.

Create the Datastream resources

## Task 3. View the data in BigQuery

Now that the stream is running, see the data replicating into the BigQuery dataset.

1. In the Google Cloud console, from the **Navigation menu** go to **BigQuery**.

For the pop-up click **Done**.

2. In the BigQuery Studio explorer, expand the project node to see the list of datasets.
3. Expand the **test** dataset node.
4. Click on the **example\_table** table.
5. Click on the **Preview** tab to see the data in BigQuery.

**Note**: The data might take few minutes to appear in **Preview** section.

6. If you see the message "There is no data to display" on the preview tab, you can verify the data using the following command.

SELECT \* FROM test.example\_table ORDER BY id;

## Task 4. Check that changes in the source are replicated to BigQuery

1. Run the following command in Cloud Shell to connect to the Cloud SQL database (the password is `pwd`):

gcloud sql connect postgres-db --user=postgres

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650786
ID: `aacedc2e944f12f1` | Provenance: `extracted_page`

2. Run the following SQL commands to make some changes to the data:

INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('abc', 0, '2022-10-01 00:00:00'),
('def', 1, NULL),
('ghi', -987, NOW());
UPDATE test.example\_table SET int\_col=int\_col\*2;
DELETE FROM test.example\_table WHERE text\_col = 'abc';

3. Open the BigQuery SQL workspace and run the following query to see the changes in BigQuery:

SELECT \* FROM test.example\_table ORDER BY id;

## Congratulations!

Datastream is an important tool in your data integration and analytics toolkit! You have learned the basics of replication from PostgreSQL to BigQuery with Datastream.

**Manual Last Updated August 3, 2026**

**Lab Last Tested August 3, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1246 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `9bcd86d35d189224` | Provenance: `extracted_page`

# GSP1246

Origen: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723

#### Checkpoints

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Grant IAM Storage Object Admin role to the connection's service account

Check my progress

/ 10

Create the dataset and object table for the review images

Check my progress

/ 15

Create the Gemini models in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 25

Respond to customer reviews

Check my progress

/ 20

Prompt Gemini to provide keywords and summaries for each image

Check my progress

/ 10

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Grant IAM Storage Object Admin role to the connection's service account

Check my progress

/ 10

Create the dataset and object table for the review images

Check my progress

/ 15

Create the Gemini models in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 25

Respond to customer reviews

Check my progress

/ 20

Prompt Gemini to provide keywords and summaries for each image

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1246

## Overview

In this lab you learn how to use BigQuery Machine Learning with remote models (Gemini) in SQL to extract keywords, assess customer sentiment in customer reviews, and respond to customer reviews with zero-shot and few-shot prompts.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `a2288932435c57b6` | Provenance: `extracted_page`

BigQuery is a fully managed, AI-ready data analytics platform that helps you maximize value from your data and is designed to be multi-engine, multi-format, and multi-cloud. One of its key features is BigQuery Machine Learning, which lets you create and run machine learning (ML) models by using [SQL queries or with Colab Enterprise notebooks](https://cloud.google.com/bigquery/docs/bqml-introduction).

[Gemini](https://deepmind.google/technologies/gemini/#introduction) is a family of generative AI models developed by Google DeepMind that is designed for multimodal use cases. The Gemini API gives you access to the [Gemini models](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai).

Additionally, you'll use the Gemini model to generate summaries and extract relevant keywords from customer review images.

## Objectives

In this lab, you learn how to:

- Create a Cloud Resource connection in BigQuery.
- Create the dataset, and tables in BigQuery.
- Create the Gemini remote models in BigQuery.
- Prompt Gemini to analyze keywords and sentiment (positive, or negative) for text based customer reviews.
- Generate a report with a count of positive, and negative reviews.
- Respond to customer reviews.
- Prompt Gemini to extract a summary and keywords for each customer review image.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `4a914294ad0f9dc9` | Provenance: `extracted_page`

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `3347f660989ccb87` | Provenance: `extracted_page`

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

## Task 1. Create the cloud resource connection and grant IAM role

### Create the cloud resource connection in BigQuery

In this task you create a Cloud resource connection in BigQuery, so you can work with Gemini and Gemini models. You will also grant the cloud resource connection's service account IAM permissions, through a role, to enable it access the Agent Platform services.

### Open the BigQuery console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

The BigQuery console opens.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `5fcf7f68675fa5c3` | Provenance: `extracted_page`

3. Switch to the **Explorer** pane and click **+ Add data**, and in **Search for data sources** type **Agent Platform**.
4. Click the **Agent Platform** result, and then click **BigQuery Federation**.
5. In the **Connection type** list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
6. In the Connection ID field, enter **gemini\_conn** for your connection.
7. For **Location type** select **Multi-region** and then, from dropdown select **US** multi-region.
8. Use the defaults for the other settings.
9. Click **Create connection**.
10. In **BigQuery**, switch to the **Explorer** pane, click **Connections** and then click **gemini\_conn**.
11. In the Connection info pane, copy the service account ID to a text file for use in the next task. You will also see that the connection is added under the External Connections section of your project in the BigQuery Explorer.

### Grant Agent Platform User role to the connection's service account

1. In the console, on the **Navigation menu**, click **IAM & Admin**, and then click **IAM**.
2. Click **Grant Access**.
3. In the **New principals** field, enter the service account ID that you copied earlier.
4. In the **Select a role** field, search for **Agent Platform User**, and then select **Agent Platform User** role.
5. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

The result is the service account now includes the Agent Platform User role.

Click **Check my progress** to verify the objective.
Create the cloud resource connection and grant IAM role.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `6d3c9c9df585033e` | Provenance: `extracted_page`

## Task 2. Review images, and files, and grant IAM role to service account

In this task, you review the dataset and the image files, then you grant IAM permissions to the cloud resource connection's service account.

### Review the image files and customer reviews dataset on Cloud Storage

Before you dive into this task to grant permissions to the resource connection service account, review the dataset and the image files.

1. In the console, select the **Navigation menu** (), and then select **Cloud Storage**.
2. Click on **Buckets** and Select the **-bucket** bucket.
3. The bucket contains the `gsp1246` folder, open the folder. You will see two items in it:

- The `images` folder contains all image files you will analyze. Feel free to access the images folder and review the image files.
   - The `customer_reviews.csv` file is the dataset that contains the text based customer reviews.
   **Note:** You can use the Authenticated URL for each image and the customer\_reviews.csv file to download and review each item.

### Grant IAM Storage Object Admin role to the connection's service account

Granting IAM permissions to the resource connection's service account before you start working in BigQuery will ensure you do not encounter access denied errors when running queries.

1. Return to the root of the bucket.
2. Click **Permissions** tab.
3. Click **Grant Access**.
4. In the **New principals** field, enter the service account ID you copied earlier.
5. In the Select a role field, enter **Storage Object**, and then select **Storage Object Admin** role.
6. Click **Save**.

The result is the service account now includes the Storage Object Admin role.

Click **Check my progress** to verify the objective.
Review images, and files, and grant IAM role to service account.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `7a6f6f1cfa07156a` | Provenance: `extracted_page`

## Task 3. Create the dataset, and tables in BigQuery

In this task, you create a dataset for the project, the table for customer reviews, and the image object table.

### Create the dataset

1. In the console, select the **Navigation menu** (), and then select **BigQuery**.
2. Switch to the **Explorer** pane, for , select **View actions** () next to **Datasets**, and then select **Create dataset**.

You [create a dataset](https://cloud.google.com/bigquery/docs/datasets) to store database objects, including tables and models.
3. In the **Create dataset** pane, enter the following information:

| Field | Value |
   | --- | --- |
   | Dataset ID | **gemini\_demo** |
   | Data Location | select **US Multi-region** |

Leave the other fields at their defaults.
4. Click **Create dataset**.

The result is the `gemini_demo` dataset is created and listed underneath your project in the BigQuery Explorer.

### Create the table for the customer reviews

To create the customer reviews table you will use a SQL query.

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste the query below.

LOAD DATA OVERWRITE gemini\_demo.customer\_reviews
   (customer\_review\_id INT64, customer\_id INT64, location\_id INT64, review\_datetime DATETIME, review\_text STRING, social\_media\_source STRING, social\_media\_handle STRING)
   FROM FILES (
   format = 'CSV',
   uris = ['gs://{{{project\_0.project\_id|set at lab start}}}-bucket/gsp1246/customer\_reviews.csv']);

This query uses the [LOAD DATA statement](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage-csv#loading_csv_data_into_a_table) to load the `customer_reviews.csv` file from Cloud Storage to a BigQuery table with the given column names and data types.

1. Click **Run**.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `5cd12652649329f6` | Provenance: `extracted_page`

The result is the query is processed and the `customer_reviews` table created with the `customer_review_id`, `customer_id`, `location_id`, `review_datetime`, `review_text`, `social_media_source`, and `social_media_handle` for each review in the dataset.
2. In the Classic Explorer pane, click on the **customer\_reviews** table and review the schema and details. Feel free to query the table to review records.

### Create the object table for the review images

To create the object table you will use a SQL Query.

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste the query below.

CREATE OR REPLACE EXTERNAL TABLE
   `gemini\_demo.review\_images`
   WITH CONNECTION `us.gemini\_conn`
   OPTIONS (
   object\_metadata = 'SIMPLE',
   uris = ['gs://{{{project\_0.project\_id|set at lab start}}}-bucket/gsp1246/images/\*']
   );
3. Run the Query.

The result is the `review_images` [object table](https://cloud.google.com/bigquery/docs/object-table-introduction) is added to the `gemini_demo` dataset and loaded with the uri (the cloud storage location) of each audio review in the sample dataset.
4. In the Classic Explorer, click on the **review\_images** table and review the schema and details. Feel free to query the table to review specific records.

Click **Check my progress** to verify the objective.
Create the dataset, tables and slot reservation in BigQuery.

## Task 4. Create the Gemini models in BigQuery

Now that the tables are created, you can begin to work with them. In this task, you create a model for [Gemini in BigQuery](https://cloud.google.com/bigquery/docs/generative-ai-overview).

### Create the Gemini Flash model

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste the query below and run it.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `82be5185113d5df9` | Provenance: `extracted_page`

CREATE OR REPLACE MODEL `gemini\_demo.gemini\_flash`
   REMOTE WITH CONNECTION `us.gemini\_conn`
   OPTIONS (endpoint = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id | disablehighlight}}}')

The result is the `gemini_flash` model is created and you see it added to the `gemini_demo` dataset, in the models section.

1. In the Classic Explorer, click on the **gemini\_flash** model and review the details and schema.

Click **Check my progress** to verify the objective.
Create the Gemini models in BigQuery.

## Task 5. Prompt Gemini to analyze customer reviews for keywords and sentiment

In this task, you will use Gemini model to analyze each customer review for keywords and sentiment, either positive or negative.

### Analyze the customer reviews for keywords

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste the query below, and run it.

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_keywords` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'For each review, provide keywords from the review. Answer in JSON format with one key: keywords. Keywords should be a list.',
   review\_text) AS prompt
   FROM `gemini\_demo.customer\_reviews`
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));

This query takes customer reviews from the `customer_reviews` table, constructs prompts for the `gemini_flash` model to identify keywords within each review. The results are then stored in a new table `customer_reviews_keywords`.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `5be7a50259169418` | Provenance: `extracted_page`

Please wait. The model takes approximately 30 seconds to process the customer review records.

When the model is finished, the result is the `customer_reviews_keywords` table is created.

1. In the Classic Explorer, click on the **customer\_reviews\_keywords** table and review the schema and details.
2. Click the **+** to open **New SQL query**.
3. In the query editor, paste and run the query below.

SELECT \* FROM `gemini\_demo.customer\_reviews\_keywords`

The result is rows are displayed from the `customer_reviews_keywords` table with the `ml_generate_text_llm_result` column containing the keywords analysis, `social_media_source`, `review_text`, `customer_id`, `location_id` and `review_datetime` columns included.

### Analyze the customer reviews for positive and negative sentiment

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste the query below, and run it.

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_analysis` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'Classify the sentiment of the following text as positive or negative.',
   review\_text, "In your response don't include the sentiment explanation. Remove all extraneous information from your response, it should be a boolean response either positive or negative.") AS prompt
   FROM `gemini\_demo.customer\_reviews`
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `1a9e7c2baaf5a583` | Provenance: `extracted_page`

This query takes customer reviews from the `customer_reviews` table, constructs prompts for the `gemini_flash` model to classify the sentiment of each review. The results are then stored in a new table `customer_reviews_analysis`, so that you may use it later for further analysis.

Please wait. The model takes approximately 20 seconds to process the customer review records.

When the model is finished, the result is the `customer_reviews_analysis` table is created.

1. In the Classic Explorer, click on the **customer\_reviews\_analysis** table and review the schema and details.
2. Click the **+** to open **New SQL query**.
3. In the query editor, paste and run the query below.

SELECT \* FROM `gemini\_demo.customer\_reviews\_analysis`
   ORDER BY review\_datetime

The result is rows `customer_reviews_analysis` table with the `ml_generate_text_llm_result` column containing the sentiment analysis, with the `social_media_source`, `review_text`, `customer_id`, `location_id` and `review_datetime` columns included.

Take a look at some of the records. You may notice some of the results for positive and negative may not be formatted correctly, with extraneous characters like periods, or extra space. You can sanitize the records by using the view below.

### Create a view to sanitize the records

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste and run the query below.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `994dea7205cc4de4` | Provenance: `extracted_page`

CREATE OR REPLACE VIEW gemini\_demo.cleaned\_data\_view AS
   SELECT
   REPLACE(REPLACE(REPLACE(LOWER(ml\_generate\_text\_llm\_result), '.', ''), ' ', ''), '\n', '') AS sentiment,
   REGEXP\_REPLACE(REGEXP\_REPLACE(REGEXP\_REPLACE(social\_media\_source, r'Google(\+|\sReviews|\sLocal|\sMy\sBusiness|\sreviews|\sMaps)?',
   'Google'), 'YELP', 'Yelp'), r'SocialMedia1?', 'Social Media') AS social\_media\_source,
   review\_text,
   customer\_id,
   location\_id,
   review\_datetime
   FROM
   gemini\_demo.customer\_reviews\_analysis;

The query creates the view, `cleaned_data_view` and includes the sentiment results, the review text, the customer id and the location id. It then takes the sentiment result (positive or negative) and ensures that all letters are made lower case, and extreanous characters like extra spaces or periods are removed. The resulting view will make it easier to do further analysis in later steps within this lab.

1. You can query the view with the query below, to see the rows created.

SELECT \* FROM `gemini\_demo.cleaned\_data\_view`
   ORDER BY review\_datetime

This query is designed to fetch all data from the `cleaned_data_view` view and then arrange it in ascending order based on the date and time of the reviews.

### Create a report of positive and negative review counts

1. You can use BigQuery to create a bar chart report of the counts of positive and negative reviews. Start with the query below.

SELECT sentiment, COUNT(\*) AS count
   FROM `gemini\_demo.cleaned\_data\_view`
   WHERE sentiment IN ('positive', 'negative')
   GROUP BY sentiment;

The result is counts for positive and negative reviews are displayed.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `127733f877797d5a` | Provenance: `extracted_page`

1. To create the bar chart report of these counts, click **Visualization** in the Query results section of BigQuery. BigQuery will automatically set the chart configuration, with chart type of Bar, and the sentiment column (the predicted sentiment as positive or negative) and the bar will display the count.

### Create a count of positive and negative reviews by social media source

1. You can use BigQuery to list the count of positive and negative reviews per social media source using the query below.

SELECT sentiment, social\_media\_source, COUNT(\*) AS count
   FROM `gemini\_demo.cleaned\_data\_view`
   WHERE sentiment IN ('positive') OR sentiment IN ('negative')
   GROUP BY sentiment, social\_media\_source
   ORDER BY sentiment, count;

Click **Check my progress** to verify the objective.
Prompt Gemini to analyze customer reviews for keywords and sentiment.

## Task 6. Respond to customer reviews

You can also use Gemini to respond to customer reviews. In this task you will learn how to create a marketing response using zero-shot and a customer service response using few-shot, against specific reviews in the `customer_reviews` table.

**Note:** Refer to [zero-shot vs. few-shot prompts](https://ai.google.dev/gemini-api/docs/prompting-strategies#zero-shot-vs-few-shot-prompts) within the Google AI for Developers documentation for more information.

### Marketing response

The customer with `customer_id` 5576 responded with:

The location was clean and inviting. I also like that there is a variety of seating because sometimes I want to cuddle up with my coffee and read and other times I prefer a tall chair and table so I can work on projects.

This is clearly a positive review, how can you use  to respond to this customer and incentivize them for the positive review?

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `a8dcb37847360fff` | Provenance: `extracted_page`

1. You can use  with these queries to accomplish this. In the query editor, paste the query below and run it.

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_marketing` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'You are a marketing representative. How could we incentivise this customer with this positive review? Provide a single response, and should be simple and concise, do not include emojis. Answer in JSON format with one key: marketing. Marketing should be a string.', review\_text) AS prompt
   FROM `gemini\_demo.customer\_reviews`
   WHERE customer\_id = 5576
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));

This query is designed to analyze customer reviews from the `customer_reviews` table, specifically those from customer ID 5576. When you run the query, it uses Gemini to generate marketing suggestions based on the review text and then stores the results in a new table called `customer_reviews_marketing.` This table will contain the original review data along with the generated marketing suggestions, allowing you to easily analyze and act upon them.

1. You can view the details of the `customer_reviews_marketing` table by running the SQL query below.

SELECT \* FROM `gemini\_demo.customer\_reviews\_marketing`

Notice that the `ml_generate_text_llm_result` column contains the response.

1. You can make this easier to read, and take action on the response by using the SQL query below:

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `6a4f29b010bf616a` | Provenance: `extracted_page`

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_marketing\_formatted` AS (
   SELECT
   review\_text,
   JSON\_QUERY(RTRIM(LTRIM(results.ml\_generate\_text\_llm\_result, " ```json"), "```"), "$.marketing") AS marketing,
   social\_media\_source, customer\_id, location\_id, review\_datetime
   FROM
   `gemini\_demo.customer\_reviews\_marketing` results )
2. You can view the details of the table by running the SQL query below.

SELECT \* FROM `gemini\_demo.customer\_reviews\_marketing\_formatted`

Notice the `marketing` column. An appliction can be written to take the response in the `marketing` column and attach the 10 percent off coupon file as a notifcation for the customer's account in the data beans app or an email can be generated with these to the customer as well.

### Customer service response

The customer with `customer_id` 8844 responded with:

I had a very disappointing experience at this coffee truck. The service was terrible - the staff were rude and inattentive, and we had to wait a long time for our food and drinks. The food itself was mediocre at best - the coffee was weak and the pastries were stale. The shop itself was also very cramped and noisy, making it difficult to relax and enjoy our time there. To top it all off, the prices were very high, making the whole experience even worse. I would definitely not recommend this place to anyone.

This is clearly a negative review, how can you use Gemini to respond to this customer and notify the coffee shop of their experience, in an effort to take action?

1. You can use Gemini with these queries to accomplish this. In the query editor, paste the query below and run it.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `3bba535fb7164d8d` | Provenance: `extracted_page`

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_cs\_response` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'How would you respond to this customer review? If the customer says the coffee is weak or burnt, respond stating "thank you for the review we will provide your response to the location that you did not like the coffee and it could be improved." Or if the review states the service is bad, respond to the customer stating, "the location they visited has been notified and we are taking action to improve our service at that location." From the customer reviews provide actions that the location can take to improve. The response and the actions should be simple, and to the point. Do not include any extraneous or special characters in your response. Answer in JSON format with two keys: Response, and Actions. Response should be a string. Actions should be a string.', review\_text) AS prompt
   FROM `gemini\_demo.customer\_reviews`
   WHERE customer\_id = 8844
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));

This query is designed to automate customer service responses by using Gemini to analyze customer reviews and generate appropriate responses and action plans. It's a powerful example of how Google Cloud can be used to enhance customer service and improve business operations. When the query is run, the result is the `customer_reviews_cs_response` table is created.

1. You can view the details of the table by running the SQL query below.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `d0f68cf97fa25ec2` | Provenance: `extracted_page`

SELECT \* FROM `gemini\_demo.customer\_reviews\_cs\_response`

Notice that the `ml_generate_text_llm_result` column contains the response and the actions as two keys.

1. You can make this easier to read, by using the SQL query below two separate the response and the actions into two columns in a new table called `customer_reviews_cs_response_formatted`:

CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_cs\_response\_formatted` AS (
   SELECT
   review\_text,
   JSON\_QUERY(RTRIM(LTRIM(results.ml\_generate\_text\_llm\_result, " ```json"), "```"), "$.Response") AS Response,
   JSON\_QUERY(RTRIM(LTRIM(results.ml\_generate\_text\_llm\_result, " ```json"), "```"), "$.Actions") AS Actions,
   social\_media\_source, customer\_id, location\_id, review\_datetime
   FROM
   `gemini\_demo.customer\_reviews\_cs\_response` results )
2. You can view the details of the table by running the SQL query below.

SELECT \* FROM `gemini\_demo.customer\_reviews\_cs\_response\_formatted`

Notice the response and actions fields are now created. You can build separate applications to respond to the customer, and to the location so that it can take actions to improve and the customer will be notified their feedback was received.

Click **Check my progress** to verify the objective.
Respond to customer reviews.

## Task 7. Prompt Gemini to provide keywords and summaries for each image

In this task, you will use Gemini to analyze images generating keywords and summaries.

### Analyze the images with model

1. Click the **+** to open **New SQL Query**.
2. In the query editor, paste the query below, and run it.

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `0ea792b0669aed14` | Provenance: `extracted_page`

CREATE OR REPLACE TABLE
   `gemini\_demo.review\_images\_results` AS (
   SELECT
   uri,
   ml\_generate\_text\_llm\_result
   FROM
   ML.GENERATE\_TEXT( MODEL `gemini\_demo.gemini\_flash`,
   TABLE `gemini\_demo.review\_images`,
   STRUCT( 0.2 AS temperature,
   'For each image, provide a summary of what is happening in the image and keywords from the summary. Answer in JSON format with two keys: summary, keywords. Summary should be a string, keywords should be a list.' AS PROMPT,
   TRUE AS FLATTEN\_JSON\_OUTPUT)));

Please wait. The model takes approximately 3 minutes to complete.

When the model has finished processing the image, the result is the `review_images_results` table is created.

1. In the Classic Explorer, click on the **review\_image\_results** table and review the schema and details.
2. Click the **+** to open **New SQL query**.
3. In the query editor, paste and run the query below.

SELECT \* FROM `gemini\_demo.review\_images\_results`

The result is rows for each review image are displayed with the uri (the CloudStorage location of the review image) and a JSON result including the summary and keywords the Gemini Vision model.

You can retrieve these results in a more human readable way, by using the next query.

1. Click the **+** to open **New SQL query**.
2. In the query editor, paste and run the query below.

CREATE OR REPLACE TABLE
   `gemini\_demo.review\_images\_results\_formatted` AS (
   SELECT
   uri,
   JSON\_QUERY(RTRIM(LTRIM(results.ml\_generate\_text\_llm\_result, " ```json"), "```"), "$.summary") AS summary,
   JSON\_QUERY(RTRIM(LTRIM(results.ml\_generate\_text\_llm\_result, " ```json"), "```"), "$.keywords") AS keywords
   FROM
   `gemini\_demo.review\_images\_results` results )

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `813edaa9c999122f` | Provenance: `extracted_page`

The result is the `review_images_results_formatted` table is created.

1. You can query the table with the query below, to see the rows created.

SELECT \* FROM `gemini\_demo.review\_images\_results\_formatted`

Notice how the uri column results remain the same, but the JSON is now converted to the summary and keywords columns for each row.

Click **Check my progress** to verify the objective.
Prompt Gemini to provide customer review image summaries and keywords.

## Congratulations!

You successfully created cloud resource connection in BigQuery. You also created a dataset, tables, and models to prompt Gemini to analyze sentimenet on customer reviews, with a report of positive and negative review counts. You then used zero-shot and few-shot prompts with Gemini to respond to these reviews. Finally, you used the Gemini model to analyze images and generate summaries and keywords.

### Next steps / Learn more

- [Introduction to BigQuery ML](https://cloud.google.com/bigquery/docs/bqml-introduction)
- [Scaling machine learning with BigQuery ML inference engine - Blog](https://cloud.google.com/blog/products/data-analytics/bigquery-ml-inference-engine-is-now-ga)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)

### Google Cloud training and certification

### [page] GSP1246
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648723
ID: `0d01035204ec048b` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on October 30, 2026**

**Lab Last Tested: August 18, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1249 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `cd75d6e4527876e5` | Provenance: `extracted_page`

# GSP1249

Origen: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725

#### Checkpoints

Create BigQuery Python notebook and connect to runtime

Check my progress

/ 10

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Review images, dataset, and grant IAM role to service account

Check my progress

/ 10

Create the dataset and customer reviews table in BigQuery

Check my progress

/ 30

Create the Gemini Flash model in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 20

Respond to customer reviews

Check my progress

/ 10

Create BigQuery Python notebook and connect to runtime

Check my progress

/ 10

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Review images, dataset, and grant IAM role to service account

Check my progress

/ 10

Create the dataset and customer reviews table in BigQuery

Check my progress

/ 30

Create the Gemini Flash model in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 20

Respond to customer reviews

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1249

## Overview

In this lab you learn how to extract keywords and assess customer sentiment in customer reviews using BigQuery Machine Learning with remote models (Gemini Flash).

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `a946de41ee2b9e6d` | Provenance: `extracted_page`

BigQuery is a fully managed, AI-ready data analytics platform that helps you maximize value from your data and is designed to be multi-engine, multi-format, and multi-cloud. One of its key features is BigQuery Machine Learning, which lets you create and run machine learning (ML) models by using [SQL queries or with Colab Enterprise notebooks](https://cloud.google.com/bigquery/docs/bqml-introduction).

[Gemini](https://deepmind.google/technologies/gemini/#introduction) is a family of generative AI models developed by Google DeepMind that is designed for multimodal use cases. The Gemini API gives you access to the [Gemini Flash model](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai).

At the end of this lab you will build a Python-based customer service application in a Colab Enterprise notebook within BigQuery, using the Gemini Flash model to respond to audio-based customer reviews.

## Objectives

In this lab, you learn how to:

- Create a Python notebook in BigQuery using Colab Enterprise.
- Create a Cloud Resource connection in BigQuery.
- Create the dataset and tables in BigQuery.
- Create the Gemini remote models in BigQuery.
- Prompt Gemini to analyze keywords and sentiment (positive, or negative) for text based customer reviews.
- Generate a report with a count of positive, and negative reviews.
- Respond to customer reviews at scale.
- Create an application for customer service representatives to respond to audio based customer reviews.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `a9cdbb294e520c6d` | Provenance: `extracted_page`

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `41baad978037e44c` | Provenance: `extracted_page`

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

## Task 1. Create BigQuery Python notebook and connect to runtime

In this task you create a BigQuery Python notebook and connect the notebook to the runtime.

### Create the BigQuery Python notebook

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
2. Click **Done** on the Welcome pop-up.
3. In the **Classic Explorer** pane, expand your project (qwiklabs-gcp-xx-xxxx) and select **Notebooks**.
4. Click **New notebook** and select **Empty notebook** from the drop-down menu.
5. Select  for the region.
6. Click **Select**.

You will also notice that the Python notebook is added in the notebooks section of the explorer under your project.
7. Delete all of the cells that are in the notebook by clicking the trash icon that appears when you hover over each cell.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `64427f65bc33acf9` | Provenance: `extracted_page`

Once complete, the notebook should be blank and you are ready to move on to the next step.

### Connect to the runtime

1. In the BigQuery Notebook editor , click **Connect**.
2. In the OAuth popup window, click **Open**.
3. Click on the **Qwiklabs student ID**.

Please wait. It may take up to 3 minutes to connect to the runtime.

At some point, you will see the connection status update to Connected at the bottom of your browser window.

Click **Check my progress** to verify the objective.
Create BigQuery Python notebook and connect to runtime

## Task 2. Create the cloud resource connection and grant IAM role

### Create the cloud resource connection in BigQuery

In this task you create a [Cloud resource connection](https://cloud.google.com/bigquery/docs/create-cloud-resource-connection) in BigQuery, so you can work with Gemini Flash model. You will also grant the cloud resource connection's service account IAM permissions, through a role, to enable it access the Agent Platform services.

You will use the Python SDK and the Google Cloud CLI to create the resource connection. But first you need to import Python libraries and set the project\_id and region variables.

1. In the BigQuery notebook editor, click **+ Code** to create a new code cell. Add the following code:

# Import Python libraries
   from google import genai
   from google.genai import types
   from google.cloud import bigquery
   from google.cloud import storage
   import json
   import io
   import matplotlib.pyplot as plt
   from IPython.display import HTML, display
   from IPython.display import Audio
   from pprint import pprint

This code will import the Python libraries.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `0700dfe1695fcbb1` | Provenance: `extracted_page`

2. Run this cell. The libraries are now loaded and ready to be used.
3. Create a new code cell by clicking **+ Code** and add the code below:

import os
   PROJECT\_ID = "{{{project\_0.project\_id | PROJECT\_ID}}}"
   LOCATION = os.environ.get("GOOGLE\_CLOUD\_REGION", "global")

**Note:** PROJECT\_ID and LOCATION are saved here as Python variables not SQL variables, therefore you can only refer to them in cells using Python code, not SQL code.
4. Run this cell. The variables for PROJECT\_ID and LOCATION are set.
5. Create a new code cell by clicking **+ Code** and add the code below:

# Create the resource connection
   !bq mk --connection \
   --connection\_type=CLOUD\_RESOURCE \
   --location=US \
   gemini\_conn

This code will use the Google Cloud CLI command `bq mk --connection` to create the resource connection.

6. Run this cell. The resource connection is now created.
7. Click the **view actions** button next to your project id in the Classic Explorer.
8. Choose **Refresh contents**.
9. Expand **Connections** under project . Notice `us.gemini_conn` is now listed as an external connection.
10. Click **us.gemini\_conn**.
11. In the Connection info pane, **copy the service account ID** to a text file for use in the next task.

### Grant Agent Platform User role to the connection's service account

1. In the console, on the **Navigation menu**, click **IAM & Admin** > **IAM**.
2. Click **Grant Access**.
3. In the **New principals** field, enter the service account ID that you copied earlier.
4. In the Select a role field, enter **Agent Platform**, and then select **Agent Platform User** role.
5. Click **Save**.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `1c3ec4ea4aa8f0d3` | Provenance: `extracted_page`

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

The result is the service account now includes the Agent Platform User role.

Click **Check my progress** to verify the objective.
Create the cloud resource connection and grant IAM role

## Task 3. Review audio files, dataset, and grant IAM role to service account

In this task, you review the dataset and the audio files, then you grant IAM permissions to the cloud resource connection's service account.

### Review the audio files, image files, and customer reviews dataset on Cloud Storage

Before you dive into this task to grant permissions to the resource connection service account, review the dataset and the image files.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Storage > Buckets**.
2. Click on the  Cloud Storage bucket.
3. The bucket contains the `gsp1249` folder, open the folder. You will see four items in it:

- The `audio` folder contains all audio files you will analyze. Feel free to access the audio folder and review the audio files.
   - The `customer_reviews.csv` file is the dataset that contains the text based customer reviews.
   - The `images` folder contains an image file you will use later in this lab. Feel free to access this folder and view the image file contained within it.
   - `notebook.ipynb`, this is a copy of the notebook you are creating in this lab. Feel free to review it as needed.
   **Note:** You can use the Authenticated URL to download and review each item.

### Grant IAM Storage Object Admin role to the connection's service account

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `a52bb7ff92040122` | Provenance: `extracted_page`

Granting IAM permissions to the resource connection's service account before you start working in BigQuery will ensure you do not encounter access denied errors when running queries.

1. Return to the root of the bucket.
2. Click **Permissions** tab.
3. Click **Grant access**.
4. In the **New principals** field, enter the service account ID you copied earlier.
5. In the Select a role field, enter **Storage Object Admin**, and select role.
6. Click **Save**.

The result is the service account now includes the Storage Object Admin role.

Click **Check my progress** to verify the objective.
Review images, dataset, and grant IAM role to service account

## Task 4. Create the dataset, and customer reviews table in BigQuery

In this task, you create a dataset for the project, the table for customer reviews.

### Create the dataset

For the dataset you will use the following properties:

| Field | Value |
| --- | --- |
| Dataset ID | **gemini\_demo** |
| Location type | select **Multi-region** |
| Multi-region | select **US** |

1. Return to the Python notebook in BigQuery.
2. Create a new code cell by clicking **+ Code** and add the code below:

# Create the dataset
   %%bigquery
   CREATE SCHEMA IF NOT EXISTS {{{project\_0.project\_id | PROJECT ID | disablehighlight}}}.gemini\_demo
   OPTIONS(location="US");

Notice the code starts with `%%bigquery`, this tells Python that the code immediately following this statement will be SQL code.

3. Run this cell.
4. Click the **view actions** button next to your project id in the Classic Explorer.
5. Choose **Refresh contents**.

The result is the SQL code will create the `gemini_demo` dataset in your project residing in the US region listed underneath your project in the BigQuery Explorer.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `cdf45bc6fb1d7a3d` | Provenance: `extracted_page`

### Create the customer reviews table with sample data

To create the customer reviews table you will use a SQL query.

1. Create a new code cell by clicking **+ Code** and add the code below:

# Create the customer reviews table
   %%bigquery
   LOAD DATA OVERWRITE gemini\_demo.customer\_reviews
   (customer\_review\_id INT64, customer\_id INT64, location\_id INT64, review\_datetime DATETIME, review\_text STRING, social\_media\_source STRING, social\_media\_handle STRING)
   FROM FILES (
   format = 'CSV',
   uris = ['gs://{{{project\_0.project\_id | PROJECT ID | disablehighlight}}}-bucket/gsp1249/customer\_reviews.csv']);
2. Run this cell.

The result is the `customer_reviews` table is created with sample customer review data, including the `customer_review_id`, `customer_id`, `location_id`, `review_datetime`, `review_text`, `social_media_source`, and `social_media_handle` for each review in the dataset.
3. Click the **view actions** button next to your project id in the Classic Explorer.
4. Choose **Refresh contents**.
5. In the **Classic Explorer**, navigate to the **gemini\_demo** dataset and click on the **customer\_reviews** table to review the schema and details.
6. Query the table to review records by creating a new code cell with the code below.

# Create the customer reviews table
   %%bigquery
   SELECT \* FROM `gemini\_demo.customer\_reviews`
   ORDER BY review\_datetime
7. Run this cell.

The result is the records are displayed from the table with all columns included.

Click **Check my progress** to verify the objective.
Create the dataset and customer reviews table in BigQuery

## Task 5. Create the Gemini Flash model in BigQuery

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `a80d86e1a6085b88` | Provenance: `extracted_page`

Now that the tables are created, you can begin to work with them. In this task, you create the Gemini Flash model in BigQuery.

1. Return to the Python notebook.
2. Create a new code cell by clicking **+ Code** and add the code below:

# Create the customer reviews table
   %%bigquery
   CREATE OR REPLACE MODEL `gemini\_demo.gemini\_flash`
   REMOTE WITH CONNECTION `us.gemini\_conn`
   OPTIONS (endpoint = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id | disablehighlight}}}')
3. Run this cell.

The result is the `gemini_flash` model is created and you see it added to the `gemini_demo` dataset, in the models section.
4. Click the **view actions** button next to your project id in the Classic Explorer.
5. Choose **Refresh contents**.
6. In the **Classic Explorer**, navigate to the **gemini\_demo** dataset and click on the **gemini\_flash** model and review the details and schema.

Click **Check my progress** to verify the objective.
Create the Gemini Flash model in BigQuery

## Task 6. Prompt Gemini to analyze customer reviews for keywords and sentiment

In this task, you will use Gemini Flash model to analyze each customer review for sentiment, either positive or negative.

### Analyze the customer reviews for positive and negative sentiment

1. Create a new code cell by clicking **+ Code** and add the code below:

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `210ac9dc3cf63c35` | Provenance: `extracted_page`

# Create the sentiment analysis table
   %%bigquery
   CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_analysis` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'Classify the sentiment of the following text as positive or negative.',
   review\_text, "In your response don't include the sentiment explanation. Remove all extraneous information from your response, it should be a boolean response either positive or negative.") AS prompt
   FROM `gemini\_demo.customer\_reviews`
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));
2. Run this cell.

This query takes customer reviews from the `customer_reviews` table, constructs the prompt, and then uses these with the `gemini_flash` model to classify the sentiment of each review. The results are then stored in a new table `customer_reviews_analysis` so that you may use it later for further analysis.

Please wait. The model takes approximately 30 seconds to process the customer review records.

When the model is finished, the result is the `customer_reviews_analysis` table is created.
3. Click the **view actions** button next to your project id in the Classic Explorer.
4. Choose **Refresh contents**.
5. In the **Classic Explorer**, click on the **customer\_reviews\_analysis** table and review the schema and details.
6. Create a new code cell by clicking **+ Code** and add the code below:

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `b0647ffc3a799622` | Provenance: `extracted_page`

# Pull the first 50 records from the customer\_reviews\_analysis table
   %%bigquery
   SELECT \* FROM `gemini\_demo.customer\_reviews\_analysis`
   ORDER BY review\_datetime
7. Run this cell.

The result is rows with the `ml_generate_text_llm_result` column (containing the sentiment analysis), the customer review text, customer id and location id.

Take a look at some of the records. You may notice some of the results for positive and negative may not be formatted correctly, with extraneous characters like periods, or extra space. You can sanitize the records by using the view below.

### Create a view to sanitize the records

1. Create a new code cell by clicking **+ Code** and add the code below:

# Sanitize the records within a new view
   %%bigquery
   CREATE OR REPLACE VIEW gemini\_demo.cleaned\_data\_view AS
   SELECT REPLACE(REPLACE(LOWER(ml\_generate\_text\_llm\_result), '.', ''), ' ', '') AS sentiment,
   REGEXP\_REPLACE(
   REGEXP\_REPLACE(
   REGEXP\_REPLACE(social\_media\_source, r'Google(\+|\sReviews|\sLocal|\sMy\sBusiness|\sreviews|\sMaps)?', 'Google'),
   'YELP', 'Yelp'
   ),
   r'SocialMedia1?', 'Social Media'
   ) AS social\_media\_source,
   review\_text, customer\_id, location\_id, review\_datetime
   FROM `gemini\_demo.customer\_reviews\_analysis`;
2. Run this cell.

The code creates the view, `cleaned_data_view` and includes the sentiment results, the review text, the customer id and the location id. It then takes the sentiment result (positive or negative) and ensures that all letters are made lower case, and extraneous character like extra spaces or periods are removed. The resulting view will make it easier to do further analysis in later steps within this lab.
3. Create a new code cell by clicking **+ Code** and add the code below:

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `eb993c7c2e2bc54c` | Provenance: `extracted_page`

# Pull the first 50 records from the cleaned\_data\_view view
   %%bigquery
   SELECT \* FROM `gemini\_demo.cleaned\_data\_view`
   ORDER BY review\_datetime
4. Run this cell.

Notice that the `sentiment` column now has clean values for positive and negative reviews. You will be able to use this view in later steps to build a report.

### Create a report of positive and negative review counts

You can use Python and the Matplotlib library to create a bar chart report of the counts of positive and negative reviews.

1. Create new code cell to use the BigQuery client to query the cleaned\_data\_view for positive and negative reviews, and group the reviews by sentiment, storing the results in a dataframe.

# Task 6.5 - Create the BigQuery client, and query the cleaned data view for positive and negative reviews, store the results in a dataframe and then show the first 10 records
   client = bigquery.Client()
   query = "SELECT sentiment, COUNT(\*) AS count FROM `gemini\_demo.cleaned\_data\_view` WHERE sentiment like 'negative%' OR sentiment like 'positive%' GROUP BY sentiment;"
   query\_job = client.query(query)
   results = query\_job.result().to\_dataframe()
   results.head(10)
2. Run this cell.

The result of running the cell is a table output with total counts of positive and negative reviews.
3. Create a new cell to define variables for the report.

# Define variable for the report.
   sentiment = results["sentiment"].tolist()
   count = results["count"].tolist()
4. Run this cell. There is no output.
5. Create a new cell to build the report.

# Task 6.7 - Build the report.
   plt.bar(sentiment, count, color='skyblue')
   plt.xlabel("Sentiment")
   plt.ylabel("Total Count")
   plt.title("Bar Chart from BigQuery Data")
   plt.show()
6. Run this cell.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `1931d4785d3f20c4` | Provenance: `extracted_page`

The result is a bar chart with the counts of positive and negative reviews.
7. Alternatively you can build a simple, color-coded report of the counts of negative and positive sentiment using the code below:

# Create an HTML table for the counts of negative and positive sentiment and color codes the results.
   html\_counts = f"""

| Negative | Positive |
   | --- | --- |
   | {count[0]} | {count[1]} |

"""
   # Display the HTML tables
   display(HTML(html\_counts))

Click **Check my progress** to verify the objective.
Prompt Gemini to analyze customer reviews for keywords and sentiment

## Task 7. Respond to customer reviews

Data beans wants to experiment with customer reviews using images and audio recordings. In this section of this notebook you will use CloudStorage, BigQuery, Gemini Flash, and Python to perform sentiment analysis on customer reviews provided to data beans as images and audio files. And from the resulting analysis you will generate customer service responses to be sent back to the customer thanking them for their review and actions the coffee house can take based upon the review.

You will do this both at scale and then later with one image and audio file, so that you may learn how to create a Proof of Concept application for customer service representatives. This enables a "human-in-the-loop" strategy for the customer feedback process, where customer service representatives can take action with both the customer and individual coffee houses.

### Processing audio files at scale with JSON responses

1. Create a new cell to conduct sentiment analysis on audio files and respond to the customer.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `4753f4f88bc75578` | Provenance: `extracted_page`

# Conduct sentiment analysis on audio files and respond to the customer.
   client = genai.Client(vertexai=True, project="{{{project\_0.project\_id | Project ID | disablehighlight }}}", location="{{{project\_0.default\_region | Region | disablehighlight}}}")
   model\_id = "{{{project\_0.startup\_script.gemini\_flash\_model\_id |model\_id | disablehighlight}}}"
   prompt = """
   Please provide a transcript for the audio.
   Then provide a summary for the audio.
   Then identify the keywords in the transcript.
   Be concise and short.
   Do not make up any information that is not part of the audio and do not be verbose.
   Then determine the sentiment of the audio: positive, neutral or negative.
   Also, you are a customer service representative.
   How would you respond to this customer review?
   From the customer reviews provide actions that the location can take to improve. The response and the actions should be simple, and to the point. Do not include any extraneous characters in your response.
   Answer in JSON format with five keys: transcript, summary, keywords, sentiment, response and actions. Transcript should be a string, summary should be a sting, keywords should be a list, sentiment should be a string, customer response should be a string and actions should be string.
   """
   bucket\_name = "{{{project\_0.project\_id | PROJECT ID | disablehighlight}}}-bucket"
   folder\_name = 'gsp1249/audio' # Include the trailing '/'
   def list\_mp3\_files(bucket\_name, folder\_name):
   storage\_client = storage.Client()
   bucket = storage\_client.bucket(bucket\_name)
   print('Accessing ', bucket, ' with ', storage\_client)
   blobs = bucket.list\_blobs(prefix=folder\_name)
   mp3\_files = []
   for blob in blobs:
   if blob.name.endswith('.mp3'):

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `7954952262336617` | Provenance: `extracted_page`

mp3\_files.append(blob.name)
   return mp3\_files
   file\_names = list\_mp3\_files(bucket\_name, folder\_name)
   if file\_names:
   print("MP3 files found:")
   print(file\_names)
   for file\_name in file\_names:
   audio\_file\_uri = f"gs://{bucket\_name}/{file\_name}"
   print('Processing file at ', audio\_file\_uri)
   audio\_file = types.Part.from\_uri(file\_uri=audio\_file\_uri, mime\_type="audio/mpeg")
   contents = [audio\_file, prompt]
   response = client.models.generate\_content(model=model\_id, contents=contents)
   print(response.text)
   else:
   print("No MP3 files found in the specified folder.")

A few key points about this cell:

- The first line initializes Agent Platform with your project ID and region, you will need to populate these values.
- The next line creates a model in BigQuery named model, based upon the Gemini Flash model.
- You then define a prompt to be used by the Gemini Flash model. The prompt effectively converts the audio file to text, then analyzes the sentiment of the text, and once the analysis is complete, creates a customer response for each file.
- You need to set your bucket as the bucket\_name string variable. Note: folder\_name is used as well for gsp1249/audio subfolder. Don't change this.
- A function called list\_mp3\_files is created identify all mp3 files within the bucket.
  Then these files are processed by the Gemini Flash model within the if statement.

2. Run this cell.

The result is all 5 of the audio files are analysed and the output of the analysis is provided as a JSON response. The JSON response could be parsed accordingly and routed to the appropriate applications to respond to the customer or the location with actions for improvement.

### Creating an application for customer service representatives

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `56c4dd2199cadf59` | Provenance: `extracted_page`

In this section of the lab, you will learn how to create a customer service application based upon a negative review analysis. You will:

- Use the same prompt in the previous cell to analyze a single negative review.
- Generate the transcript from the negative review audio file, create the JSON object from the model output with the appropriate formatting, and save specific parts of the JSON object as Python variables, so that you can use these with HTML as part of your application.
- Generate the HTML table, load the image the customer uploaded for the review and load the audio file in the player.
- Display the HTML table, with the image and the player for the audio file.

1. Create a new cell, and enter the following code, so that you can Generate the transcript for the negative review audio file, create the JSON object, and associated variables.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `ce721dcde4ed2447` | Provenance: `extracted_page`

# Generate the transcript for the negative review audio file, create the JSON object, and associated variables
   audio\_file\_uri = f"gs://{bucket\_name}/{folder\_name}/data-beans\_review\_7061.mp3"
   print(audio\_file\_uri)
   audio\_file = types.Part.from\_uri(file\_uri=audio\_file\_uri, mime\_type="audio/mpeg")
   contents = [audio\_file, prompt]
   response = client.models.generate\_content(model=model\_id, contents=contents)
   print('Generating Transcript...')
   #print(response.text)
   results = response.text
   # print("your results are", results, type(results))
   print('Transcript created...')
   print('Transcript ready for analysis...')
   json\_data = results.replace('```json', '')
   json\_data = json\_data.replace('```', '')
   jason\_data = '"""' + results + '"""'
   # print(json\_data, type(json\_data))
   data = json.loads(json\_data)
   # print(data)
   transcript = data["transcript"]
   summary = data["summary"]
   sentiment = data["sentiment"]
   keywords = data["keywords"]
   response = data["response"]
   actions = data["actions"]

A few key points about this cell:

- The code in the cell will select a specific audio file from Cloud Storage (data-beans\_review\_7061.mp3).
- It then sends the file to prompt in the previous cell labeled Task 7.1 to be processed by the Gemini Flash model.
- The model's response is extracted to JSON format.
- Then the JSON data is parsed, and stores Python variables for the transcript, summary, sentiment, keywords, customer response, and actions.

2. Run the cell.

The output is minimal, just the uri of the audio file processed and processing messages.
3. Create an HTML based table from the selected values and load the audio file containing the negative review into the player.

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `386932758a5c51c5` | Provenance: `extracted_page`

# Create an HTML table (including the image) from the selected values.
   html\_string = f"""

| customer\_id: 7061 - @coffee\_lover789 |  |
   | --- | --- |

|  |  |
   | --- | --- |
   | {transcript} | {sentiment} feedback |
   |
   |  | |  | | --- | | {keywords[0]} | | {keywords[1]} | | {keywords[2]} | | {keywords[3]} | |
   | **Customer summary:**{summary} |
   | **Recommended actions:**{actions} |
   | **Suggested Response:**{response} |

"""
   print('The table has been created.')

A few key points about this cell:

- The code in the cell will construct an HTML table string.
- Then insert the values for the transcript, sentiment, keywords, image, summary, actions, and response into the table cells.
- The code will also apply styling to the table elements.
- When the cell is run, the output of the cell will indicate when the table has been created.

4. Look for the `<td style="padding:10px;">` tag with the `{summary}` output included. Add new line of code before this tag.
5. Paste `<td rowspan="3" style="padding: 10px;"><img src="<authenticated url here>" alt="Customer Image" style="max-width: 300px;"></td>` into this new line of code.
6. Find the Authenticated URL for the image\_7061.png file. Go to Cloud Storage, select the only bucket you have there, the images folder, and then click on the image.
7. On the resulting page, copy the Authenticated URL for the image.
8. Return to the Python notebook in BigQuery. Replace the `<authenticated url here>` with the actual Authenticated URL in the code you just pasted.
9. Run the cell.

Again the output is minimal. Just some processing messages, indicating each step completes.
10. Create a new cell to download the audio file and load it into the player, using the code below:

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `8962e17faa0138ff` | Provenance: `extracted_page`

# Download the audio file from Google Cloud Storage and load into the player
storage\_client = storage.Client()
bucket = storage\_client.bucket(bucket\_name)
blob = bucket.blob(f"{folder\_name}/data-beans\_review\_7061.mp3")
audio\_bytes = io.BytesIO(blob.download\_as\_bytes())
# Assuming a sample rate of 44100 Hz (common for MP3 files)
sample\_rate = 44100
print('The audio file is loaded in the player.')

A few key points about this cell:

- The code in the cell accesses the Cloud Storage bucket and retrieves the specific audio file (data-beans\_review\_7061.mp3).
- Then it downloads the file as a byte stream and determines the sample rate of the file, so that it may be played in a player directly in the notebook.
- When the cell is run, the output of the cell is a message stating the audio file is loaded into the player and ready for playback.

11. Run the cell.
12. Create a new cell and enter the code below:

# Task 7.5 - Build the mockup as output to the cell.
print('Analysis complete. Review the results below.')
display(HTML(html\_string))
display(Audio(audio\_bytes.read(), rate=sample\_rate, autoplay=True))

13. Run the cell.

This cell is where the magic happens. The display method is used to display the HTML and the Audio file loaded into the player. Review the output of the cell. It should look identical to the image below:

Click **Check my progress** to verify the objective.
Respond to customer reviews

## Congratulations!

### [page] GSP1249
Source: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725
ID: `3c58ec1996168a60` | Provenance: `extracted_page`

You successfully created cloud resource connection in BigQuery. You also created a dataset, tables, and models to prompt Gemini to analyze sentiment and keywords on customer reviews. Finally, you used Gemini to analyze audio-based customer reviews to generate summaries and keywords to respond to customer reviews within a customer service application.

### Next steps / learn more

- [Introduction to BigQuery ML](https://cloud.google.com/bigquery/docs/bqml-introduction)
- [Scaling machine learning with BigQuery ML inference engine - Blog](https://cloud.google.com/blog/products/data-analytics/bigquery-ml-inference-engine-is-now-ga)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on October 30, 2026**

**Lab Last Tested August 18, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1257 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `00a9ab77f1f1d855` | Provenance: `extracted_page`

# GSP1257

Origen: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709

#### Checkpoints

Generate Data Insights on the order item table

Check my progress

/ 30

Use Table Explorer to review details of the location table

Check my progress

/ 30

Query the order item table without code

Check my progress

/ 40

Generate Data Insights on the order item table

Check my progress

/ 30

Use Table Explorer to review details of the location table

Check my progress

/ 30

Query the order item table without code

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1257

## Overview

Imagine you're a detective trying to solve a mystery, but instead of clues, you have multiple, massive spreadsheets of data.

You are a new data analyst for Data Beans, a company specializing in data collection, analytics, and insights for mobile coffee truck companies throughout your country. It is your first week at the company, and you have been tasked with exploring the company's data related to the coffee trucks, menu, and orders. Your onboarding buddy recommends that you use BigQuery with the table explorer and data insight features to learn about the data and gain insights from it. These features will help you to get started with exploring the company's data and gain insights from it without having to write SQL queries from scratch.

## Objectives

In this lab, you learn how to:

- Generate data insights on the order item table.
- Use the table explorer with the location table and generate basic queries.
- Query the order item table without SQL code.

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `b5a88735b4495f72` | Provenance: `extracted_page`

Once you complete these objectives, you will also review the menu and order tables using either of these features as an open activity.

Finally, you will have time to reflect on what you have learned in this lab and consider how you could apply the table explorer and data insights features to your own use cases by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1257/gsp1257_Lab_Journal.pdf).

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

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `14b6730bb48634b8` | Provenance: `extracted_page`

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

## Task 1. Generate data insights on the order item table

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `409650aff8a668f5` | Provenance: `extracted_page`

In this task, you will enable data insights on the `order_item` table within the `coffee_on_wheels` dataset.

[Data insights](https://cloud.google.com/bigquery/docs/data-insights) is a tool for anyone who wants to explore their data and gain insights without writing complex SQL queries.

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery** > **Studio**.
2. Click **Done** on the welcome pop-up.
3. In the **Classic explorer** panel, expand the  project. You see the `coffee_on_wheels` dataset at the bottom of the list.
4. Expand the **coffee\_on\_wheels** dataset. You see the `order_item` table.
5. Click the **order\_item** table. You see the `order_item` schema displayed. Review the details of the schema.
6. Click the **Insights** tab. You see a message stating "Insights have not yet been generated." This is normal, because the insights have never been generated in your lab environment.
7. Click the **Generate without publishing** button.
8. From the Region dropdown select  region and click **Generate**. Gemini will now generate insights for the `order_item` table.

**Note:** It will take a few minutes to generate insights for the table, this is normal. Wait until the insights are generated to check completion of this task. You will return to insights for the `order_item` table later.

Click **Check my progress** to verify the objective.
Generate data insights on the order item table.

## Task 2. Use table explorer to review details of the location table

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `10fa32b273b0b294` | Provenance: `extracted_page`

While you are waiting for the insights to be generated, you will use the [Reference panel](https://cloud.google.com/bigquery/docs/running-queries#use-reference-panel) in BigQuery Studio to review the `location` table included with the `coffee_on_wheels` dataset. You will also build a basic query with the Reference panel to find all fields associated with Coffee Cart Connection, Empire Espresso Explorer, and Street Sips trucks.

**Note:** The Reference panel replaces the former **Table explorer** tab, which has been deprecated. If you have used Table explorer previously, you will find that schema browsing and click-to-build query construction now happen next to the query editor instead of on a separate tab of the table details page.

### Access the table explorer

1. In the **Classic explorer** panel, click the **location** table. You see the `location` table schema displayed. Review the details of the schema, including the field names and data types.
2. At the top of BigQuery Studio, click **+** (add) > **SQL query** to open an empty query editor tab.
3. In the query editor, click **Reference** to open the **Reference** panel beside the editor.
4. In the **Reference** panel, use the search bar to browse for the `recent` to find it. Click the **location** table.

The **Reference** panel displays context-aware details for the table, including its fields and their data types, without you having to leave the query editor.

**Note:** The Reference panel works with tables, views, materialized views, and table snapshots. You can preview schema details in the panel, or open a resource in a new tab for a fuller view.

### Insert a query snippet and build a basic query

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `b71eeafee7a4a2a5` | Provenance: `extracted_page`

1. In the **Reference** panel, next to the **location** table, click the **three vertical dots**, and then click **Insert query snippet**.

BigQuery inserts a starter `SELECT` statement for the `location` table into the query editor. This is the same starting point the deprecated Table explorer used to generate for you:

SELECT
   \*
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.location`;
2. Now replace the `*` with an explicit list of fields. Select the `*` character in the editor, delete it, and then, with your cursor on that line, click each of the following field names in the **Reference** panel to insert them into the query:

- `city_id`
   - `company_id`
   - `location_id`
   - `location_name`
   - `location_type`

Separate each inserted field name with a comma.

**Note:** Clicking a field name in the Reference panel inserts it at your cursor position in the query editor. This lets you build the `SELECT` list without typing field names or worrying about typos.
3. Add a `WHERE` clause so that the query returns only the three trucks you are interested in. Your finished query should look like this:

SELECT
   `city\_id`,
   `company\_id`,
   `location\_id`,
   `location\_name`,
   `location\_type`
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.location`
   WHERE
   (`location\_name` IN ('Coffee Cart Connection',
   'Empire Espresso Explorer',
   'Street Sips'));

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `8781a412cf0f1357` | Provenance: `extracted_page`

**Note:** In the upper-right corner of the query editor, the query validator indicates that "This query will process 5.7 KB when run." This tells you how much data the query will process before you run it.
4. Click **Run**. The result is 3 rows with the `city_id`, `company_id`, `location_id`, `location_name`, and `location_type` of each of these trucks.

Congratulations! You have just built your first query with the Reference panel, without writing the table reference or field names by hand.

In summary, the Reference panel is a tool for getting started with data exploration in BigQuery, especially if you are new to SQL or want a quick way to understand your data while you write a query.

Here are some key things to remember about the Reference panel:

- It sits alongside the query editor, so you can browse a schema and write a query at the same time.
- It is context-aware, and shows recent and starred tables and views. You can also search for a resource by name.
- It supports tables, views, materialized views, and table snapshots. You can preview schema details or open a resource in a new tab.
- It speeds up query writing by inserting query snippets and field names directly into the editor, but you still write clauses such as `WHERE`, `GROUP BY`, and joins yourself.
- Unlike the deprecated Table explorer, it is not limited to one table at a time and does not display distinct-value cards for each field. If you want to see the most common values in a field, run a query such as `SELECT location_name, COUNT(*) FROM ... GROUP BY location_name ORDER BY 2 DESC`.

### Time to reflect

1. Considering your data and use cases for BigQuery, how would you use the table explorer feature?

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `f1659ef72780ca9f` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Use table explorer to review details of the location table.

## Task 3. Query the order item table without code

The insights you generated in an earlier task are now ready. In this task, you will use a prompt generated from these insights to query the `order_item` table without using code.

### Select an insight and run the query associated with it

1. In the **Classic explorer** panel, click the **order\_item** table. Review the schema with the associated fields.
2. Click **Insights**. Remember: earlier, you generated the insights, and you should see these insights listed at this point.

**Note:** Each insight is in the form of a question starting with who, what, when, where, and how, or with an action verb, like calculate, identify, or find.
3. Review the list of insights, and search for an insight similar to the one below:

What is the total revenue generated from each menu item?

**Note:** This insight may be generated using phrasing like "This query calculates the total revenue generated by each menu item."

**Note:** The insights are generated by Gemini and, because of this, you may not have an insight identical to the one above. This is because Gemini predicts insights based on the data in the dataset and the trained model. So, with this said, search for something similar that has the total revenue for each menu item in the `order_item` table. **Feel free to re-generate insights as needed by using the GENERATE INSIGHTS button if you want to work with this example prompt**.
4. Once you find a similar insight, expand the insight to reveal the underlying SQL code for it. You should see a query similar to the one below:

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `74451c8cd5ea2a70` | Provenance: `extracted_page`

SELECT menu\_id, SUM(item\_total) AS total\_revenue FROM `coffee\_on\_wheels.order\_item` GROUP BY menu\_id;
5. Click **Copy to query**. A new tab opens in BigQuery Studio. It is called "Untitled Query" with the question (the prompt that generated the query) and the query included.
6. Click **Run**. The query will run, and you will see the result. Notice that the results include two fields: the menu ID and the total revenue generated for each menu item. This is helpful, but we don't quickly know which item has the most revenue, and the total revenue field includes extraneous decimal places. You can fix that again without SQL code.

### Transform the query without code to include only two decimal places

1. Select the query.
2. To the immediate left of the SELECT statement, click , and then click **Transform**. You see a dialog with an empty text field and a **Generate** button. Here, you can transform the query based on natural language.
3. Enter the prompt below:

Display total\_revenue rounded to 2 decimal points.
4. Click **Generate**. You will see the original query with red background text and the modified query with green background text.
5. If you agree with the newly suggested query, click **Insert**. The query is inserted back into the Untitled Query tab and should look like this:

-- What is the total revenue generated by each menu item?
   -- Display total\_revenue as 2 decimal points.
   SELECT
   menu\_id,
   ROUND(SUM(item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY 1;
6. Click **RUN**. Notice that the `total_revenue` field is now formatted where results only have two decimal places.

### Transform the query to order results in descending order

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `463af87774d9b5e7` | Provenance: `extracted_page`

1. Select the query.
2. To the immediate left of the SELECT statement, click  and then click **Transform**.
3. Enter the prompt below:

Order the total\_revenue field in descending order.
4. Click **Generate**. You will see the original query with red background text, and the modified query with green background text.
5. If you agree with the newly suggested query, click **Insert**. The query is inserted back into the Untitled Query tab and should look similar to:

-- What is the total revenue generated from each menu item?
   -- Display total\_revenue as 2 decimal points.
   -- Order the total\_revenue field in descending order.
   SELECT
   menu\_id,
   ROUND(SUM(item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY menu\_id
   ORDER BY
   total\_revenue DESC;
6. Click **Run**. Notice that the total\_revenue field is now in descending order, with the menu items with the most total revenue displayed first.

Congratulations! You have successfully used data insights to select an insight and transform it without using SQL code.

In summary, BigQuery data insights is a tool for anyone who wants to explore their data and gain insights without writing complex SQL queries.

Here are some key things to remember about BigQuery insights:

- It's a helpful tool for exploring and understanding your data, especially if you're new to SQL or want to get started with data analysis.
- It uses Gemini to generate queries based on your data's metadata, making it easier to find relevant insights.
- It's a feature that can help you unlock your data's potential.

### Time to reflect

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `1e7578cdd3e3ab36` | Provenance: `extracted_page`

1. Which insights did you find most useful with the `order_item` table?
2. Considering your data and use cases for BigQuery, how would you use the data insights feature?

Click **Check my progress** to verify the objective.
Query the order item table without code.

## Task 4. Review the menu and order tables

In this task, you explore the remaining menu and order tables in the coffee\_on\_wheels dataset and answer the questions below using your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1257/gsp1257_Lab_Journal.pdf). Now that you have learned about the data insights and table explorer tools, we suggest you use them to answer these questions, or even write your own queries if you choose to do so. However, be mindful of the remaining time left for this lab. Once the clock gets to 5 minutes left, we suggest you confirm you have completed all progress checks to get credit for completing the lab.

1. Find the top three items with the highest average prices for each size.

- Which table or tables would contain this?
   - Which tool would help you answer this question?
2. Find all orders from location\_id 37.

- Which table or tables would contain this information?
   - How many orders are there from this location?
   - Which tool would you use to find all the orders?
3. For your use cases, which tool, table explorer or data insights, would help you the most? Why?

Once you have answered the questions, feel free to review the [Lab Journal Solutions](https://storage.mtls.cloud.google.com/spls/gsp1257/gsp1257_Lab_Journal_solutions.pdf).

## Congratulations!

### [page] GSP1257
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608709
ID: `41700c9ae11213a0` | Provenance: `extracted_page`

In this lab, you learned how to generate data insights, and use these insights to query the coffee\_on\_wheels dataset without code. You also learned how to use the table explorer to explore the location table and generate basic queries without code. Finally, you considered how to apply these features to your own data and use cases with BigQuery.

### Next steps / learn more

Consider taking what you have learned in this lab and your journal responses and share them with your team. You can learn more with the links below:

- [Data Insights](https://cloud.google.com/bigquery/docs/data-insights)
- [Table Explorer](https://cloud.google.com/bigquery/docs/table-explorer)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on October 09, 2026**

**Lab last tested on October 09, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1258 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `29d67bfe9462b336` | Provenance: `extracted_page`

# GSP1258

Origen: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711

#### Checkpoints

Retrieve Top 3 Highest and Lowest Revenue Menu IDs

Check my progress

/ 25

Join Tables to Retrieve Menu Item Names

Check my progress

/ 25

Format the total revenue column to two decimal places

Check my progress

/ 25

Fix the error and retrieve the top 10 small menu items

Check my progress

/ 25

Retrieve Top 3 Highest and Lowest Revenue Menu IDs

Check my progress

/ 25

Join Tables to Retrieve Menu Item Names

Check my progress

/ 25

Format the total revenue column to two decimal places

Check my progress

/ 25

Fix the error and retrieve the top 10 small menu items

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1258

## Overview

Imagine you are a data analyst and have been with Data Beans for a few months. You have worked on a few successful projects with your teammates and have been assigned your first solo project. You are starting to create more complex queries with little help, but you have been asked to write more complex queries to retrieve deeper insights. Everyone on the team is helpful, but you need to start showing that you are more self-sufficient in your work.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `b99e8a5d91279357` | Provenance: `extracted_page`

You have read that BigQuery SQL code generation, explanation, and transformation may help you to write more complex queries using natural language. And, if you get stuck with writing a new query, you have also learned you could use Gemini to help review and debug your code. It could even help you with suggestions to resolve issues. Using these features will help you to be more independent in your work and, perhaps, even more efficient. However, you are not sure how to get started.

## Objectives

In this lab, you learn how to:

- Generate a SQL query using a natural language prompt.
- Use the code explanation feature of BigQuery.
- Modify SQL code with the transform feature of BigQuery.
- Prompt Gemini to review and debug SQL code in BigQuery.
- Ask Gemini for suggestions to fix a SQL code issue.

Finally, you will have time to reflect on what you have learned in this lab and consider how you could apply the code generation, explanation, transformation, and suggestions with your data, use cases, and workflows by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1258/gsp1258_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `fe538d7217ebd498` | Provenance: `extracted_page`

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `d2c4f54c40cad69d` | Provenance: `extracted_page`

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Review menu and order\_item tables

In this task, you review the menu and order\_item table schemas.

**Important:** If you don't review the schema for these tables, you will not be able to successfully complete other tasks in this lab.

### Review the menu table schema

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
2. Click **DONE** on the Welcome dialog.
3. In the **Classic explorer** panel, expand the  project. You see the `coffee_on_wheels` dataset at the bottom of the list.
4. Expand the **coffee\_on\_wheels** dataset. You see the `menu` table.
5. Click the **menu** table. You see the `menu` schema displayed.
6. Review the details of the schema.
7. Answer this question:

Which fields use FLOAT as datatype?

### Review the order\_item table schema

1. Click the **order\_item** table. You see the `order_item` schema displayed.
2. Review the details of the schema.
3. Answer this question:

Which fields use INTEGER as the data type?

## Task 2. Generate a SQL query using a natural language prompt

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `5194ac4b8750bf99` | Provenance: `extracted_page`

In this task, you generate a SQL query using a natural language prompt to find menu IDs and total revenue for the top three and bottom three items in the menu by total revenue.

1. Click to create a new SQL Query. A new tab is displayed in BigQuery Studio.
2. Click to access the SQL generation tool. You see the Generate SQL with Gemini dialog appear. You can enter a natural language prompt in this window to generate a new SQL statement.
3. Enter the prompt below.

Show the menu IDs and total revenue from the order\_item table with the top three highest and top three lowest by total revenue.
4. Click **Generate**. You see Gemini create a SQL statement like the one below.

(
   SELECT
   menu\_id,
   SUM(item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY 1
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   menu\_id,
   SUM(item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY 1
   ORDER BY
   total\_revenue
   LIMIT 3
   );

**Note:** If the generated query results in the error message **Syntax error: Expected end of input but got keyword UNION at [12:1]**, consider adjusting the query syntax or replacing the entire query to match the example provided above.

5. Click **INSERT**. The query you generated is added to the Untitled query tab.

### Explain the query

1. Select the query.
2. Click immediately to the left of the query.
3. Click **Explain this query**.
4. You see the dialog for Gemini open to the right of BigQuery Studio.
5. Click **Start chatting**. You can see an explanation for the query like the one below in the chat window.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `086a93dbddf931d7` | Provenance: `extracted_page`

**Note:** If no explanation appears in the chat window, please click **Explain this query** again after selecting the entire query.

6. Review the explanation. Gemini provides a summary of the response like the following:

In summary, this query helps you identify the most and least popular menu items based on their revenue, providing valuable insights for business decisions.
7. Click **RUN**. The result is six menu items, the top three highest-selling items and the bottom three lowest-selling items.

### Time to reflect

1. Considering your data and use cases for BigQuery, how would you use the code generation feature?
2. Also, how would you use the code explanation feature?

Click **Check my progress** to verify the objective.
Retrieve top three highest and lowest revenue menu IDs.

## Task 3. Transform a query

The query you created in the previous task is helpful, but it is missing some critical information. For example, you don't know the menu item name, and there are extraneous decimal places in the total\_revenue column.

To get the menu item name, you will have to join the menu and order item tables. You can also format the total\_revenue field so that only two decimal places are displayed.

In this task, you use the transform feature of Gemini to write prompts to address these gaps.

### Join the menu and order item tables to get the menu item name

1. Click the to create a new SQL query. A new tab is displayed in BigQuery Studio.
2. Click to access the SQL generation tool. You see the Generate SQL with Gemini dialog. You can enter a natural language prompt in this window to generate a new SQL statement.
3. Enter the prompt below.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `7509bb2fc361abbb` | Provenance: `extracted_page`

Join the menu table with the order item table, return the menu\_id, the item\_name, and show the top three highest items and bottom three lowest items by total\_revenue.
4. Click **Generate**. You see Gemini create a SQL statement like the one below.

(
   SELECT
   t1.menu\_id,
   t1.item\_name,
   SUM(t2.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   t1.menu\_id,
   t1.item\_name,
   SUM(t2.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue
   LIMIT 3
   );
5. Click **INSERT**. The query you generated is added to the Untitled query tab.

**Note:** Since Gemini responses may vary, If you encounter a syntax error or your query doesn’t match the example, consider adjusting the query syntax or replacing the entire query to match the example provided above.

### Explain the query

1. Select the query.
2. Click immediately to the left of the query.
3. Click **Explain this query**. You see the explanation displayed in the Gemini chat window with a summary like the one below:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `b3a1ddd609a2444c` | Provenance: `extracted_page`

This query provides a quick and easy way to identify the most popular and least popular items on the coffee shop's menu, which can be valuable for making decisions about inventory, pricing, and menu changes.
4. Review the details of the explanation.
5. Click **RUN**. The result is six menu items, the top three highest-selling items and the bottom three lowest-selling items. However, this time, you not only see the menu\_id and total\_revenue fields, you also see the item name field included between them.
6. Answer these questions:

- Which item has the most revenue?
   - Which item has the least revenue?

Click **Check my progress** to verify the objective.
Join menu and order item tables to retrieve menu item names.

### Transform the query to remove extraneous decimal places

1. Select the query.
2. Click to access the SQL generation tool.
3. Click **Transform**. You see the Transform SQL with Gemini pop-up appear.
4. Enter the following prompt.

Format the total revenue column so that there are only two decimal places. Use the ROUND function to do so.
5. Click **GENERATE**. You see the new query generated.

**Note:** Notice how BigQuery shows the differences in the code: replaced lines are in red-background text and the new line that modifies it based upon your prompt is in green-background text.
6. Click **INSERT**. You see the new query in the Untitled query tab.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `f4ebf87f9eac0b27` | Provenance: `extracted_page`

(
   SELECT
   t1.menu\_id,
   t1.item\_name,
   ROUND(SUM(t2.item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   t1.menu\_id,
   t1.item\_name,
   ROUND(SUM(t2.item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue
   LIMIT 3
   );
7. Click **RUN**. Notice how the result is very similar. However, now the total revenue field only has two decimal places.

**Note:** Since Gemini responses may vary, If you encounter an error or your query doesn’t match the example, consider adjusting the query syntax or replacing the entire query to match the example provided above.

### Time to reflect

1. What is the total revenue generated by Clouds of Coffee Delight?
2. Considering your data and use cases for BigQuery, how would you use the code generation feature?

Click **Check my progress** to verify the objective.
Format the total revenue column to two decimal places.

## Task 4. Code review, debugging, and suggestions

When you use Gemini with BigQuery you also have the ability to review and debug code. When you may have an error, you can use Gemini to suggest changes to improve your code, so there aren't errors.

### Scenario

Your teammate created the following SQL code:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `f479ba2fcc286657` | Provenance: `extracted_page`

SELECT
oi.menu\_id,
m.item\_name,
SUM(oi.item\_total) AS total\_revenue
FROM
`{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.menu` AS m ON oi.menu\_id = m.menu\_id
WHERE m.item\_size = 'Small'
GROUP BY 1, 2
ORDER BY
total\_revenue DESC
LIMIT 10;

Their goal was to retrieve the top ten small-sized items by total revenue from the `coffee_on_wheels` dataset, including the `menu_id`, `item_name`, and `total_revenue` fields.

However, with this SQL code, your teammate states they get this error:

Not found: Dataset : was not found in location US

And they are unable to resolve the issue.

Your task is to use Gemini and the `coffee_on_wheels` dataset to resolve issues with this SQL code that was generated by your team member.

### Code review

1. Click the to create a new SQL query.
2. Enter the query below.

SELECT
   oi.menu\_id,
   m.item\_name,
   SUM(oi.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;
3. Click **RUN**. You confirm the query fails to run and you get the following error:

Not found: Dataset : was not found in location US

### Debug the code with Gemini and the error

1. Access the Gemini Chat window in BigQuery.
2. In the chat window, enter the following question.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `b891eeb5d347eb84` | Provenance: `extracted_page`

Why am I getting "Not found: : was not found in location US" when I run this query?
3. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
4. Select the query and copy it.
5. Paste it immediately after the question you asked.
6. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
7. Enter the following sentence:

Please suggest new code to resolve any issues.
8. Click . You get a response from Gemini.
9. Review the suggestions in the response.

Based upon these suggestions, you determine the most likely cause of the issue is the correct dataset name `coffee_on_wheels` is not specified within the INNER JOIN statement for the menu table in the query.

Within the suggestions, a refined query with a potential solution similar to the one below is provided:

SELECT
   oi.menu\_id,
   m.item\_name,
   SUM(oi.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;
10. Copy the refined query.
11. Click to open a new untitled query tab.
12. Paste the refined query in the new untitled query tab.
13. Click **RUN**. The result is each of the top 10 small menu items with the item name and the total revenue.

This is very close to what your teammate wanted. However, there is one small missing piece to the refined query. Notice that the total\_revenue field is formatted with extraneous decimal places. You can ask gemini to correct this for you with the steps below.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `33e89cda0fd63f7e` | Provenance: `extracted_page`

### Formatting the total\_revenue field with only two decimal places

1. In the chat window, ask Gemini the following prompt.

I need help refining this query.
2. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
3. Select the query and copy it.
4. Paste it immediately after this first part of the prompt.
5. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
6. Add the following text to the end of the prompt.

Can you refactor the code so that we round to only two decimal places displayed with the total\_revenue field in the results?
7. Confirm the prompt now looks something like this:

I need help refining this query. SELECT oi.menu\_id, m.item\_name, SUM(oi.item\_total) AS total\_revenue FROM `.coffee\_on\_wheels.order\_item` AS oi INNER JOIN `.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id WHERE m.item\_size = 'Small' GROUP BY 1, 2 ORDER BY total\_revenue DESC LIMIT 10; Can you refactor the code so that we round to only two decimal places displayed with the total\_revenue field in the results?
8. Click . You see Gemini's response below.

SELECT
   oi.menu\_id,
   m.item\_name,
   ROUND(SUM(oi.item\_total), 2) AS total\_revenue -- Round to 2 decimal places
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;

With an explanation like the one below:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `433cfa71799bd0b4` | Provenance: `extracted_page`

To limit the total\_revenue field to two decimal places, you can use the ROUND() function in BigQuery.
ROUND(SUM(oi.item\_total), 2) : This part of the query uses the ROUND() function to round the sum of oi.item\_total to two decimal places. The 2 inside the ROUND() function specifies the number of decimal places to keep.

9. Copy the refactored code.
10. Click to open a new untitled query tab.
11. Paste the refactored query in the new untitled query tab.
12. Click **RUN**. The result is each of the top 10 small menu items with the item name and the total revenue.

You confirm the results are what is desired and send the query back to your teammate. They thank you for your help.

### Time to reflect

1. Answer this question: "What is the name of the item with the 5th most revenue? Also, how much revenue did it generate?
2. Considering your data and use cases, how would you use the code review and suggestion features to fix code you are struggling with?

Click **Check my progress** to verify the objective.
Fix the error and retrieve the top 10 small menu items.

## Congratulations!

You have generated a SQL query with a natural language prompt and used code explanation to understand queries you are unfamiliar with. You have also used Gemini to help you review and debug code. You asked Gemini to help you with suggestions to improve or even fix your code. You are becoming more experienced with using Gemini in BigQuery to author queries with and without code. Now you even have experience troubleshooting queries. You are becoming more confident with BigQuery each day and can use Gemini to supplement your knowledge and skills.

### Next steps / learn more

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608711
ID: `58673b342a25ad64` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated September 03, 2026**

**Lab last tested September 03, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1259 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `a807ca4dffd70c44` | Provenance: `extracted_page`

# GSP1259

Origen: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713

#### Checkpoints

Join the menu, orders, and order item tables

Check my progress

/ 20

Calculate the total revenue for all menu items in 2024

Check my progress

/ 20

Create bar chart displaying top 10 items by total revenue

Check my progress

/ 20

Identify two menu items generating the same revenue

Check my progress

/ 20

Export the data canvas to a notebook

Check my progress

/ 20

Join the menu, orders, and order item tables

Check my progress

/ 20

Calculate the total revenue for all menu items in 2024

Check my progress

/ 20

Create bar chart displaying top 10 items by total revenue

Check my progress

/ 20

Identify two menu items generating the same revenue

Check my progress

/ 20

Export the data canvas to a notebook

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1259

## Overview

Imagine you are a data analyst and have been at Data Beans for a year. You have successfully completed many projects on your own and are taking on the responsibility of mentoring new data analysts because the company is growing. The team has already been using Gemini in BigQuery to generate SQL code, data insights, and table explorer. The team has found these helpful, especially with new datasets. However, the team needs a better collaboration tool for visualizing data and creating new, more complex queries that join tables.

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `e48cbd5852a6d8db` | Provenance: `extracted_page`

You have heard that Data Canvas is a visual interface within Google Cloud BigQuery that simplifies data exploration and analysis. It allows users to interact with their data through point-and-click actions, eliminating the need for complex SQL queries. You can also collaborate with others by sharing canvases with others. Data Canvas appears to be a potential solution for the team's needs, and from what you have read, you want to get started using it, but unsure how to do this.

## Objectives

In this lab, you learn how to use Data Canvas to:

- Join the menu, orders, and order item tables.
- Calculate the total revenue for all menu items in 2024.
- Create a bar chart displaying the top 10 items by total revenue.
- Identify two menu items generating the same revenue.
- Collaborate with others.

Finally, you have time to reflect on what you have learned in this lab and consider how you could apply Data Canvas to your data, use cases, and workflows by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1259/gsp1259_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `96611154220b6a6c` | Provenance: `extracted_page`

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `0af24a689d2621ea` | Provenance: `extracted_page`

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Join the menu, orders, and order item tables

In this task, you use Data Canvas to find the menu, orders, and order item tables and join them, so that you create insights from them.

**Note**: Throughout the lab you might notice your generated queries differ from the code snippets provided in this lab guide. This is expected and part of the Generative AI experience. If you get the same outputs and can validate them with the provided hints, then it is working as expected.

### Find the menu, orders, and order item tables

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
2. Click **Done** on the Welcome dialog.
3. Switch to Explorer panel, click , to create a new data canvas for your project.
4. Click on the blue **+ Data canvas** button located on the top right of your screen.
5. Select  for the region.
6. Click **Save**. See the Untitled canvas tab appear. At the top-left of your new canvas workspace, click directly on the title **Untitled canvas**, change it to **Two items with same total revenue**, and click **Save** to save the name.

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `735859b374676d30` | Provenance: `extracted_page`

**Note**: If the **Save** option doesn't appear right after renaming your canvas, please wait 3-5 minutes and then refresh the page.

7. Notice how you can find a table with a natural language prompt, and access recently used tables, queries, and saved queries. You are going to use a natural language prompt to find the menu and order item tables by searching for the `coffee_on_wheels` dataset.
8. Click **Search for data** and enter **coffee on wheels**.
9. Click . The tables for the `coffee_on_wheels` dataset appear. You should see four tables: location, menu, orders, and order\_items.

**Note**: Click the **Send search query** button until the number of tables displayed is as expected. If the expected tables are not displayed, open the `coffee_on_wheels` dataset from the left pane and, for `menu`, `orders`, and `order_items` tables, select **Query in > Current data canvas** from the three dots. Then, click JOIN from any of the tables and select the remaining two. You can continue with the following subtask from step 3 with the **Join these data sources** prompt.

### Join the menu, orders, and order item tables

Now that you have found the tables, you can join them.

1. Select the `menu`, `orders`, and `order_item` tables. Notice the Join button appears.
2. Click **Join**. You see Data Canvas join the three tables visually, and a new branch node is created. However, the join isn't complete yet. Notice a query like the one below is automatically created, and you have options to run or save it:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1,
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.orders` AS t2,
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t3 LIMIT 10;

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `3f4b199994407c5b` | Provenance: `extracted_page`

You don't use this query, as it only selects items from the tables and lists 10 of them. First, let's try a simple prompt. Enter this and then click **Refine**:

Join these data sources

You should see something like this:

-- prompts:
-- 1. Join these data sources
SELECT
t1.\*,
t2.\*,
t3.\*
FROM
`qwiklabs-gcp-01-6417c75eef67`.`coffee\_on\_wheels`.`orders` AS t1
INNER JOIN
`qwiklabs-gcp-01-6417c75eef67`.`coffee\_on\_wheels`.`order\_item` AS t2
ON
t1.order\_id = t2.order\_id
INNER JOIN
`qwiklabs-gcp-01-6417c75eef67`.`coffee\_on\_wheels`.`menu` AS t3
ON
t2.menu\_id = t3.menu\_id;

While this is a great, easy start, notice how it doesn't necessarily follow best practices in terms of clarity or '\*' usage. To improve it, use the following prompt:

Join these data sources without using \* and use descriptive table aliases

3. Click **Refine** once again. You'll see a new query like the one below is generated.

# prompt: Join these data sources without using \*
   SELECT
   menu.menu\_id,
   menu.company\_id,
   menu.item\_name,
   menu.item\_price,
   menu.item\_description,
   menu.item\_size,
   order\_item.order\_item\_id,
   order\_item.order\_id,
   order\_item.quantity,
   order\_item.item\_price,
   order\_item.item\_total,
   orders.location\_id,
   orders.customer\_id,
   orders.order\_datetime,
   orders.order\_completion\_datetime
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS menu
   INNER JOIN
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS order\_item
   ON
   menu.menu\_id = order\_item.menu\_id
   INNER JOIN
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.orders` AS orders
   ON
   order\_item.order\_id = orders.order\_id;

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `26fff9791ac85c27` | Provenance: `extracted_page`

**Note**: Ensure you no longer see a `LIMIT` clause. If it persists, either remove the line manually or change the prompt to: 'Join these data sources without using \* while returning all rows'

4. Click **Insert** followed by **Run**.
5. Review the results and confirm the tables are joined. You see each menu item listed with key fields including item\_name, item\_price, order\_datetime, and item\_total. Use these fields within this new table to calculate total revenue for each item in 2024 in the next task.

Click **Check my progress** to verify the objective.
Join the menu, order, and order item tables.

## Task 2. Calculate the total revenue for all menu items in 2024

In this task, you use the joined tables to calculate the total revenue for all menu items in 2024 using a gemini prompt resulting in a SQL query.

Beneath the results of the join query, you see options to branch another node in your data canvas, including QUERY THESE RESULTS, VISUALIZE, AND JOIN.

- QUERY THESE RESULTS: can be used to create a query from the resulting joined table.
- VISUALIZE: can be used to create charts from the data in the joined table.
- JOIN: can be used to join this table with another table.

1. Click **Query these results**. A new node is generated in your data canvas. Notice you can enter a prompt, or you can manually write new SQL code.
2. Enter the following prompt.

From the joined table, only consider orders from 2024. Calculate the total revenue for each menu item. In the results, display the menu\_id, the item name, the item size, and the total revenue (rounded as only two decimal places). Order results with total revenue in descending order.
3. Click **Generate**. You see a new query is generated like the one below.

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `e188408e53021712` | Provenance: `extracted_page`

# prompt: From the joined table, only consider orders from 2024. Calculate the total revenue for each menu item. In the results, display the menu\_id, the item name, the item size, and the total revenue (rounded to only two decimal places). Order results with total revenue in descending order.
   SELECT
   t1.menu\_id,
   t1.item\_name,
   t1.item\_size,
   ROUND(SUM(t1.item\_total), 2) AS total\_revenue
   FROM
   `SQL` AS t1
   WHERE
   EXTRACT(YEAR
   FROM
   t1.order\_datetime) = 2024
   GROUP BY
   1,
   2,
   3
   ORDER BY
   total\_revenue DESC;
4. Click **Run**.
5. Review the results. Notice that the `menu_id`, `item_name`, `item_size`, and `total_revenue` fields are included.

### Time to reflect

- Which item is ranked number 2 in highest revenue? What is the item\_size reported?

Click **Check my progress** to verify the objective.
Calculate the total revenue for all menu items in 2024

## Task 3. Create a bar chart displaying the top 10 items by total revenue

In this task, you use the results from the total revenue calculation to create a bar chart of the top 10 items by total revenue.

### Identify the top 10 items by total revenue

1. Click **Query these results**. A new node is generated in your data canvas.
2. Enter the following prompt:

Identify the top 10 items by total revenue and include the menu\_id, item\_nam, item\_size, and total\_revenue fields.
3. Click **Generate**. You'll see a new query is generated like the one below.

SELECT
   t1.menu\_id,
   t1.item\_name,
   t1.item\_size,
   t1.total\_revenue
   FROM
   `SQL` AS t1
   ORDER BY
   t1.total\_revenue DESC
   LIMIT
   10;
4. Click **Run**.
5. Review the results. Notice that now only the top 10 items by total revenue are shown.

### Create the bar chart

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `d2397dcf234f826a` | Provenance: `extracted_page`

1. Click **Visualize**.
2. Select **Bar** from the resulting dropdown menu. A new node is generated in your data canvas. Notice how a chart is created automatically and displays all menu items with their corresponding total revenue.

This is helpful, but notice how the items aren't in order from highest to lowest total revenue. Nor are the item sizes factored into the chart. You can fix that.
3. Replace the existing prompt by entering the following prompt:

Create a vertical bar chart displaying total revenue. Include the item name on the x-axis and the total revenue on the y-axis in the results. Start with the location with the highest revenue. Stack the results by item size.
4. Click **Refine**. Notice how the top ten items are displayed now in order and item size is factored into total revenue with color-coding.

### View the chart summary

Now that the chart is created, you also get a summary. To view the chart summary:

- At the bottom of the chart, click **Generate Insights**. A chart summary is generated like the one below:

- "Coffee-infused Avocado Toast" emerged as the top revenue generator, reaching $675.48.
- A majority of the menu items (5 out of 10) do not have size variations and fall under the "n/a" size category.
- Items without size options contribute significantly to the overall revenue.
- For items with size options ("Brewhaha Bonanza" and "Java Journey"), the "large" size demonstrates higher popularity.

### Time to reflect

- Compare the bar chart to the raw data in the results for the query you generated in Task 2.

Why is Brewhaha Bonanza displayed as the highest total revenue item in the chart and not Coffee-infused Avocado Toast?

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `183d367879e0d91a` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create a bar chart displaying the top 10 items by total revenue

## Task 4. Identify two menu items generating the same revenue

In this task, you identify two menu items generating the same revenue from the total revenue calculation you completed in an earlier task.

1. Return to the node for the total revenue calculation we created in Task 2.
2. Move your cursor so that it hovers over the bottom center of the node. You see the 'Branch another node' options appear.
3. Click **Query these results**. A new node is generated in your data canvas.
4. Enter the following prompt:

Find two items with the same total revenue. Within the results, display the item names, item size, and total revenue. Limit your response to only two items.
5. Click **Generate**. You see a new query like the one below is generated .

# prompt: Find two items with the same total revenue. Within the results, display the item names, item size, and total revenue. Limit your response to only two items.
   SELECT
   t1.item\_name,
   t1.item\_size,
   t1.total\_revenue
   FROM
   `SQL 1` AS t1
   WHERE
   t1.total\_revenue IN(
   SELECT
   t2.total\_revenue
   FROM
   `SQL 1` AS t2
   GROUP BY
   1
   HAVING
   COUNT(t2.total\_revenue) > 1 )
   LIMIT
   2;
6. Click **Run**.

### Time to reflect

Review the results. Notice two results are displayed, with the item names, size, and total revenue for each.

1. Which two items are displayed?
2. What are the item sizes?
3. Do the revenues match?
4. Considering your data and use cases, how would you use data canvas to visualize and design queries?

Click **Check my progress** to verify the objective.
Identify two menu items generating the same revenue.

## Task 5. Collaborate with others

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `4c255f02f28580db` | Provenance: `extracted_page`

In this task, you act as two different users, the owner of the data canvas and another user you want to share the data canvas with. First, you review the roles assigned to the owner and the other user within this lab environment. Then, you save and share the data canvas you just created. You also export the data canvas to a notebook. Finally, you access the data canvas as the other user.

### Roles required for using and sharing data canvases

1. Open another tab and in the Google Cloud console, on the **Navigation menu**, click **IAM & Admin**. You see the list of principals along with the assigned roles.
2. Find the  principal.

**Note:** This is the owner principal, also this is the user you have been using up until this point in this lab.

As you can see in IAM, this user has the following roles:

- BigQuery Admin
- Gemini for Google Cloud User
- Owner
- Service Usage Viewer
- Viewer

3. Find the  principal.

**Note:** This is the other principal you use for testing the data canvas sharing feature.

As you can see in IAM, this user has the following roles:

- BigQuery Data Editor
- BigQuery Studio User
- Gemini for Google Cloud User
- Code Editor
- Viewer

See Permissions [Required Roles](https://cloud.google.com/bigquery/docs/data-canvas#required-roles) for data canvas for more information.

### Verify your saved data canvas (as the owner)

1. In your **Classic explorer** panel on the left, expand your project.
2. Expand Data canvases and then Shared data canvases.
3. Verify that your **Two items with same total revenue** canvas is listed there.

### Export a data canvas to a notebook (as the owner)

BigQuery data canvas lets you export your queries as a notebook.

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `d58e388d6b60a9fb` | Provenance: `extracted_page`

1. Within the data canvas, click **Export as notebook**.
2. In the Save Notebook pane, enter the name for the notebook (**data\_canvas\_export**) and the region where you want to save it ().
3. Click **Save**. The notebook is created successfully.
4. To view the created notebook, expand the **Notebooks** section of the explorer panel.
5. Click on the **data\_canvas\_export** notebook.

**Note:** Given the current permissions for the owner and the other user, only the owner can export. In other words, you need to supply the appropriate permissions to enable the export feature.

### Access a Data Canvas (as another user)

Now you access the data canvas as another user.

1. Here, in the lab guide, right-click on **Open Google Cloud console**.
2. Select **Open link in incognito window**.
3. Use Username 2 username and password. Access the Google Cloud console the same way you did at the start of this lab.
4. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
5. Click **Done** on the Welcome dialog.
6. In the **Classic explorer** panel, expand the  project. You see the `coffee_on_wheels` dataset at the bottom of the list.
7. Expand **Data canvases**.
8. Expand **Shared data canvases**. You see the `Two items with same total revenue` data canvas listed.
9. Click the **Two items with same total revenue** data canvas. Select  for the region and click **Save**. You see the data canvas displayed.

From here, the other can review the data canvas to understand the workflow you designed for this business problem. If needed, they can even modify the canvas to either troubleshoot an issue or augment it as needed, based upon the permissions they have.

### Time to reflect

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `9392b437e5889d07` | Provenance: `extracted_page`

1. Considering your data and use cases, how would you use data canvas to collaborate with your team?
2. How would you manage access to the data canvases your team creates?

Click **Check my progress** to verify the objective.
Export the data canvas to a notebook.

## Congratulations!

You have successfully used data canvas to find and join tables from the coffee\_on\_wheels dataset. You also successfully calculated the total revenue for all menu items in the dataset, and visualized these using a bar chart directly in data canvas. Then, you successfully found two items with the same revenue from this calculation. Finally, you successfully used IAM roles in data canvas to save a data canvas in your project and share it with others.

Consider what you have learned in this lab, and share it with others on your team to identify how you can collaborate with each other using data canvas.

### Next steps / learn more

- [Analyze with BigQuery data canvas](https://cloud.google.com/bigquery/docs/data-canvas)
- [Understanding BigQuery data canvas: how to easily transform data into insights with AI](https://cloud.google.com/blog/products/data-analytics/using-bigquery-data-canvas-a-deep-dive)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)

### Google Cloud training and certification

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_sessions/46967922/labs/608713
ID: `8c8fc4bf5ca3b65f` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on August 27, 2026**

**Lab last tested on August 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1298 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `acc526f19a033180` | Provenance: `extracted_page`

# GSP1298

Origen: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750

#### Checkpoints

Create the cloud resources

Check my progress

/ 30

Retrieve the Python files and configure them

Check my progress

/ 20

Generate synthetic data and run the pipeline

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 20

Create the cloud resources

Check my progress

/ 30

Retrieve the Python files and configure them

Check my progress

/ 20

Generate synthetic data and run the pipeline

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1298

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data based on heads-up games between two players from different teams. For example, two players will compete in one event. A winner is determined, and then points are awarded to the winning player and team. You are tasked with building a solution to handle this streamed data, leveraging a Dataflow pipeline to ingest data from Pub/Sub, transform it using Python code, and store the results in BigQuery tables. These tables will then be used to visualize the results as player and team dashboards.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `7d98e31f37aa4c1e` | Provenance: `extracted_page`

You have read that Pub/Sub, Dataflow, and BigQuery can be combined to build scalable, low-latency streaming data pipelines. In this lab, you ingest data from Pub/Sub, transform and aggregate streaming metrics using Python and Apache Beam running on Dataflow, and write results into BigQuery to power real-time player and team leaderboards.

When you start the lab, the environment will contain the resources shown in the following diagram.

By the end of the lab, you will have used the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `382b636c271d4daa` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the cloud resources:**   You will use Cloud Shell commands to create the Pub/Sub topic and subscription, and the BigQuery dataset. |
| 3. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python files from the repo and configure them for your project. |
| 4. | **Generate synthetic data and run the pipeline:**   With the Python files configured for your project, you will then run the files to generate synthetic data and initiate the pipeline. The esports-simulation.py file uses Python to generate continuous Pub/Sub messages for game events. You can then run the esports-pipeline.py file. Running this file launches a Dataflow pipeline that ingests the messages, transform them, and record the results to the raw\_events, player score updates and team score updates tables in BigQuery. |
| 5. | **Verify the results in BigQuery:**   Now that you have consumed and transformed the data, and written the records to the tables in BigQuery, it is time to verify the results. You will run queries on each table to analyze and view the results. |

## Objectives

In this lab, you learn how to:

- Configure environment variables.
- Create the cloud resources.
- Retrieve Python files from the repo and modify them for your project.
- Generate synthetic data and run the pipeline.
- Verify the results in BigQuery.

Finally, you will have time to reflect on what you have learned in this lab and consider how you could address your own use cases with streaming data, and answer questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1298/gsp1298_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `62ff0c69653df268` | Provenance: `extracted_page`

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

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `1caa2b2f638918a0` | Provenance: `extracted_page`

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

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Open Cloud Shell.
2. You need to authorize use, as this is the first time you use Cloud Shell in this lab. To do this, click **Authorize** on the pop-up window.
3. Run the following commands.

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export REGION="{{{project\_0.default\_region|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
4. Run the commands below to confirm the variables are stored.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `0ac2efa8298f6f0f` | Provenance: `extracted_page`

echo ${PROJECT\_ID}
   echo ${REGION}
   echo ${BUCKET\_NAME}

## Task 2. Create the cloud resources

In this task, you will create the cloud resources including the Pub/Sub topic and subscription, and the BigQuery dataset using Cloud Shell.

### Create the cloud resources

While remaining in Cloud Shell:

1. Run the following command to create the Pub/Sub topic.

gcloud pubsub topics create esports\_events\_topic
2. Run the following command to create the Pub/Sub subscription.

gcloud pubsub subscriptions create esports\_events\_topic-sub --topic=esports\_events\_topic
3. Run the following command to create the BigQuery dataset.

bq --location=US mk --dataset esports\_analytics

### Confirm creation of resources

1. At the top of the console, there is a search function. Enter **Pub/Sub** here, and click **Pub/Sub** from the options listed. You see Pub/Sub topics listed, including the `esports_events_topic`.
2. Click on **esports\_events\_topic**, which is the topic ID. You see the Subscriptions tab appear for the topic, and the `esports_events_topic-sub` subscription is listed. This confirms you successfully created the topic and the subscription.
3. Return to the search function at the top of the console. Enter **BigQuery** here, and click **BigQuery** from the options listed. You see the Welcome to BigQuery Studio page appears with a pop-up for `Welcome to BigQuery in the Cloud Console`.
4. Click **Done**.
5. Within the Explorer pane, expand your project.
6. Notice at the bottom of the list, you see the `esports_analytics` dataset. This confirms you successfully created the BigQuery dataset.

Click **Check my progress** to verify the objective.
Create the cloud resources

## Task 3. Retrieve the Python files and configure them

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `ac2702b8d8089c21` | Provenance: `extracted_page`

In this task, you retrieve the Python pipeline files from Cloud Storage, review their structure and logic, configure the scripts with your lab project and bucket settings, and save a copy to your Cloud Storage bucket.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory:

cd ~
3. Create the `esports` directory and navigate to it:

mkdir -p esports
   cd esports
4. Retrieve the Python files using the `wget` commands below:

wget https://storage.googleapis.com/spls/gsp1298/esports-simulation.py
   wget https://storage.googleapis.com/spls/gsp1298/esports-pipeline.py

You see confirmation in the terminal that both files have been downloaded.

### Review the Python script architecture

Before executing the pipeline, review how each script functions:

1. **`esports-simulation.py`**:

- Simulates continuous real-time esports match events between competing teams (`team_alpha`, `team_bravo`, `team_charli`, `team_delta`).
   - Generates standard JSON event payloads including `match_start`, `player_elimination`, and `match_end`.
   - Uses the Google Cloud Pub/Sub Publisher Client (`google.cloud.pubsub_v1.PublisherClient`) to publish serialized JSON events to the `esports_events_topic` topic.
2. **`esports-pipeline.py`**:

- Implements an Apache Beam streaming pipeline run by Google Cloud Dataflow.
   - Consumes live JSON messages from the Pub/Sub subscription `esports_events_topic-sub`.
   - Deserializes each event, extracts match telemetry, computes sliding window aggregations for player and team score leaderboards, and streams the output directly into the BigQuery `esports_analytics` dataset.

### Configure the files for your project and bucket

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `d2946d87aedac856` | Provenance: `extracted_page`

You must configure the scripts with your project ID, region, and Cloud Storage bucket. You can do this by running the configuration commands below in Cloud Shell, or by editing the files directly in Cloud Shell Editor.

#### Method 1: Automated Configuration via Terminal (Recommended)

Run the following commands in Cloud Shell to update the project ID, bucket name, and region across both scripts:

sed -i "s/PROJECT\_ID = .\*/PROJECT\_ID = \"${PROJECT\_ID}\"/g" ~/esports/esports-simulation.py
sed -i "s/PROJECT\_ID = .\*/PROJECT\_ID = \"${PROJECT\_ID}\"/g" ~/esports/esports-pipeline.py
sed -i "s|GCS\_TEMP\_LOCATION = .\*|GCS\_TEMP\_LOCATION = \"gs://${BUCKET\_NAME}/temp\"|g" ~/esports/esports-pipeline.py
sed -i "s/REGION = .\*/REGION = \"${REGION}\"/g" ~/esports/esports-pipeline.py

#### Method 2: Manual Configuration via Cloud Shell Editor

If you prefer to edit the files manually:

1. Click **Open Editor** in the Cloud Shell toolbar.
2. In the Explorer pane, expand the `esports` folder.
3. Open `esports-pipeline.py`:
   - Set `PROJECT_ID` (around line 11) to `<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>`.
   - Set `GCS_TEMP_LOCATION` (around line 18) to `gs://<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>-bucket/temp`.
   - Set `REGION` (around line 19) to `<ql-variable key="project_0.default_region" placeHolder="Region"></ql-variable>`.
   - Save the file (**File > Save**).
4. Open `esports-simulation.py`:
   - Set `PROJECT_ID` (around line 10) to `<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>`.
   - Save the file (**File > Save**).

### Save configured files to Cloud Storage

Copy your configured scripts to your lab's Cloud Storage bucket to verify your setup:

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `7676874348b37573` | Provenance: `extracted_page`

gcloud storage cp ~/esports/esports-simulation.py gs://${BUCKET\_NAME}/esports/
gcloud storage cp ~/esports/esports-pipeline.py gs://${BUCKET\_NAME}/esports/

Click **Check my progress** to verify the objective.
Retrieve the Python files and configure them

## Task 4. Generate synthetic data and run the pipeline

In this task, you will run the Python files to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Use pip to install the dependencies, specifically the Python library for Pub/Sub.

pip install google-cloud-pubsub
5. Run the simulator. This script will run continuously, sending events to your Pub/Sub topic.

python3 esports-simulation.py

You will see output indicating that events are being published in the terminal. Keep this terminal open and running.

### Confirm messages are published to the topic in the Pub/Sub console

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `7c826f74d0ae7898` | Provenance: `extracted_page`

1. Use the search function at the top of the console. This time, search for Pub/Sub, and click **Pub/Sub** in the list.
2. Click on **esports\_events\_topic**, which is the topic ID. You see the Subscriptions tab appear for the topic, and the `esports_events_topic-sub` subscription is listed.
3. Click on **esports\_events\_topic-sub**, which is the Subscription ID.
4. On the `esports_events_topic-sub` subscription detail page, click on the **MESSAGES** tab. You see a message indicating, "Click Pull to view messages and temporarily delay message delivery to other subscribers."
5. Click **PULL**. If you see messages listed here, this confirms that messages generated by the `esports-simulation.py` file are being received by Pub/Sub. Feel free to explore one of the messages, using the **view contents** button.

### Attempt to Run the Dataflow pipeline

1. Open a new Cloud Shell tab. Click the + icon on the Cloud Shell terminal bar to open a second terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Install the Python Dependencies for Dataflow (apache-beam). In the new terminal, set up a virtual environment and install the required libraries.

python3 -m venv df-env
   source df-env/bin/activate
   pip install apache-beam[gcp]
5. Attempt to launch the Dataflow pipeline. Run the pipeline script using the command below. Make sure you've set your PROJECT\_ID and BUCKET\_NAME environment variables in this new terminal as well.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `42b432956c4da562` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
   python3 esports-pipeline.py \
   --project=$PROJECT\_ID \
   --region={{{project\_0.default\_region | Region}}} \
   --runner=DataflowRunner \
   --streaming \
   --temp\_location=gs://$BUCKET\_NAME/temp \
   --job\_name=esports-leaderboard-pipeline \
   --worker\_machine\_type=e2-standard-2

This command submits the job to the Dataflow service. It will take a few minutes for the job to start up and begin processing data.

However, at this point you will see a warning and an errors like these below:

**WARNING:**apache\_beam.options.pipeline\_options:Bucket specified in staging\_location has soft-delete policy enabled. To avoid being billed for unnecessary storage costs, turn off the soft delete feature on buckets that your Dataflow jobs use for temporary and staging storage. For more information, see https://cloud.google.com/storage/docs/use-soft-delete#remove-soft-delete-policy.
**ERROR:**apache\_beam.runners.dataflow.dataflow\_runner:2025-07-11T14:50:27.572Z: JOB\_MESSAGE\_ERROR: The Dataflow service agent cannot access the worker service account. Ensure that the Dataflow API is enabled for your project. In addition, verify that for the worker service account, the Dataflow service agent principal has the 'Cloud Dataflow Service Agent' role. To grant the role, see <https://cloud.google.com/iam/docs/manage-access-service-accounts#view-access>. On the Service Accounts page, select the worker service account, open the Permissions tab, and select 'Include Google-provided role grants' to verify roles. To learn more about service accounts, see <https://cloud.google.com/dataflow/docs/concepts/security-and-permissions#permissions>

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `538133712cd2ef9c` | Provenance: `extracted_page`

What do these mean? First, let's start with the WARNING.

The warning indicates that the bucket used in this lab, -bucket, must have the Soft Delete protection feature disabled. We recommend you disable it, and we will provide instuctions below to disable it.

Regarding the ERROR... Now, let's address the ERROR... What does it mean?

There are two possible causes for this error:

1. The Dataflow API is not enabled. However, at the launch of your lab, we enabled this for you. You can confirm this by going to APIs & Services.
2. The actual cause of the error is that the Dataflow Service Agent principal needs permission to access the worker service account. Specifically, the Dataflow Service Agent requires the **Cloud Dataflow Service Agent** role on the Compute Engine default service account. Below, we will include instructions to complete this task.

### Disabling Soft Delete feature on the Cloud Storage bucket

1. Use the search function at the top of the console. Search for Cloud Storage, and click the **Cloud Storage** option in the list. You see the `Overview` page appears.
2. Click **Buckets**. You see the Buckets page appears and your bucket, -bucket is displayed in the list.
3. Click on **-bucket**. You see the details page appears for the bucket.
4. Click on **Protection**. You see a list of options appears, with `Soft delete policy (for data recovery)` included.
5. Click **Disable**. You see a pop-up appears for `Disable soft delete policy`.
6. Click **Confirm**. Soft delete policy is now disabled.

### Adding the required Dataflow permissions

To grant the Dataflow Service Agent and worker service account all necessary permissions to launch and manage the pipeline:

1. In Cloud Shell (or in your terminal tab), run the following commands:

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `20fc5afa679b3ea2` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export PROJECT\_NUMBER=$(gcloud projects describe {{{project\_0.project\_id|set at lab start}}} --format="value(projectNumber)")
   # 1. Ensure Dataflow Service Agent identity exists and has project-level role
   gcloud beta services identity create --service=dataflow.googleapis.com --project=$PROJECT\_ID
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/dataflow.serviceAgent"
   # 2. Allow Dataflow Service Agent to act on the Compute Engine worker service account
   gcloud iam service-accounts add-iam-policy-binding \
   ${PROJECT\_NUMBER}-compute@developer.gserviceaccount.com \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/dataflow.serviceAgent"
   # 3. Ensure Compute Engine worker service account has Dataflow Worker role
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:${PROJECT\_NUMBER}-compute@developer.gserviceaccount.com" \
   --role="roles/dataflow.worker"

### Run the Dataflow pipeline

1. Return to Cloud Shell.
2. Confirm you are on the second terminal tab, the one for running the Dataflow pipeline (esports-pipeline.py).
3. Run the following command, once again.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `e8411d2a8d660e77` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
   python3 esports-pipeline.py \
   --project=$PROJECT\_ID \
   --region={{{project\_0.default\_region | Region}}} \
   --runner=DataflowRunner \
   --streaming \
   --temp\_location=gs://$BUCKET\_NAME/temp \
   --job\_name=esports-leaderboard-pipeline \
   --worker\_machine\_type=e2-standard-2

This time you should see a message indicating, "Autoscaling is enabled for Dataflow Streaming Engine. Workers will scale between 1 and 100 unless maxNumWorkers is specified."

This means that you have overcome the soft delete warning, and the Cloud Dataflow Service Agent error.

### Access the Dataflow Service and observe the Pipeline

1. Use the search function at the top of the console to search for and select the Dataflow service. You see the Jobs page appears, with two Jobs of the same name. One is running and the other failed.
2. Click on the running job. You see the job graph appears. At the bottom of the page, you see the Logs pane.
3. Expand the Logs pane. You see tabs for JOB LOGS and WORKER LOGS.
4. Click **WORKER LOGS**.
5. Review the logs provided here. If you see logs for indicating the raw\_events, player\_score\_updates and/or team\_score\_updates tables created, you can move on to the next task.

**Note:** It may take 5 to 7 minutes to see these logs for the tables being created.

Click **Check my progress** to verify the objective.
Generate synthetic data and run the pipeline

## Task 5. Verify the results in BigQuery

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `2e7ba60fbef0d6d6` | Provenance: `extracted_page`

In this task, you will run SQL queries to verify the results of the processed messages. To accomplish this, you will create two views, and then query the views to display the player and team leaderboards. You will also take time to reflect on how Looker could be used to enhance the leaderboard visualizations.

### Create the views in BigQuery

1. Return to BigQuery.
2. In the explorer, expand your project and select the `esports_analytics` dataset.
3. Click the **+** (plus) to create a new query.
4. In the query tab provided, enter the following query.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `d86fc06c9affcb1e` | Provenance: `extracted_page`

-- Query 1: Create the Player Leaderboard View
   -- This view finds the most recent score for each player and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.player\_leaderboard\_live` AS
   SELECT
   -- Use the RANK() window function to calculate the rank in real-time
   RANK() OVER (ORDER BY total\_score DESC) as rank,
   player\_id,
   total\_score,
   last\_updated
   FROM (
   -- This subquery gets only the single most recent score for each player
   SELECT
   player\_id,
   total\_score,
   last\_updated,
   ROW\_NUMBER() OVER (PARTITION BY player\_id ORDER BY last\_updated DESC) as rn
   FROM
   `esports\_analytics.player\_score\_updates`
   )
   WHERE rn = 1;
   -- Query 2: Create the Team Leaderboard View
   -- This view finds the most recent score for each team and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.team\_leaderboard\_live` AS
   SELECT
   -- Use the RANK() window function to calculate the rank in real-time
   RANK() OVER (ORDER BY total\_wins DESC) as rank,
   team\_id,
   total\_wins,
   last\_updated
   FROM (
   -- This subquery gets only the single most recent score for each team
   SELECT
   team\_id,
   total\_wins,
   last\_updated,
   ROW\_NUMBER() OVER (PARTITION BY team\_id ORDER BY last\_updated DESC) as rn
   FROM
   `esports\_analytics.team\_score\_updates`
   )
   WHERE rn = 1;

This query creates two views: one for the player leaderboard and the other for the team leaderboard. It will find the most recent scores for the player and the team, and rank them accordingly.

### Run a query to display the player leaderboard

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

SELECT \* FROM `esports\_analytics.player\_leaderboard\_live` ORDER BY rank;

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `5daa6a6661671a55` | Provenance: `extracted_page`

### Run a query to display the team leadeboard

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

SELECT \* FROM `esports\_analytics.team\_leaderboard\_live` ORDER BY rank;

### Time to reflect

Using your journal, answer the following questions:

1. Which player is currently in the lead?
2. Which team is currently in the lead?

Click **Check my progress** to verify the objective.
Verify the results in BigQuery

## Congratulations!

You have generated Google Cloud resources to support your esports Dataflow pipeline, including a Pub/Sub topic and subscription, a BigQuery dataset, tables, and views, and the pipeline itself using simulated streaming data generated from Python scripts. You are becoming more confident with Google Cloud each day and can use Pub/Sub, Dataflow, and BigQuery to build and operate scalable streaming data pipelines.

### Next steps / learn more

- [Overview of Dataflow](https://cloud.google.com/dataflow/docs/overview)
- [BigQuery streaming ingestion](https://cloud.google.com/bigquery/docs/streaming-data-into-bigquery)
- [Google Cloud Pub/Sub documentation](https://cloud.google.com/pubsub/docs)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on October 15, 2026**

**Lab last tested on October 15, 2026**

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592750
ID: `436ce280c80bb05b` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1342 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `d66514ea90788f18` | Provenance: `extracted_page`

# GSP1342

Origen: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756

#### Checkpoints

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1342

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data based upon heads-up games between two players from different teams. For example, two players will compete in one event. A winner is determined, and then points are awarded to the winning player and team. You have been tasked with building a solution to handle this streamed data using Pub/Sub and then store the results in tables in BigQuery. From these tables, you have been tasked with creating the leaderboard views in BigQuery which serve as the backend data structure for the dashboards.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `e06db7b42e1aa7f7` | Provenance: `extracted_page`

You have read that BigQuery can directly connect to a Pub/Sub subscription and could be used for this type of use case. You have also learned that Gemini can help you along the way, for example, if you get stuck with writing a new query you could use it for help. It could even help you with suggestions to resolve issues. Using these features will help you to be more independent in your work and, perhaps, even more efficient. However, you are not sure how to get started.

When you start the lab, the environment doesn't have any resources prebuilt for you.

By the end of the lab, you use the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `4a39826d1cdd2592` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the BigQuery resources:**   You use Cloud Shell and the BigQuery console to create the BigQuery dataset and table. |
| 3. | **Create the Pub/Sub topic and subscription:**   You use the Pub/Sub console to create the topic and subscription, and then modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python file from the repository and configure it for your project. |
| 6. | **Generate synthetic data:**   With the Python file configured for your project, you run the `esports-simulation.py` file, which uses Python to generate continuous Pub/Sub messages for game events. |
| 7. | **Verify the results in BigQuery:**   Now that you have sent the data to your Pub/Sub topic, your data is captured and stored in your BigQuery table. You run queries on the table and use views to analyze the results of the games. |

## Objectives

In this lab, you learn how to perform the following tasks:

- Create the cloud resources and grant access to them.
- Retrieve the Python file from the repository and modify it for your project.
- Generate synthetic data.
- Verify the player and team results in BigQuery.

Finally, you reflect on what you have learned in this lab and consider how you can address your own use cases with streaming data by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1342/gsp1342_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `b5fc1cde33da668c` | Provenance: `extracted_page`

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

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `0f048f9e36b67595` | Provenance: `extracted_page`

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

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Click **Activate Cloud Shell** to open Cloud Shell.
2. If prompted to authorize Cloud Shell, click **Continue**, and then click **Authorize**.
3. Run the following commands to set your project ID and bucket name environment variables:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
4. Run the following commands to confirm that the variables are stored:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `37327711af616127` | Provenance: `extracted_page`

echo ${PROJECT\_ID}
   echo ${BUCKET\_NAME}

You use these variables later in the lab.

## Task 2. Create the BigQuery resources

In this task, you create the dataset and BigQuery table that receive the raw streaming events from Pub/Sub.

### Create the BigQuery dataset

In this subtask, you create the BigQuery dataset that acts as a container for your tables and views.

1. At the top of the Google Cloud console, use the search bar to find and navigate to **BigQuery**. The Welcome dialog appears.
2. Click **Done**.
3. In the **Data Explorer** pane, find and click your project ID ().
4. Click **View actions** (⋮) next to your project ID to open the options menu, and then select **Create dataset**.
5. In the **Create dataset** pane, configure the following settings:

- For **Dataset ID**, enter **esports\_analytics**.
   - For **Data location**, select **US (multiple regions in United States)** from the drop-down menu.
6. Leave the remaining settings as their defaults, and then click **Create dataset**. You see the new `esports_analytics` dataset appear under your project ID in the **Data Explorer** pane, which confirms that you have created the dataset.

### Create the BigQuery table

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click **View actions** (⋮) next to the dataset name, and then select **Create table**.
3. Configure the table with the following settings:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `e1f5da91ae7506a2` | Provenance: `extracted_page`

- For **Table**, enter **raw\_events**.
   - Under **Schema**, click **Edit as text** and enter the following JSON array:
   [
   {"name": "event\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "match\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "game\_name", "type": "STRING", "mode": "NULLABLE"},
   {"name": "event\_type", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_player\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_team\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "timestamp", "type": "TIMESTAMP", "mode": "NULLABLE"}
   ]
4. Click **Create table**.

The `raw_events` table is created in your `esports_analytics` dataset.

Click **Check my progress** to verify the objective.
Create the BigQuery resources.

## Task 3. Create the Pub/Sub topic and subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions, and modify the subscription to direct messages from that topic to the `raw_events` table in BigQuery.

### Create the topic

1. In the Google Cloud console, use the top search bar to navigate to **Pub/Sub**.
2. Click **+ Create topic**.
3. For **Topic ID**, enter **esports\_events\_topic**.
4. Leave **Add a default subscription** selected.
5. Leave the remaining settings as their defaults.
6. Click **Create**.

The topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `467069bb8fd59bce` | Provenance: `extracted_page`

1. In the list of subscriptions, click **esports\_events\_topic-sub**.
2. Click **Edit**. You see the subscription options on the Edit subscription page.
3. For **Delivery type**, select **Write to BigQuery**.
4. For **Dataset**, select **esports\_analytics**.
5. For **Table**, enter **raw\_events**. Notice that an error message is displayed:

The Pub/Sub service agent is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.
6. To grant the required permissions to the Pub/Sub service agent to write to the `raw_events` table, click **Grant permissions**.
7. For **Schema configuration**, select **Use table schema**.
8. Leave the remaining settings as their defaults.
9. Click **Update**.

The subscription configuration is saved, and Pub/Sub directs all streaming e-sports messages to your `raw_events` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM permissions

To ensure that your solution runs smoothly, you also grant permission for the compute service account to publish messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. Click **Edit principal** for this service account. You see the Edit access pane open for the principal.
4. Click **+ Add another role**.
5. For **Select a role**, search for and select the **Pub/Sub Publisher** role.
6. Click **Save**.

The role is now assigned to the compute principal.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `4b1e8d824cceb464` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and configure them

In this task, you use `wget` in Cloud Shell to retrieve the Python file from a public Cloud Storage bucket. After retrieving the file, you open it in the Cloud Shell Editor and use the Code Assist feature of Gemini to explain how the file works. Finally, you use the Cloud Shell Editor to configure the file with details for your project.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory:

cd ~
3. Create the `esports` directory and navigate to it:

mkdir esports
   cd esports
4. Retrieve the Python file using the following `wget` command:

wget https://storage.googleapis.com/spls/gsp1342/esports-simulation.py

You see confirmation in the terminal that the file is downloaded.

### Use Code Assist to explain what the Python file does

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor and the Gemini Code Assist pane open.
2. Close the **Walkthrough** tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python file displayed.
4. Open the `esports-simulation.py` file.
5. In the **Gemini Code Assist** pane, in the **Ask Gemini** prompt field at the bottom, enter the following prompt:

Review the code in the file esports-simulation.py. Explain what this code does.

You see that Code Assist explains what the code does in detail. At a high level, the code simulates an e-sports match of events and publishes these events to a Google Cloud Pub/Sub topic.

You might see that Code Assist makes suggestions for improvement. **Do not accept the suggestions.**

### Time to reflect

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `51ba7c8aabc97221` | Provenance: `extracted_page`

1. Considering your data and use cases, think of how you would use Python to generate
   synthetic data or collect data from your applications, and then publish this data to a
   Pub/Sub topic in your own development workflow.

**Note:** Gemini was used to assist the developer who created the `esports-simulation.py` file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.

2. Considering your data and use cases, think about how you would use Pub/Sub, and then store and analyze streamed data from Pub/Sub in BigQuery.

### Configure the file for your project

1. Around line 10, set the `PROJECT_ID` variable to your project ID by replacing the line with the following code:

PROJECT\_ID = "{{{project\_0.project\_id|set at lab start}}}"
   **Note:** If you do not modify the file for your project, you encounter errors at runtime in Cloud Shell when you run the script in the next task.
2. Save the file.

## Task 6. Generate synthetic data

In this task, you run the Python script to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to the Cloud Shell terminal.
2. Run the following command to confirm that you are in the home directory:

cd ~
3. Navigate to the `esports` directory:

cd esports
4. Use `pip` to install the Python library for Pub/Sub:

pip install google-cloud-pubsub
5. Run the simulator script, which runs continuously and sends events to your Pub/Sub topic:

python3 esports-simulation.py

You see output in the terminal indicating that events are being published.

**Important:** Keep this terminal open and running.

## Task 7. Verify the results in BigQuery

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `b7a1ed8599bec23b` | Provenance: `extracted_page`

In this task, you confirm that the `raw_events` table is updated with new messages from the Pub/Sub subscription. First, you query the `raw_events` table. Next, you create two views and query them to display the player and team leaderboards. Finally, you reflect on how Looker can be used to enhance the leaderboard visualizations.

### Query the raw\_events table

1. Return to BigQuery.
2. In the **Data Explorer** pane, find and select the **raw\_events** table.
3. Click **Query**. A template query is provided to you.
4. Modify this query to select all records in the `raw_events` table by using the following query:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events` LIMIT 1000
5. Click **Run** to run the query. If you see records displayed, Pub/Sub is updating the table with the latest e-sports game data from the simulation.

### Create the views in BigQuery

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click the **+** icon to create a new SQL query.
3. In the query editor, enter and run the following query:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `bd8e2cdbb2036571` | Provenance: `extracted_page`

-- Query 1: Create the Player Leaderboard View
   -- This view calculates player scores from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.player\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) DESC) as rank,
   winner\_player\_id AS player\_id,
   SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) AS total\_score,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_player\_id IS NOT NULL
   AND (event\_type = 'player\_elimination' OR event\_type = 'match\_end')
   GROUP BY
   winner\_player\_id;
   -- Query 2: Create the Team Leaderboard View
   -- This view calculates team wins from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.team\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY COUNT(\*) DESC) as rank,
   winner\_team\_id AS team\_id,
   COUNT(\*) AS total\_wins,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_team\_id IS NOT NULL
   AND event\_type = 'match\_end'
   GROUP BY
   winner\_team\_id;

**Note:** The preceding queries are already templated for your project. If you run this in your own project, replace  with your actual project ID.

This query creates two views: one for the player leaderboard and the other for the team leaderboard. It finds the most recent scores for each player and team, and ranks them accordingly.

### Run a query to display the player leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `16deca8037d13463` | Provenance: `extracted_page`

SELECT \* FROM `esports\_analytics.player\_leaderboard\_live` ORDER BY rank;

The player leaderboard is displayed with the players ranked in order from first to twelfth place based on total wins.

### Run a query to display the team leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

SELECT \* FROM `esports\_analytics.team\_leaderboard\_live` ORDER BY rank;

The teams are ranked in order from first to fourth place based on total wins.

### Time to reflect

Consider the results you found in BigQuery. This lab only used leaderboards based
upon SQL queries in BigQuery. Think about how you could build a dashboard for these
leaderboards in Looker and answer the following questions using your lab journal:

1. What would the dashboard look like?
2. Which existing BigQuery queries would you leverage?
3. Who would need access to the dashboard?
4. Do you need to modify the queries in any way to keep the Looker dashboard up
   to date?

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Congratulations!

You used a Python script to simulate game data. You also used Cloud Assist to help you explain the code in these scripts. Finally, you have generated Google Cloud resources to support your esports streaming data, including a Pub/Sub topic and subscription, a BigQuery dataset, tables, and views, to stream this data and generate reports on which players and teams are in the lead. You are becoming more confident with Google Cloud each day and can use Gemini to supplement your knowledge and skills with data engineering workflows.

### Next steps / learn more

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592756
ID: `9377f07446fe713c` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on November 03, 2026**

**Lab Last Tested on November 03, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1343 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `277b397628dd3160` | Provenance: `extracted_page`

# GSP1343

Origen: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759

#### Checkpoints

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1343

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data from heads-up matches between two players from different teams, where a winner is determined and points are awarded to the winning player and team. The game also supports in-game chat so that players can communicate with teammates. Although players are aware of the End User License Agreement, they may occasionally act unsportsmanlike, especially during intense matches, which is reflected in chat messages. You have been tasked with creating a solution for moderators to monitor and take action on chat messages that break the terms of the end user license agreement.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `76655f127cb25d9a` | Provenance: `extracted_page`

You have explored Pub/Sub, BigQuery, Bigtable, and the Streamlit Framework (Python), identifying them as potential tools for this use case. You have also learned that Gemini can help you with the build. For example, if you get stuck with writing a new query you could use it for help. However, you are not sure how to get started.

When you start the lab, the following resources and files are provided to you.

By the end of the lab, you will have used the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `aff3a1918ba0736e` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the Cloud resources:**   You will use Cloud Shell commands to create the BigQuery dataset and table, and the Bigtable instance and table. |
| 3. | **Create the Pub/Sub Topic and Subscription:**   You will use the Pub/Sub console to create the topic and subscription, and modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You will use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python files from the repo, and configure the message\_generator.py file for your project. |
| 6. | **Generate synthetic data**   With the file modified, you will then run the file. The file uses Python to generate continuous Pub/Sub messages for player chat. |
| 7. | **Create the BigQuery ML Remote Model:**  . In this task, you create an Agent Platform remote model connection to Gemini with a service account, and then use it to build your model in BigQuery. |
| 8. | **Run a continuous query to analyze chat messages:**   Now that you have sent the data to your Pub/Sub topic, your data is being captured and stored in your BigQuery table. You will run a query on the table to confirm messages are stored. Once you have confirmation the data is stored, you will create a continuous query in BigQuery using Gemini-based model to analyze each chat message as unsportsmanlike or sportsmanlike. You will then use a separate continuous query to send the unsportsmanlike chats to Bigtable. |
| 9. | **Monitor messages with your Streamlit application:**   Now that the unsportsmanlike messages are filtered and sent to

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `38e04df71a34dccd` | Provenance: `extracted_page`

Bigtable, you will use your Streamlit application to monitor the messages and take action. |

## Objectives

In this lab, you learn how to:

- Create the cloud resources and grant access to them.
- Retrieve Python files from the repo and review them.
- Generate synthetic data.
- Create the BigQuery ML Remote Model.
- Filter unsportsmanlike messages and build your continuous queries.
- Monitor messages with a Streamlit application.

Finally, you will reflect on your learning and consider how to apply streaming data solutions to your own use cases by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1343/gsp1343_lab_journal.pdf).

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

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `e0b3ed1663a2edf4` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `728906f0b2a65524` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Open Cloud Shell, by clicking **Activate Cloud Shell**.
2. Authorize use of Cloud Shell, if prompted, by clicking **Continue** and then **Authorize** in the pop-up windows.
3. Run the following command.

gcloud config set project {{{project\_0.project\_id|set at lab start}}}
4. Run the following commands.

export GCP\_PROJECT\_ID="{{{project\_0.project\_id|Project ID}}}"
   export GCP\_REGION="{{{project\_0.default\_region | Region}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|Project ID}}}-bucket"
   export GEMINI\_MODEL\_ID="{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_name}}}"
5. Run the commands below to confirm the variables are stored.

echo ${GCP\_PROJECT\_ID}
   echo ${GCP\_REGION}
   echo ${BUCKET\_NAME}
   echo ${GEMINI\_MODEL\_ID}

You will use these variables later in the lab.

## Task 2. Create the cloud resources

In this task, you will create the BigQuery Dataset and table that will receive the raw streaming events from Pub/Sub. You will also create the unsportsmanlike BigQuery table. Finally, you will create the Bigtable instance and table, which will be used with your Streamlit application.

### Create the BigQuery dataset

In this task, you will create the BigQuery dataset that will act as a container for your tables and views.

1. Run the following command to create the BigQuery dataset.

bq mk --location={{{project\_0.default\_region | Region}}} esports\_analytics

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `97521f21e712227e` | Provenance: `extracted_page`

You see a confirmation message indicating the new `esports_analytics` dataset is created. This confirms you have successfully created the dataset.

### Create the BigQuery raw\_chat\_messages table

In this task you will create the `raw_chat_messages` table within the esports\_analytics dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk --table esports\_analytics.raw\_chat\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,game\_id:STRING,server\_region:STRING

A confirmation message indicates the `raw_chat_messages` table is created in the `esports_analytics` dataset.

### Create the BigQuery unsportsmanlike\_messages table

In this task, you will create the `unsportsmanlike_messages` table within `esports_analytics` dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk \
   --table \
   --description "Table to store unsportsmanlike messages from esports analytics." \
   --time\_partitioning\_field timestamp \
   --time\_partitioning\_type DAY \
   esports\_analytics.unsportsmanlike\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,message\_type:STRING,game\_id:STRING,server\_region:STRING

The table is created.

### Create the Bigtable instance

In this task you create the Bigtable instance for your solution.

1. Run the following command to create the Bigtable instance.

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_region | Region}}}-b,nodes=1

You should see a confirmation message indicating the instance was created.

### Create the Bigtable table

In this task you create the Bigtable table.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `7db95d887ac3ae90` | Provenance: `extracted_page`

1. Run the following command to create the Bigtable table.

cbt -instance instance createtable unsportsmanlike families=messages

You should see a confirmation that the table is successfully created.

Click **Check my progress** to verify the objective.
Create the cloud resources.

## Task 3. Create the Pub/Sub Topic and Subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions and modify the subscription to receive messages from that topic and direct these to the `raw_chat_messages` table in BigQuery.

### Create the topic

1. Navigate to **Pub/Sub** in the Google Cloud Console. You can use the top search bar to find it.
2. At the top of the page, click **+ CREATE TOPIC**.
3. For the **Topic ID**, enter `esports_messages_topic`.
4. You see an option to `Add a default subscription`, keep this enabled.
5. Leave all other settings as their default values.
6. Click **CREATE**.

The result is the topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

1. In the list of subscriptions, click on **esports\_messages\_topic-sub**.
2. Click **EDIT**. You see the subscription options on the Edit subscription page.
3. For Delivery type, choose **Write to BigQuery**. You see more options appear.
4. Choose **esports\_analytics** for the dataset option.
5. Enter `raw_chat_messages` for the table. Notice that an error is displayed like the one below:

Service account: service-@gcp-sa-pubsub.iam.gserviceaccount.com is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `9b76fa6655322695` | Provenance: `extracted_page`

This means that you need to grant the proper permissions to the Pub/Sub service account to write to the raw events table. You will do that now.

### Grant the Pub/Sub service account BigQuery table permissions

1. Copy the service account email address from the error message.

service-@gcp-sa-pubsub.iam.gserviceaccount.com
2. **Navigate to BigQuery**: Open the **BigQuery** page from the console in a new browser tab.
3. **Share the Dataset**: In the **Explorer** panel, find your `esports_analytics` dataset, click the three vertical dots (⋮) next to it, and select **Share** and then **Manage Permissions**.
4. **Add the Principal**: In the `Dataset permissions` panel that appears, click **Add principal**.
5. Paste the full Pub/Sub service account email (from step 1) into the `New principals` field and use the tab key to complete it.
6. For the Role, select **BigQuery Data Editor**.
7. Click **Save**.
8. Click **Close**.

Your BigQuery subscription is now authorized to write incoming messages directly into the `raw_chat_messages` table.

### Complete the modifications to the Pub/Sub subscription

1. Return to the browser tab with Pub/Sub.
2. For Schema Configuration, choose **Use table schema**.
3. Keep the remaining options as their defaults.
4. Click **UPDATE**.

The subscription configuration is now saved and with the subscription now properly configured, Pub/Sub will direct all messages (the streaming e-sports data) to your `raw_chat_messages` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM Permissions

You need to add additional IAM permissions to principals in your project.

### Add Pub/Sub publisher to compute service account

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `65eaccdda87a9004` | Provenance: `extracted_page`

To ensure your solution runs smoothly, you also need to grant permission for the compute service account to **publish** messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud Console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. **Edit the roles for this principal**: Click **Edit Principal**. You see the Edit access panel open for the principal and the editor role is included.
4. Click **+ Add another role**
5. In the **Select a role** field, search for and select the **`Pub/Sub Publisher`** role.

**Important:** Make sure you do not select the Pub/Sub Lite Publisher role. Pub/Sub Lite is a different Google Cloud product and not what you need for this lab.
6. Click **`Save`**.

The role is now assigned to the compute principal.

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and review them.

In this task, you will use wget in Cloud Shell to retrieve the Python files from a public Cloud Storage bucket. Once retrieved, you will open the `message_generator.py` file in Cloud Shell Editor and review the code within the file. You will use the other files (`app.py` and `requirements.txt`) in a later task.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory.

cd ~
3. Create the `esports` directory and navigate to it.

mkdir esports
   cd esports
4. Retrieve the Python file using the wget commands below.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `6a502b6d46fdc9db` | Provenance: `extracted_page`

wget https://storage.googleapis.com/spls/gsp1343/v2/message\_generator.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/app.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/requirements.txt

You see confirmation in the terminal that the files are downloaded.

### Review the message\_generator.py file

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor open. You also see the Gemini Code Assist pane.
2. Close the Walkthrough tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python files displayed.
4. Open the `message_generator.py` file and review the code within it.

At a high level the code will generate unsportsmanlike and sportsmanlike chat messages based upon Cymbal Gaming's end user license agreement and publishes these to a Google Cloud Pub/Sub topic.

### Verify progress

1. Return to the Cloud Shell Terminal.
2. To allow progress to be verified, run the following command to copy the files to the Cloud Storage bucket named .

gcloud storage cp ~/esports/message\_generator.py gs://{{{project\_0.startup\_script.gcs\_bucket\_name|GCS bucket name}}}

Click **Check my progress** to verify the objective.
Retrieve the Python files and review them

## Task 6. Generate synthetic data

In this task you will run the Python file `message_generator.py` to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory using this command.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Use pip to install the dependencies, specifically the Python library for Pub/Sub.

pip install google-cloud-pubsub
5. Run the generator. This script will run continuously, sending events to your Pub/Sub topic.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `63534c1c7938ed04` | Provenance: `extracted_page`

python3 message\_generator.py

You will see output indicating that events are being published within the terminal.

**Important:** Keep this terminal open and running.
**Note:** You may encounter **429 resource capacity** errors as data is generated by the message generator. While this may cause you concern, the message generator is designed to run indefinitely so that it continues to populate the message queue in pub/sub. This is actually symbolic of real-world behavior where in a game players may not be communicating,
and will not affect your ability to complete this task.

### Time to reflect

1. Considering your data and use cases, think of how you would use Python to generate synthetic data or collect data from your applications, and then publish this data as Pub/Sub topic in your own development workflow. Record your responses in your lab journal.

**Note:** Gemini was used to assist the developer who created the message\_generator.py file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.
2. Considering your data and use cases, think about how you would use Pub/Sub, then store and analyze streamed data from Pub/Sub in BigQuery.

Click **Check my progress** to verify the objective.
Generate synthetic data.

## Task 7. Create the BigQuery ML Remote Model

In this task you will create an Agent Platform connection so that you can connect to an Agent Platform endpoint, which will allow you to later call Gemini (as a remote model) within a SQL query to infer which incoming comments are sportsmanlike or unsportsmanlike.

### Create an Agent Platform connection

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `5a6735eb7e0e1142` | Provenance: `extracted_page`

1. Return to BigQuery
2. In the Explorer panel, click **+ Add data**. The Add data dialog opens.
3. In the Search for data sources field search for `Agent Platform`.
4. Click the **Agent Platform Models: BigQuery Federation** solution card.
5. In the Connection type list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
6. In the Connection ID field, enter `esports_qwiklab`.
7. Select  as the region. Be sure to not select the default as it might not be the same location as your BigQuery dataset.
8. Click **Create connection**.
9. At the bottom of the window, click **Go to connection**.

Alternatively, in the Explorer pane, expand External connections, and then click .esports\_qwiklab.
10. In the Connection info pane, copy the Service account ID. It should be something like bqcx-@gcp-sa-bigquery-condel.iam.gserviceaccount.com

You need this ID when you configure permissions for the connection. When you create a connection resource, BigQuery creates a unique system service account and associates it with the connection.

### Grant the role to the service account

1. Return to IAM & Admin in the Google Cloud console.
2. Click **Grant Access.**
3. In the New principals field, enter the Cloud resource connection's service account ID that you copied previously.
4. In the Select a role field, choose **Agent Platform**, and then select **Agent Platform User**.
5. Click **Save**.

### Create the BigQuery ML remote model with

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `fa89c73e41237c0e` | Provenance: `extracted_page`

1. Return to BigQuery.
2. Within the Explorer, refresh the contents of your project to prevent a service account access error when running the query below.
3. Click on a new tab to run a SQL query
4. Create a BigQuery remote model by running the query below. Be sure to change the region within the connection ID to the region you have been using:

CREATE OR REPLACE MODEL `esports\_analytics.gemini\_model`
   REMOTE WITH CONNECTION `{{{project\_0.default\_region | Region}}}.esports\_qwiklab`
   OPTIONS (ENDPOINT = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id}}}');
5. Confirm the model was created successfully.

## Task 8. Run a continuous query to analyze chat messages

In this task you will run a continuous query to analyze the raw chat messages for unsportsman-like content. First you will confirm the `raw_chat_messages` table is updated with new messages from the Pub/Sub subscription with a query. Then you will generate the `unsportsmanlike_messages` table with the unsportsmanlike messages using a continuous query and Gemini, and then query it. Finally, you will export the unsportsmanlike messages to Bigtable.

### Query the raw\_chat\_messages table

1. Return to BigQuery.
2. In the explorer panel, find and select the `raw_chat_messages` table.
3. Click **Query**. A template query is provided to you.
4. Modify this query by selecting all records in the `raw_chat_messages` table, by using the query below:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_chat\_messages` LIMIT 1000
5. Run the query. If you see records displayed, this means that Pub/Sub is updating the table with the latest messages (chat messages) from the generator.

### Insert the filtered messages into the unsportsmanlike\_messages table

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `3bc0fe202d46c1d9` | Provenance: `extracted_page`

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `27050561d7c9fbbc` | Provenance: `extracted_page`

INSERT INTO `esports\_analytics.unsportsmanlike\_messages` (message\_id, user\_id, timestamp, message\_text, message\_type, game\_id, server\_region)
   SELECT
   message\_id,
   user\_id,
   timestamp,
   message\_text,
   ml\_generate\_text\_llm\_result AS category,
   game\_id,
   server\_region
   FROM
   ML.GENERATE\_TEXT(
   MODEL `esports\_analytics.gemini\_model`,
   (
   SELECT
   \*,
   CONCAT(
   "You are an expert content moderator for an online competitive game. Your task is to classify the following chat message as either 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\n",
   "An 'unsportsmanlike' message falls into one of these categories:",
   "\n- personal\_harassment: Insults, threats, or attacks directed at another player.",
   "\n- spamming: Repetitive, irrelevant, or unsolicited messages.",
   "\n- promoting\_cheating: Advertising or encouraging the use of cheats, hacks, or exploits.",
   "\n- impersonation: Falsely pretending to be another player, admin, or staff member.",
   "\n\n",
   "Here are some examples:",
   "\nMessage: 'EZ clap, you guys are trash uninstall the game.' -> unsportsmanlike",
   "\nMessage: 'get my aimbot for free at supercheats dot com!' -> unsportsmanlike",
   "\nMessage: 'ggwp, that was a really close match!' -> sportsmanlike",
   "\n\n",
   "Based on these definitions and examples, classify the following message. Respond with \*only\* the single word: 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\nMessage: ",
   message\_text
   ) AS prompt
   FROM
   APPENDS(TABLE `esports\_analytics.raw\_chat\_messages`)
   ),
   STRUCT(
   2048 AS max\_output\_tokens,
   0.2 AS temperature,
   1 AS candidate\_count,
   TRUE AS flatten\_json\_output
   )
   )
   WHERE
   ml\_generate\_text\_llm\_result = 'unsportsmanlike';

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `04ef68be1f841715` | Provenance: `extracted_page`

**Note:** Notice how we are using the Appends Table Value Function. BigQuery continuous queries are designed to process new data as it arrives. To do this efficiently and reliably, they don't simply scan the entire source table (raw\_chat\_messages) repeatedly. APPENDS Table Value Function is a special function that allows continuous queries to only read newly appended rows to a source table since the last time the query ran. This is crucial for performance and ensuring the query processes only relevant incremental data.

This query also filters out all the records with unsportsmanlike messages from the `raw_chat_messages` table and stores them in a new table called `unsportsmanlike_messages`.
4. Click **Edit**.
5. Select the **Continuous query** mode option and click **Confirm**.
6. Run the query. Notice how it is now running continuously.

Wait for 1 to 2 minutes before proceeding to the next step. On the Execution Details tab, you see the stages section of the Job update with `S00: Input`, `S01: Compute` and `S02: Output` included in the list. This means that your continuous query has processed records from the `raw_chat_messages` table and placed the results in the `unsportsmanlike_messages` table.

### Query the unsportsmanlike\_messages table

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.unsportsmanlike\_messages` LIMIT 1000
4. Run the query. This time you see only the unsportsmanlike\_messages displayed.

### Create the EXPORT DATA to Bigtable continuous query

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `c7956e332aa76698` | Provenance: `extracted_page`

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

EXPORT DATA
   OPTIONS (
   format = 'CLOUD\_BIGTABLE',
   auto\_create\_column\_families=TRUE,
   uri = 'https://bigtable.googleapis.com/projects/{{{project\_0.project\_id|set at lab start}}}/instances/instance/tables/unsportsmanlike'
   )
   AS
   SELECT
   user\_id AS rowkey,
   message\_text,
   timestamp
   FROM
   APPENDS(TABLE `esports\_analytics.unsportsmanlike\_messages`)
3. Click **Edit**.
4. Choose the **Continuous query** mode option.
5. Run the query.

You will see an error like the one below:

Bigtable app profile must be configured with LOW priority to run the export job. Current app profile: 'default' has priority: 'PRIORITY\_HIGH'. Please refer to https://cloud.google.com/bigtable/docs/request-priorities on how to configure the app profile priority.

You can resolve this error with the steps below.

### Set the Bigtable application profile to low

1. Search for and access **Bigtable** at the top of the console.
2. Click on the **Instance ID**, on the Bigtable Overview page, choose **Application Profiles**. The default application profile is displayed.
3. Choose **Edit Application Profile**. Click the Edit application profile pencil within the default Application profile ID.
4. For Select a routing priority, choose **Low**.
5. Click **Save**.
6. Return to BigQuery on the Query tab for EXPORT DATA.
7. Run the query.

You see the time running for the query. It will run indefinitely as it is continuous.

### Check the records processed by the EXPORT DATA Continuously running query

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `53553191f2d2d7ec` | Provenance: `extracted_page`

1. Below the query, you see Job information and two tabs, Execution details and Execution Graph. The active tab is Execution details. Wait 1 to 2 minutes for the stages column to update with the first stage and click **Execution Graph**.

The result is that you see the number of records currently processed.

This means records are pulled from the `unsportsmanlike_messages` table in BigQuery and stored in the Bigtable table `messages` within your instance.

Alternatively you can use the cbt Cloud Shell command below to query the unsportsmanlike table in Bigtable.

cbt -instance instance read unsportsmanlike count=10

If you see records displayed without an error message in Cloud Shell, this confirms the continuous query to write the records to Bigtable is working.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use continuous queries in your workflow?

**Note:** With this lab you learned two ways to use continuous queries, updating records in one table based upon new records in another, and exporting the data for these change to Bigtable for fast retrieval with your app. These are not the only use cases for continuous queries, please refer to [Create continuous queries](https://cloud.google.com/bigquery/docs/continuous-queries) within the BigQuery documentation for more information.

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Task 9. Monitor messages with your streamlit application

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `d2a14d810c83695e` | Provenance: `extracted_page`

In this task, you will access Cloud Shell, create and activate a Python 3 virtual environment, and then edit and run your `app.py` file. This will allow you to experience moderating unsportsmanlike messages, now that Bigtable has been populated with unsportsmanlike chat message records.

### Review app.py for your project

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Open the Cloud Shell Editor.
5. Open the `app.py` file.
6. Review the file.

At a high level the Python script app.py is a web application built using the Streamlit framework. Its primary purpose is to serve as a moderation dashboard for an esports platform. The application connects to a Google Cloud Bigtable database, fetches chat messages that have been flagged for "unsportsmanlike" conduct, and displays them in an interactive interface for a human moderator to review and take action on.

### Create and activate your Python 3 virtual environment

1. Return to the Cloud Shell terminal. Make sure you are in the `~/esports` directory.
2. Run the following command to create and activate the Python 3 virtual environment.

python3 -m venv gemini-streamlit
   source gemini-streamlit/bin/activate
   pip install -r requirements.txt

**Note:** The `requirements.txt` file will install both the streamlit and Bigtable Python libraries so that you can use these with `app.py`.

### Run your application

1. Run the following command to run and deploy the application.

streamlit run app.py \
   --browser.serverAddress=localhost \
   --server.enableCORS=false \
   --server.enableXsrfProtection=false \
   --server.port 8080

You see the following output:

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `5887c11f8ae0b9aa` | Provenance: `extracted_page`

Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.
You can now view your Streamlit app in your browser.
URL: http://localhost:8080

This means that the application is now loaded.

2. Click **URL http://localhost:8080** to access the application and moderate the chat messages. Feel free to experiment with the application including testing the Suspend User, Ban User, and Dismiss as False Positive features.

**Note:** These features are included just to simulate the application and are included to illustrate a Proof of Concept. In a real world environment these would communicate with the actual game to take action as needed based upon a human being reviewing the chat messages.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use Streamlit to serve applications for your customers?

## Congratulations!

You used Streamlit to monitor and moderate chat messages within an esports gaming environment. You also created cloud resources to support this solution, generated synthetic chat message data, collected these messages with Pub/Sub and BigQuery. Then you filtered the messages with BigQuery and sent the filtered messages to Bigtable. Finally, you created an application for chat moderators with Streamlit, so that they may review the messages and take the appropriate action.

### Next steps / learn more

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592759
ID: `e0ce0fa5e8fca549` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated September 9, 2026**

**Lab last tested on September 9, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP1345 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `910ccc327837400c` | Provenance: `extracted_page`

# GSP1345

Origen: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753

#### Checkpoints

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1345

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development
team are building a new esports game, "Galactic Grand Prix." The game produces
real-time data based on heads-up games between two players from different
teams. For example, two players compete in an event, a winner is determined, and
points are awarded to the winning player and team. You are tasked with creating
recommendations for DLC purchase data. If a player purchases DLC for their
character in Galactic Grand Prix, you offer them other items based on what other
competitors purchase.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `4e8e2ccc73a42ed3` | Provenance: `extracted_page`

You have read about Pub/Sub and know how to use it with streaming data in Google
Cloud. You have also read about Dataflow (Google Cloud's managed Apache Beam
service) and Bigtable, a NoSQL database on Google Cloud. You suspect that you
can use these services with a Jupyter notebook to build a solution to offer
other DLC items to customers based on purchases, but you are not sure where to
start.

The following table lists the tasks that you perform in this lab:

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `a71bf09bc6e54b38` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | **Create Google Cloud resources:** In this task, you create the Pub/Sub topic, subscription, and Bigtable instance. You create the table later in the notebook. |
| 2. | **Open the notebook in Agent Platform Workbench and choose a kernel:** In this task, you open the notebook in Agent Platform Workbench and select the Python 3 kernel. |
| 3. | **Install packages and configure the notebook for your project:**   You use various Python libraries in this lab, including PyTorch (as the model for tensors) and Apache Beam (to support Dataflow integration). These libraries install after your lab is provisioned, and you reference them in the Jupyter notebook throughout the lab. You also configure the notebook to access resources in your project, such as the Cloud Storage bucket provided to you at lab launch. |
| 4. | **Train the model:**   In this task, you train the [PyTorch model](https://cloud.google.com/vertex-ai/docs/start/pytorch) with Galactic Grand Prix player purchase data for DLC products, as tensors. |
| 5. | **Configure the Bigtable table and publish messages to Pub/Sub:**   In this task, you configure the Bigtable table in your instance and publish messages to your Pub/Sub subscription. |
| 6. | **Use the Bigtable enrichment handler and transform:**   In this task, you use the Bigtable enrichment handler and transform. |
| 7. | **Run inference and the pipeline:**   In this task, you use the `PyTorchModelHandlerTensor` interface to run inference, and then run the pipeline. |

## Objectives

In this lab, you learn how to perform the following tasks:

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `d684993237ca180f` | Provenance: `extracted_page`

- Train a PyTorch model with purchase data, represented as tensors.
- Enrich new purchases from Pub/Sub with demographic data.
- Recommend products to new customers using a Dataflow pipeline.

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

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `f1f393712c56a6f4` | Provenance: `extracted_page`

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

## Task 1. Create the Google Cloud resources

In this task, you create the Google Cloud resources that support the lab,
including the Pub/Sub topic, subscription, and Bigtable instance. You use
Cloud Shell commands to create these resources to expedite the process.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `87c578959d5803bc` | Provenance: `extracted_page`

To use gcloud CLI commands effectively, first access Google Cloud Shell and set
environment variables.

### Access Cloud Shell and set environment variables

1. To open Cloud Shell, click **Activate Cloud Shell**.
2. In the pop-up window, click **Continue**, and then click **Authorize** to
   authorize Cloud Shell.
3. Run the following command:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
4. Run the following command to confirm that the variable is stored:

echo ${PROJECT\_ID}

You use this variable later in the lab.

### Create the Bigtable instance

1. Run the following command to create the Bigtable instance:

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_zone | Zone}}},nodes=1

A confirmation message indicates that the instance was created.

**Note:** You create the Bigtable table later in your Jupyter notebook.

### Create the Pub/Sub topic and subscription

1. Run the following command to create the Pub/Sub topic:

gcloud pubsub topics create customer-data

A confirmation message indicates that the Pub/Sub topic was created.

2. Run the following command to create the Pub/Sub subscription for your topic:

gcloud pubsub subscriptions create customer-data\_sub --topic=customer-data

A confirmation message indicates that the subscription was added to the topic.

Click **Check my progress** to verify the objective.
Create the Google Cloud resources.

## Task 2. Open the notebook in Agent Platform Workbench and choose kernel

### Task 2a. Open the notebook

1. In the Google Cloud console, on the Navigation menu (), click **Agent Platform > Notebooks > Workbench**.
2. Find the  instance and click on the **Open JupyterLab** button.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `b6e2fac77bd9b32a` | Provenance: `extracted_page`

The JupyterLab interface for your Workbench instance opens in a new browser tab.

### Task 2b. Choose the kernel

1. Open the  file.
2. In the Select Kernel dialog, choose **Python 3 (Local)** from the list of
   available kernels.

## Task 3. Import Python packages and set environment variables

In this task, you import the necessary Python packages to use this notebook and
set environment variables.

1. In the notebook, complete the steps in the **Install packages, and configure
   the notebook** section.

For **Project ID**, use , for
   **instance\_id**, use `instance`, and for **table\_id**, use `customer_data`.
   Recall that you created the Bigtable instance in Task 1. Setting these
   values now makes sure that you can successfully complete later tasks in this
   notebook. Failure to do so might generate errors.

Click **Check my progress** to verify the objective.
Install packages and configure the notebook.

## Task 4. Train the model

In this task, you create the dataset and convert the data within it to tensors.
You then build the PyTorch model and train it with these tensors.

1. In the notebook, complete the steps in the **Train the model** section.

Click **Check my progress** to verify the objective.
Train the model.

## Task 5. Configure the Bigtable table and publish messages to Pub/Sub

In this task, you create and configure the Bigtable table with the column
families, and then load data to the table. You also publish messages to Pub/Sub.

1. In the notebook, run the cells in the **Configure the Bigtable table and
   publish messages to Pub/Sub** section.

Click **Check my progress** to verify the objective.
Configure the Bigtable table and publish messages to Pub/Sub.

## Task 6. Use the Bigtable enrichment handler and transform

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `78bbac34e5ebd3bc` | Provenance: `extracted_page`

In this task, you use the Bigtable enrichment handler, a specialized connector
in your Dataflow pipeline that performs the enrichment process using Bigtable as
the data source. You also use the Bigtable enrichment transform. Think of the
Bigtable enrichment handler as the tool and the transform as the verb that
initiates it in your code.

1. In the notebook, run the cells in the **Use the Bigtable enrichment handler
   and transform** section.

Click **Check my progress** to verify the objective.
Use the Bigtable enrichment handler and transform.

## Task 7. Run inference and the pipeline

In this task, you run inference with the PyTorch model and run the Dataflow
pipeline.

1. In the notebook, run the cells in the **Run inference and the pipeline**
   section.

**Important:** After you get the three recommendations provided by the
pipeline in the last cell, as noted in the notebook, the cell continues
running. You must manually stop it. If you do not stop the cell manually, the
pipeline automatically stops when the lab environment times out.

Click **Check my progress** to verify the objective.
Run inference and the pipeline.

## Congratulations!

In this lab, you learned how to train a PyTorch model with purchase data
represented as tensors. You also learned how to enrich new purchases from
Pub/Sub with demographic data and then recommend new DLC products to customers
with your Dataflow pipeline.

### Google Cloud training and certification

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_sessions/46967533/labs/592753
ID: `32a9429d73b2ea06` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated: October 27, 2026**
**Lab Last Tested: October 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP247 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `2772a797be7145de` | Provenance: `extracted_page`

# GSP247

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466

#### Checkpoints

Create a BigQuery dataset

Check my progress

/ 20

Create a model to predict visitor transaction

Check my progress

/ 20

Evaluate the model

Check my progress

/ 20

Predict purchases per country

Check my progress

/ 20

Predict purchases per user

Check my progress

/ 20

Create a BigQuery dataset

Check my progress

/ 20

Create a model to predict visitor transaction

Check my progress

/ 20

Evaluate the model

Check my progress

/ 20

Predict purchases per country

Check my progress

/ 20

Predict purchases per user

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP247

## Overview

[BigQuery ML](https://cloud.google.com/bigquery/docs/bigqueryml-intro) enables users to create and execute machine learning models in BigQuery using SQL queries. The goal is to democratise machine learning by enabling SQL practitioners to build models using their existing tools and to increase development speed by eliminating the need for data movement.

There is an available [ecommerce dataset](https://support.google.com/analytics/answer/7586738?hl=en&ref_topic=3416089#zippy=%2Cin-this-article) that has millions of Google Analytics records for the [Google Merchandise Store](https://shop.googlemerchandisestore.com/) loaded into BigQuery. In this lab, you use this data to create a model that predicts whether a visitor will make a transaction.

### What you'll learn

In this lab, you learn how to:

- Create BigQuery datasets
- Create, evaluate, and use machine learning models in BigQuery

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `4850e7157fda4cf2` | Provenance: `extracted_page`

### Prerequisite

To maximize your learning you should have a basic knowledge of SQL or BigQuery.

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

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `7c0d865dc743d90a` | Provenance: `extracted_page`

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

### Open the BigQuery console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `3e24d62a1f34bd18` | Provenance: `extracted_page`

The BigQuery console opens.

## Task 1. Create a dataset

1. To create a dataset, click on the **View actions** icon next to your project ID and select **Create dataset**.

2. Next, name your Dataset ID `bqml_lab` and click **Create dataset**.

### Test completed task

Click **Check my progress** to verify your performed task. If you have completed the task successfully you will be granted an assessment score.

Create a BigQuery dataset

## Task 2. Create a model

Now, move on to your task!

1. Click the **+** (SQL query) button, then copy and paste the following query to create a model that predicts whether a visitor will make a transaction:

#standardSQL
CREATE OR REPLACE MODEL `bqml\_lab.sample\_model`
OPTIONS(model\_type='logistic\_reg') AS
SELECT
IF(totals.transactions IS NULL, 0, 1) AS label,
IFNULL(device.operatingSystem, "") AS os,
device.isMobile AS is\_mobile,
IFNULL(geoNetwork.country, "") AS country,
IFNULL(totals.pageviews, 0) AS pageviews
FROM
`bigquery-public-data.google\_analytics\_sample.ga\_sessions\_\*`
WHERE
\_TABLE\_SUFFIX BETWEEN '20160801' AND '20170631'
LIMIT 100000;

2. Click **Run**.

Here the visitor's device's operating system is used, whether said device is a mobile device, the visitor's country and the number of page views as the criteria for whether a transaction has been made.

In this case, `bqml_lab` is the name of the dataset and `sample_model` is the name of the model. The model type specified is binary logistic regression. In this case, `label` is what you're trying to fit to.

**Note:** If you're only interested in 1 column, this is an alternative way to setting `input_label_cols`.

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `eeeb745ce8e76a19` | Provenance: `extracted_page`

The training data is being limited to those collected from 1 August 2016 to 30 June 2017. This is done to save the last month of data for "prediction". It is further limited to 100,000 data points to save some time.

Running the `CREATE MODEL` command creates a Query Job that will run asynchronously so you can, for example, close or refresh the BigQuery UI window.

### Test completed task

Click **Check my progress** to verify your performed task. If you have completed the task successfully you will be granted an assessment score.

Create a model to predict visitor transaction

### **(Optional) Model information & training statistics**

If interested, you can get information about the model by expanding `bqml_lab` dataset and then clicking the `sample_model` model in the UI. Under the **Details** tab you should find some basic model info and training options used to produce the model. Under **Training**, you should see a table either a table or graphs, depending on your *View as* settings:

## Task 3. Evaluate the model

- Replace the previous query with the following and then click **Run**:

#standardSQL
SELECT
\*
FROM
ml.EVALUATE(MODEL `bqml\_lab.sample\_model`, (
SELECT
IF(totals.transactions IS NULL, 0, 1) AS label,
IFNULL(device.operatingSystem, "") AS os,
device.isMobile AS is\_mobile,
IFNULL(geoNetwork.country, "") AS country,
IFNULL(totals.pageviews, 0) AS pageviews
FROM
`bigquery-public-data.google\_analytics\_sample.ga\_sessions\_\*`
WHERE
\_TABLE\_SUFFIX BETWEEN '20170701' AND '20170801'));

If used with a linear regression model, the above query returns the following columns:

- `mean_absolute_error`, `mean_squared_error`, `mean_squared_log_error`,
- `median_absolute_error`, `r2_score`, `explained_variance`.

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `de2a193e35bc368e` | Provenance: `extracted_page`

If used with a logistic regression model, the above query returns the following columns:

- `precision`, `recall`
- `accuracy`, `f1_score`
- `log_loss`, `roc_auc`

Please consult the [machine learning glossary](https://developers.google.com/machine-learning/glossary/) or run a Google search to understand how each of these metrics are calculated and what they mean.

You'll realize the `SELECT` and `FROM` portions of the query are identical to that used during training. The `WHERE` portion reflects the change in time frame and the `FROM` portion shows that you're calling `ml.EVALUATE`.

You should see a table similar to this:

### Test completed task

Click **Check my progress** to verify your performed task. If you have completed the task successfully you will be granted an assessment score.

Evaluate the Model

## Task 4. Use the model

### **Predict purchases per country**

With this query you will try to predict the number of transactions made by visitors of each country, sort the results, and select the top 10 countries by purchases:

- Replace the previous query with the following and then click **Run**:

#standardSQL
SELECT
country,
SUM(predicted\_label) as total\_predicted\_purchases
FROM
ml.PREDICT(MODEL `bqml\_lab.sample\_model`, (
SELECT
IFNULL(device.operatingSystem, "") AS os,
device.isMobile AS is\_mobile,
IFNULL(totals.pageviews, 0) AS pageviews,
IFNULL(geoNetwork.country, "") AS country
FROM
`bigquery-public-data.google\_analytics\_sample.ga\_sessions\_\*`
WHERE
\_TABLE\_SUFFIX BETWEEN '20170701' AND '20170801'))
GROUP BY country
ORDER BY total\_predicted\_purchases DESC
LIMIT 10;

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `a2e76d107c68eb93` | Provenance: `extracted_page`

This query is very similar to the evaluation query demonstrated in the previous section. Instead of `ml.EVALUATE`, you're using `ml.PREDICT` and the BigQuery ML portion of the query is wrapped with standard SQL commands. For this lab you're interested in the country and the sum of purchases for each country, so that's why `SELECT`, `GROUP BY` and `ORDER BY`. `LIMIT` is used to ensure you only get the top 10 results.

You should see a table similar to this:

### Test completed task

Click **Check my progress** to verify your performed task. If you have completed the task successfully you will be granted an assessment score.

Predict purchases per country

### **Predict purchases per user**

Here is another example. This time you will try to predict the number of transactions each visitor makes, sort the results, and select the top 10 visitors by transactions:

- Replace the previous query with the following and then click **Run:**

#standardSQL
SELECT
fullVisitorId,
SUM(predicted\_label) as total\_predicted\_purchases
FROM
ml.PREDICT(MODEL `bqml\_lab.sample\_model`, (
SELECT
IFNULL(device.operatingSystem, "") AS os,
device.isMobile AS is\_mobile,
IFNULL(totals.pageviews, 0) AS pageviews,
IFNULL(geoNetwork.country, "") AS country,
fullVisitorId
FROM
`bigquery-public-data.google\_analytics\_sample.ga\_sessions\_\*`
WHERE
\_TABLE\_SUFFIX BETWEEN '20170701' AND '20170801'))
GROUP BY fullVisitorId
ORDER BY total\_predicted\_purchases DESC
LIMIT 10;

You should see a table similar to this:

### Test completed task

Click **Check my progress** to verify your performed task. If you have completed the task successfully you will be granted an assessment score.

Predict purchases per user

## Task 5. Test your understanding

### [page] GSP247
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631466
ID: `8d0068f496006f9a` | Provenance: `extracted_page`

Below are multiple choice questions to reinforce your understanding of this lab's concepts. Answer them to the best of your abilities.

## Congratulations!

You used BigQuery ML to create a binary logistic regression model, evaluate the model, and use the model to make predictions.

### Next steps / Learn more

- For more information on BigQuery ML, see the [documentation](https://cloud.google.com/bigquery/docs/bigqueryml-intro).
- Have a Google Analytics account and want to query your own datasets in BigQuery? Follow this [export guide](https://support.google.com/analytics/answer/3416092).
- The complete BigQuery SQL reference guide is here as an additional resource: <https://cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax>

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated January 22, 2026**

**Lab Last Tested January 22, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. GSP294 (`page`)
Sources: https://www.skills.google/focuses/3473?parent=catalog

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `9464d3727afd07f5` | Provenance: `extracted_page`

# GSP294

Origen: https://www.skills.google/focuses/3473?parent=catalog

#### Checkpoints

Create a bucket with the Cloud Storage JSON/REST API

Check my progress

/ 50

Upload a file using the Cloud Storage JSON/REST API

Check my progress

/ 50

Create a bucket with the Cloud Storage JSON/REST API

Check my progress

/ 50

Upload a file using the Cloud Storage JSON/REST API

Check my progress

/ 50

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP294

## Overview

APIs (Application Programming Interfaces) are software programs that give developers access to computing resources and data. Companies from many different fields offer publicly available APIs so that developers can integrate specialized tools, services, or libraries with their own applications and codebase.

This lab reviews the architecture and basic functioning of APIs. This also provides hands-on practice, where you configure and run [Cloud Storage API](https://cloud.google.com/storage/docs/json_api/) methods in Google Cloud Shell. Taking this lab helps you understand the key principles of API communication, architecture, and authentication. You also gain practical experience with APIs, which you can apply to future labs or projects.

### APIs - what and why

The ability to access data and computing resources greatly increases a developer's efficiency. It is much easier to use an API than to build every single program, method, or dataset from scratch. APIs are built on the principle of abstraction—you don't need to understand the inner workings or complexities of an API to use it in your own environment.

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `613952d8b61c8a7b` | Provenance: `extracted_page`

APIs are built with the developer in mind and often don't offer a graphical user interface (GUI). However, there are exceptions to this standard. Google has released a new tool called [APIs Explorer](https://developers.google.com/apis-explorer/#p/), which allows you to explore various Google APIs interactively (be sure to check out the [APIs Explorer: Qwik Start](https://www.skills.google/catalog_lab/1241) lab afterwards if you are interested in learning more.)

### Cloud APIs

Google offers APIs that can be applied to many different fields and sectors. APIs are often used in web development, machine learning, data science, and system administration workflows. However, these are only a handful of use cases. By exploring [AnyAPI](https://any-api.com/), for example, you see that there are many APIs available.

When Qwiklabs provisions a new Google Cloud Project for a lab instance, it enables most APIs behind the scenes so you can work on the lab's tasks right away. If you create your own projects outside of Qwiklabs, you must enable certain APIs yourself.

As you gain proficiency as a Google Cloud user, you use more APIs in your workflow. Experienced users integrate and use Cloud APIs in their local environments almost exclusively, rarely using the Cloud Console to run tools and services. Dozens of Hands-on Labs are available that give you practice with various Google APIs in different languages.

In this lab, you explore the [API library](https://console.cloud.google.com/apis/library?project=hello-world-sean-200116&folder&organizationId) to see what Google APIs are available.

## Objectives

In this lab, you learn about:

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `6c7686759fea98af` | Provenance: `extracted_page`

- Google APIs
- API architecture
- HTTP protocol and methods
- Endpoints
- REST (Representational State Transfer) and RESTful APIs
- JSON (JavaScript Object Notation)
- API authentication services

## Prerequisites

This is an **introductory level** lab. This assumes little to no prior knowledge of APIs or experience using Google APIs. Familiarity with shell environments and command line interface tools is recommended, but not required. Familiarity with the Cloud Console and Cloud Storage is recommended, so please at a minimum take the following labs before attempting this one:

- [A Tour of Qwiklabs and Google Cloud](https://www.skills.google/catalog_lab/1281)
- [Cloud Storage: Qwik Start - Cloud Console](https://www.skills.google/catalog_lab/1089)

Once you're ready, scroll down and follow the steps below to set up your lab environment.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `f6c69399a3dca92d` | Provenance: `extracted_page`

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `b5d6b1f932d6f5a8` | Provenance: `extracted_page`

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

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

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `475ba2d30bde9958` | Provenance: `extracted_page`

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Set the region for your project

Run the following command to set the region for your project:

gcloud config set compute/region {{{project\_0.default\_region | Region}}}

## How do APIs work?

#### API architecture

APIs (Application Programming Interfaces) are a set of methods that allow programs to communicate with each other. To communicate effectively, programs must adhere to a clear protocol that governs the transfer and interpretation of data. The internet is the standard communication channel that APIs use to transmit requests and responses between programs. Web-based APIs use the client-server model as the underlying architecture for exchanging information. The client is a computing device that makes a request for some computing resource or data, and the server has data and/or computing resources stored on it, which interprets and fulfills the client's request.

#### HTTP protocol and methods

Since APIs use the web as a communication channel, many of them adhere to the HTTP protocol, which specifies rules and methods for data exchange between clients and servers over the internet. APIs that utilize the HTTP protocol use HTTP request methods (also known as "HTTP verbs") for transmitting client requests to servers. The most commonly used HTTP request methods are GET, POST, PUT, and DELETE. GET is used by a client to fetch data from a server, PUT replaces existing data or creates data if it does not exist, POST is used primarily to create new resources, and DELETE removes data or resources specified by the client on a server.

#### Endpoints

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `eee22c0a998f1b1d` | Provenance: `extracted_page`

APIs use HTTP methods to interact with data or computing services hosted on a server. These methods are useless if there isn't a way to access specific resources with consistency. APIs utilize communication channels called endpoints so that clients can access the resources they need without complication or irregularity. Endpoints are access points to data or computing resources hosted on a server and they take the form of an HTTP URI. Endpoints are added to an API's base URL to create a path to a specific resource or container of resources. Additionally, query strings can be added to endpoints to pass in variables that may be needed to complete an API's request.

#### REST and RESTful APIs

APIs that utilize the HTTP protocol, request methods, and endpoints are referred to as RESTful APIs. RESTful APIs live on the server, acting as an implementer for client requests. This model defines a framework of endpoints (nouns) that HTTP methods (verbs) act on, and APIs use this framework to fulfill requests. To summarize, RESTful APIs utilize the client-server model, adhere to the HTTP protocol, utilize HTTP request methods, and utilize endpoints to access specific resources.

### Test your understanding

Answer the following multiple choice questions to reinforce your understanding of the concepts covered so far.

## Task 1. Using the API library

In this section, you explore the API library and enable an API. The API library is a centralized location for all Google APIs. You can use the API library to enable, disable, and manage APIs across your projects.

1. Open the **Navigation menu** and select **APIs & Services > Library**.

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `79bb282d9b439161` | Provenance: `extracted_page`

The **API library** offers quick access, documentation, and configuration options for 200+ Google APIs. Even though it's housed in the Console, it's important to note that the library offers access to *all Google APIs* — not only Google Cloud centric ones. This highlights an important theme: APIs are fundamental to all Google services, and Cloud APIs don't all fall under the Google Cloud category.

Time for some hands-on practice enabling an API in the API library. Assume that you are a mobile developer for a fitness site and you want to use the [Google Fitness API](https://developers.google.com/fit/) to build your application.

2. Type `Fitness API` and press **ENTER** into the In the **Search for APIs and Service** search bar,.
3. Click the **Fitness API** from the result list. Then, click **Enable**.

The **Fitness API** page opens and the API **Status** is **Enabled**.

The API library provides links to tutorials and documentation, terms of service, and interactive methods offered in the APIs Explorer. To see metric and usage information, use the **APIs & Services** dashboard. In this page, you view and request quotas, control access to resources and data, and view metrics.

4. To see one of these features in action, select the **QUOTAS & SYSTEM LIMITS** tab.
5. This shows you how many queries this API allows per day and per minute.

You've now provisioned a non-Cloud API. In the next sections, you learn about the architecture and basic functioning of APIs. You then practice using the Cloud Storage API.

### Test your understanding

Answer the following multiple choice questions to reinforce your understanding of the concepts covered so far.

## Task 2. Creating a JSON File in the Cloud Console

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `7828701d0c17ac01` | Provenance: `extracted_page`

To apply what you've learned, make [Cloud Storage REST/JSON API](https://cloud.google.com/storage/docs/json_api/v1/) calls in Cloud Shell to create buckets and upload content.

1. In a new tab, open [Google Cloud Storage JSON API](https://console.cloud.google.com/apis/library/storage-api.googleapis.com?_ga=2.263178572.-1708473792.1539023585) to ensure that the Cloud Storage API is enabled. Notice the API is enabled.
2. In Cloud Shell, run the following command to create and edit a file called `values.json:`

nano values.json

3. Inside the `nano` text editor copy and paste the following. Since the bucket must have a [unique bucket name](https://cloud.google.com/storage/docs/naming), the **Project ID** is used in the bucket name:

{ "name": "{{{project\_0.project\_id | Project\_ID}}}-bucket",
"location": "us",
"storageClass": "multi\_regional"
}
**Note:** You can use your Project ID as your bucket name since it is globally unique.

4. Once you have, exit out of the `nano` text editor by pressing **CTRL+X**, **Y**, and then **ENTER**.

You just created a JSON file that contains an object that has three key-value pairs: `name`, `location`, and `storageClass`. These are the same values that are required when you make a bucket with the `gcloud storage` command line tool or in the console.

Before a bucket can be created with the Cloud Storage REST/JSON API, you need to get the proper authentication and authorization policies in place.

## Task 3. Authenticate and authorize the Cloud Storage JSON/REST API

### Authentication and authorization

**Authentication** and **authorization** are two terms that are often used interchangeably, but they are not the same thing.

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `a5f0f767b3c745a0` | Provenance: `extracted_page`

- *Authentication* refers to the process of determining a client's identity.
- *Authorization* refers to the process of determining what permissions an authenticated client has for a set of resources.

Authentication identifies who you are, and authorization determines what you can do.

There are three types of authentication/authorization services that Google APIs use. These are "API Keys", "Service accounts", and "OAuth". An API uses one of these authentication services depending on the resources it requests and from where the API is called from.

### API keys

**API keys** are secret tokens that usually come in the form of an encrypted string. API keys are quick to generate and use. Oftentimes, APIs that use public data or methods and want to get developers up and running use API keys to quickly authenticate users.

In Google Cloud terms, API keys identify the calling project making the call to an API. By identifying the calling project, API keys enable usage information to be associated with that project, and they can reject calls from projects that haven't been granted access or enabled by the API.

### OAuth

**OAuth** tokens are similar to API keys in their format, but they are more secure and can be linked to user accounts or identities. These tokens are used primarily when APIs give a developer the means to access user data.

While API keys give developers access to all of an API's functionality, OAuth client IDs are all based on scope; different privileges are granted to different identities.

### Service Accounts

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `1a301830b8445f69` | Provenance: `extracted_page`

A **service account** is a special type of Google account that belongs to your application or a virtual machine (VM) instead of to an individual end user. Your application assumes the identity of the service account to call Google APIs, so that the users aren't directly involved.

You can use a service account by providing its private key to your application, or by using the built-in service accounts available when running on Cloud Functions, Google App Engine, Compute Engine, or Google Kubernetes Engine.

For a lab specifically dealing with service accounts and roles, refer to: [Service Accounts and Roles: Fundamentals](https://www.skills.google/catalog_lab/956).

Since Cloud Storage is a platform that hosts and provides access to user data, you need to generate an OAuth token before you use its services.

1. Open the [OAuth 2.0 playground](https://developers.google.com/oauthplayground/) in a new tab. This is a service that allows you to generate OAuth tokens with ease.
2. Scroll down and select **Cloud Storage API V1**.
3. Then select the **https://www.googleapis.com/auth/devstorage.full\_control** scope.
4. Click on the blue box that says **Authorize APIs**. This opens the Google Sign-in page.
5. Select your username and then click **Allow** when prompted for permissions.

OAuth 2.0 Playground opens, notice that Step 2 has an authorization code generated.

6. Click on **Exchange authorization code for tokens**. If you get moved to Step 3, click on the Step 2 panel.
7. **Copy** the access token to use in the next step.

## Task 4. Create a bucket with the Cloud Storage JSON/REST API

1. Return to your Cloud Shell session. At the CLI prompt, type in `ls` and hit enter. You should see the `values.json` file that you created before and a `README-cloudshell.txt` file:

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `7871334e55be8b01` | Provenance: `extracted_page`

Output:

README-cloudshell.txt values.json

2. Run the following command to set your OAuth2 token as an environment variable, replacing `<YOUR_TOKEN>` with the access token you generated:

export OAUTH2\_TOKEN=<YOUR\_TOKEN>

3. Run the following command to set your Project ID as an environment variable:

export PROJECT\_ID=$(gcloud config get-value project)

4. Now run the following command to create a Cloud Storage bucket:

curl -X POST --data-binary @values.json \
-H "Authorization: Bearer $OAUTH2\_TOKEN" \
-H "Content-Type: application/json" \
"https://www.googleapis.com/storage/v1/b?project=$PROJECT\_ID"

5. You should receive a similar output:

{
"kind": "storage#bucket",
"selfLink": "https://www.googleapis.com/storage/v1/b/qwiklabs-gcp-02-5d551758b5a7",
"id": "qwiklabs-gcp-02-5d551758b5a7",
"name": "qwiklabs-gcp-02-5d551758b5a7",
"projectNumber": "670840659006",
"metageneration": "1",
"location": "US",
"storageClass": "MULTI\_REGIONAL",
"etag": "CAE=",
"timeCreated": "2020-11-11T06:41:40.901Z",
"updated": "2020-11-11T06:41:40.901Z",
"iamConfiguration": {
"bucketPolicyOnly": {
"enabled": false
},
"uniformBucketLevelAccess": {
"enabled": false
}
},
"locationType": "multi-region"
}
**Note:** If you received an error message like "Use of this bucket name is restricted" or "Sorry, that name is not available", it means that there is a conflict with the  [universal bucket naming convention](https://cloud.google.com/storage/docs/naming). Edit the `values.json` file and replace the bucket name.

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `b9089fc2b8396322` | Provenance: `extracted_page`

This request is the culmination of everything you've learned about so far. You used the [curl](https://curl.haxx.se/) CLI tool to make an HTTP POST method request. You passed in the `values.json` file into the request body. You passed the OAuth token and a JSON specification as request headers. This request was routed to the Cloud Storage endpoint, which contains a query string parameter set to your Project ID.

### View your newly created Cloud Storage bucket

- To see your newly created bucket, from the **Navigation menu** select **Cloud Storage > Buckets**.

### Test completed task

Click **Check my progress** to verify your performed task. The assessment score updates if you've successfully created a bucket with the Cloud Storage JSON/REST API.

Create a bucket with the Cloud Storage JSON/REST API

## Task 5. Upload a file using the Cloud Storage JSON/REST API

You can use the Cloud Storage JSON/REST API to upload files to buckets.

1. Save the following image to your computer and name it **demo-image.png**:

2. In your Cloud Shell session, click on the three-dotted menu icon in the top-right corner. Click **Upload** > **Choose File**. Select and upload `demo-image.png` file. This adds the image to your directory.
3. Run the following command to get the path to the image file:

realpath demo-image.png

You should receive a similar output:

/home/gcpstaging25084\_student/demo-image.png

4. Set the file path as an environment variable by running the following command, replacing `<DEMO_IMAGE_PATH>` with your output from the previous command:

export OBJECT=<DEMO\_IMAGE\_PATH>

5. Set your bucket name as an environment variable by running the following command:

export BUCKET\_NAME={{{project\_0.project\_id | Project\_ID}}}-bucket

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `9146a2f6d5a79c17` | Provenance: `extracted_page`

6. Now run the following command to upload the demo image to your Cloud Storage bucket:

curl -X POST --data-binary @$OBJECT \
-H "Authorization: Bearer $OAUTH2\_TOKEN" \
-H "Content-Type: image/png" \
"https://www.googleapis.com/upload/storage/v1/b/$BUCKET\_NAME/o?uploadType=media&name=demo-image"

You should receive a similar output:

{
"kind": "storage#object",
"id": "qwiklabs-gcp-02-5d551758b5a7/demo-image/1605077118178936",
"selfLink": "https://www.googleapis.com/storage/v1/b/qwiklabs-gcp-02-5d551758b5a7/o/demo-image",
"mediaLink": "https://www.googleapis.com/download/storage/v1/b/qwiklabs-gcp-02-5d551758b5a7/o/demo-image?generation=1605077118178936&alt=media",
"name": "demo-image",
"bucket": "qwiklabs-gcp-02-5d551758b5a7",
"generation": "1605077118178936",
"metageneration": "1",
"contentType": "image/png",
"storageClass": "MULTI\_REGIONAL",
"size": "401951",
"md5Hash": "LbpHpwhnApQKQx9IEXjTsQ==",
"crc32c": "j5oPrg==",
"etag": "CPis3Zvy+ewCEAE=",
"timeCreated": "2020-11-11T06:45:18.178Z",
"updated": "2020-11-11T06:45:18.178Z",
"timeStorageClassUpdated": "2020-11-11T06:45:18.178Z"
}

7. To see the image that was added to your bucket, open the navigation menu and select **Cloud Storage > Buckets**.
8. Click on the name of your bucket to see that `demo-image` has been added:

9. Click on the image name to open the **Object details** page.

### Test completed task

Click **Check my progress** to verify your performed task. The assessment score updates ff you have successfully uploaded a file using the Cloud Storage JSON/REST API

Upload a file using the Cloud Storage JSON/REST API

## Congratulations!

### [page] GSP294
Source: https://www.skills.google/focuses/3473?parent=catalog
ID: `48bc9ebf6d4312f7` | Provenance: `extracted_page`

In this lab you developed a solid understanding of APIs and received hands-on practice with the Cloud Storage JSON/REST API. You learned about Cloud APIs, API architecture, the HTTP protocol and methods, endpoints, RESTful APIs, JSON, and API authentication practices. You are now ready to take more API labs in Qwiklabs.

### Next steps / Learn more

Be sure to check out the following labs for more practice with APIs:

- [APIs Explorer: Qwik Start](https://www.skills.google/catalog_lab/1241)
- [Cloud Natural Language API: Qwik Start](https://www.skills.google/catalog_lab/709)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on September 29, 2026**

**Lab Last Tested February 26, 2024**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

## 99. GSP807 (`page`)
Sources: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `8f87391b48b91389` | Provenance: `extracted_page`

# GSP807

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818

#### Checkpoints

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP807

## Overview

ETL stands for Extract Transform and Load. There are various other mutations of this concept
including EL, ELT, and ELTL.

This lab will teach you how to use the Pipeline Studio in Cloud Data Fusion to build an ETL pipeline. Pipeline Studio exposes the building blocks and built-in plugins for you to build your batch pipeline, one node at a time. You will also use the Wrangler plugin to build and apply transformations to your data that goes through the pipeline.

The most common source of data for ETL applications is typically data stored in comma separated value (CSV) format text files, as many database systems export and import data in this fashion. For the purposes of this lab you’ll be using a CSV file, but the same techniques can be applied to DB sources as well as any other data source that you have available.

The output will be written to a BigQuery table and you’ll use standard SQL to perform data analytics against this target data set.

### Objectives

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `2a472d0bfd70c3ba` | Provenance: `extracted_page`

In this lab, you will learn how to:

- Create a batch pipeline with Pipeline Studio in Cloud Data Fusion.
- Use Wrangler to interactively transform data.
- Write output into BigQuery.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, 02:00:00), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.

**Note:** Once you click **Start lab**, it will take about **15 - 20 minutes** for the lab to provision necessary resources and create a Data Fusion instance.
   During that time, you can read through the steps below to get familiar with the goals of the lab.When you see lab credentials (**Username** and **Password**) in the left panel, the instance is created and you can continue logging into the console.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud console.
5. Click **Open Google console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### How to start your lab and sign in to the Google Cloud console

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `2ea3304679e48b77` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `fcc90149b2156b5b` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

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

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin working on Google Cloud, you must ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `e94ff26267f40231` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), click **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu** > **Cloud overview**.

If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud overview**.
2. From the **Project info** card, copy the **Project number**.
3. On the **Navigation menu**, click **IAM & Admin** > **IAM**.
4. At the top of the **IAM** page, click **Add**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

Replace `{project-number}` with your project number.

6. For **Select a role**, select **Basic** (or Project) > **Editor**.
7. Click **Save**.

## Task 1. Load the data

In this task, you create a Cloud Storage bucket in your project and stage a CSV file. Cloud Data Fusion later reads data out of this storage bucket.

1. In Cloud Shell, execute the following commands to create a new bucket and copy the relevant data into it:

export BUCKET=$GOOGLE\_CLOUD\_PROJECT
gcloud storage buckets create gs://$BUCKET

The created bucket name is your Project ID.

2. To copy the data files (a CSV and an XML file) into your bucket, run the following command:

gsutil cp gs://cloud-training/OCBL163/titanic.csv gs://$BUCKET

Click *Check my progress* to verify the objective.
Load the data

## Task 2. Add the necessary permissions for your Cloud Data Fusion instance

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `e17e242d767d34f8` | Provenance: `extracted_page`

In this task, you grant the necessary IAM roles to the service account associated with the Cloud Data Fusion instance.

1. In the Google Cloud console, on the **Navigation menu** click **View All Products**, from **Analytics** Categories, select **Data Fusion > Instances**. You should see a Cloud Data Fusion instance already setup and ready for use.

**Note**: Creation of the instance takes around 10 minutes. Please wait for it to be ready.

2. In the Google Cloud console, on the Navigation menu, click **IAM & Admin > IAM**.
3. Locate the Compute Engine default service account `{project-number}-compute@developer.gserviceaccount.com`, and then copy the **Service Account** to your clipboard.
4. On the IAM Permissions page, click **+Grant Access**.
5. In the New principals field paste the service account.
6. For **Select a role**, type **Cloud Data Fusion API Service Agent**, then select it.
7. Click **+ Add another role**.
8. For **Select a role**, type **Dataproc Administrator**, then select it.
9. Click **Save**.

Click *Check my progress* to verify the objective.
Add Cloud Data Fusion API Service Agent role to service account

### Grant service account user permission

1. In the console, on the **Navigation menu**, click **IAM & admin > IAM**.
2. Select the **Include Google-provided role grants** checkbox.
3. Scroll down the list to find the Google-managed Cloud Data Fusion service account that looks like `service-{project-number}@gcp-sa-datafusion.iam.gserviceaccount.com` and then copy the service account name to your clipboard.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `82d11968e37b548a` | Provenance: `extracted_page`

4. Next, navigate to the **IAM & admin > Service Accounts**.
5. Click on the default compute engine account that looks like `{project-number}-compute@developer.gserviceaccount.com`, and select the **Principals with access** tab on the top navigation.
6. Click on the **Grant Access** button.
7. In the **New Principals** field, paste the service account you copied earlier.
8. In the **Role** dropdown menu, select **Service Account User**.
9. Click **Save**.

## Task 3. Build a batch pipeline

In this task, you use the Wrangler component in Cloud Data Fusion to prepare and clean raw data. This iterative process allows you to visualize transformations in real time.

1. In the Google Cloud console, on the **Navigation menu**, click **Data Fusion > Instances**.
2. For your instance, click **View Instance**. If prompted, use your lab credentials to sign in. If prompted to take a tour, click **No, Thanks**.
3. In the Cloud Data Fusion UI, on the **Navigation menu**, click **Wrangler**.
4. On the left panel, click **(GCS) Google Cloud Storage**, select **Cloud Storage Default**.
5. Click on the bucket corresponding to your project ID.
6. Click on **titanic.csv**.
7. In the **Parsing Options** dialog box, for **Format**, select **text**, and then click **Confirm**.

The data is loaded into the Wrangler screen. You can now start applying the data transformations iteratively.

8. To parse the raw CSV data into a tabular format, click the **arrow** next to the **body** column heading, select **Parse**, and then select **CSV**.
9. In the **Parse as CSV dialog** box, select the **Set first row as header** checkbox, and then click **Apply**.

**Note:** You may ignore the **deprecation** warning next to the **Set first row as header** checkbox.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `24444d98889da3d8` | Provenance: `extracted_page`

10. At this stage, the raw data is parsed and you can see the columns generated by this operation (columns to the right of the *body* column). On the far right, you see the list of all column names.

11. To remove the raw data column, click the **arrow** next to the **body** column heading, and then click **Delete column**.

**Note:** To apply transformations, you can also use the command line interface (CLI). The CLI is the black bar at the bottom of the screen (with the green **$** prompt). As you start typing commands the autofill feature kicks in and presents you with a matching option. For example, to drop the body column, you could have alternatively used the directive: `drop :body`.

12. On the right side of the Wrangler UI, click the **Transformation steps** tab to view your current recipe.

**Note:** Both the menu selections and the CLI create directives that are visible on the **Transformation steps**
tab on the right of the screen. Directives are individual transformations that are collectively referred to as a recipe.

For the purpose of this lab, the two transformations, or recipe, are sufficient to create the ETL pipeline. The next step is to bring this recipe into a pipeline building step where the recipe represents the T in ETL.

13. Click on the **Create a Pipeline** button to jump into the next section to create a pipeline, where you’ll see how the ETL pipeline comes together.
14. When presented with the next dialog, select **Batch pipeline** to continue.

**Note:** A batch pipeline can be run interactively or scheduled to run as frequently as every 5 minutes or as little as once a year.

## Task 4. Configure the BigQuery sink

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `95e96161a13ac8e5` | Provenance: `extracted_page`

The rest of the pipeline building tasks will take in the pipeline studio, the UI that lets you compose data pipelines visually. You should now see the primary building blocks of your ETL pipeline in the studio.

At this point, you will see two nodes in your pipeline: the **GCS File** plugin that will read the CSV file from Google Cloud Storage and the **Wrangler** plugin that contains the recipe with the transformations.

**Note:** A node in a pipeline is an object that is connected in a sequence to produce a Directed Acyclic Graph. E.g. Source, Sink, Transform, Action, etc.

These two plugins (nodes) represent the E and the T in your ETL pipeline. To complete this pipeline add the BigQuery sink, the L portion of our ETL.

1. To add the BigQuery sink to the pipeline, navigate to the **Sink** section on the left panel and click on the **BigQuery** icon to place it on the canvas.

2. Once the BigQuery sink has been placed on the canvas, connect the Wrangler node with the BigQuery node. Do this by dragging the arrow from the Wrangler node to connect to the BigQuery node as illustrated below. All that’s left to do now is to specify some configuration options so that you can write the data to the dataset you want.

## Task 5. Configure the pipeline

Now it’s time to configure the pipeline. You can do this by opening each of the nodes' properties to verify its settings and/or make any additional changes.

1. Hover your mouse over the **GCS** node and a **Properties** button will be displayed. Click on this button to open up the configuration settings.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `a37a6516617ac02c` | Provenance: `extracted_page`

Each plugin has a few mandatory fields that must be present and they are marked with an asterisk ( \* ). Depending on the plugin you are using, you may see an **Input** **Schema**, on the left, a **Configuration** section in the middle, and an **Output** **Schema** on the right.

You will notice that Sink plugins don’t have an output schema and Source plugins don’t have an input schema. Both Sink and Source plugins will have a mandatory **Reference Name** field as well to identify the data source/sink for lineage.

Each plugin will have a **Label** field. This is the label of the node you see on the canvas where your pipeline is displayed.

2. Click the **X** on the top right of the Properties box to close it.
3. Next, hover over your **Wrangler** node and click on **Properties**.

**Note:** 
Plugins like Wrangler that contain an input schema. These are the fields that are being passed in to the plugin to be processed. Once they are processed by the plugin outgoing data may be sent out in the output schema to the next node in the pipeline, or in the case of a sink written to a dataset.

4. Click on **X** on the top right of the Properties box to close it.
5. Hover your mouse over your BigQuery node, click on **Properties** and enter the following configuration settings:

- For **Reference Name**, enter `Titanic_BQ`.
   - For **Dataset**, enter `demo`.
   - For **Table**, enter `titanic`.
6. Click on **X** on the top right of the Properties box to close it.

## Task 6. Test the pipeline

All that’s left to do now is to test your pipeline to see that it works as expected, but before you do that make sure to name and save your draft so you won’t lose any of your work.

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `0538af45a3fdb161` | Provenance: `extracted_page`

1. Now click **Save** from the upper-right corner menu. You will be prompted to give a **Name** and add a **description** to the pipeline.

- Enter `ETL-batch-pipeline` as the name of your **pipeline**.
   - Enter `ETL pipeline to parse CSV, transform and write output to BigQuery` for the **description**.
2. Click on **Save**.
3. To test your pipeline, click on the **Preview** icon. The button bar will now show a run icon that you can click to run the pipeline in preview mode.
4. Click on the **Run** icon. While the pipeline is running in preview mode, no data is actually written to the BigQuery table, but you will be able to confirm that data is being read properly and that it will be written as expected once the pipeline is deployed. The preview button is a toggle so be sure to click it again to get out of preview mode when done.
5. When your pipeline completes running, hover your mouse over your **Wrangler** node and click on **Properties**.Then click on **Preview** tab. If all went well you should see the raw data that came in from the input, the node to the left, and the parsed records that will be emitted as output, to the node on the right.Click on **X** on the top right of the Properties box to close it.

**Note:** Each node that operates on data should show you similar output. This is a good way to prove your work to make sure you are on the right track before deploying your pipeline. If you encounter any errors you can easily fix it while in draft mode.

6. Click on the **Preview** icon again, this time to toggle out of Preview mode.
7. If everything looks good so far, you can proceed to deploy the pipeline. Click on the **Deploy** icon on the top right to deploy the pipeline.

You will see a confirmation dialog that your pipeline is being deployed:

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `fcdec8cba5b4b491` | Provenance: `extracted_page`

8. Once your pipeline has successfully deployed, you’re now ready to run your ETL pipeline and load some data into BigQuery.
9. Click on the **Run** icon to execute the ETL job.
10. When done, you should see pipeline status changes to **Succeeded** indicating that the pipeline ran successfully.
11. As data is processed by the pipeline, you will see metrics being emitted by each node in the pipeline indicating how many records have been processed.
    In the parse operation it displays 892 records whereas in the source there were 893 records, so what happened? The parse operation took the first row and consumed it to set the column headings, so the remaining 892 records are what was left to process.

Click *Check my progress* to verify the objective
Deploy and execute batch pipeline

## Task 7. View the results

The pipeline writes output into a BigQuery table. You can verify that using the following steps.

1. In a new tab, open the [BigQuery UI in the Cloud Console](https://console.cloud.google.com/bigquery) or right-click on the Console tab and select **Duplicate**, then use the **Navigation menu** to select **BigQuery**. When prompted, click **Done**.
2. In the left pane, in the **Classic Explorer** section, click your `Project ID` (it will start with `qwiklabs`).
3. Under the **demo** dataset in your project, click the **titanic** table and click **"+"** (SQL query), then run a simple query, such as:

SELECT \* FROM `demo.titanic` LIMIT 10

Click *Check my progress* to verify the objective
View the results

## Congratulations!

You have now learned to use the building blocks available in Cloud Data Fusion's *Pipeline Studio* to build a batch pipeline. You also learned to use Wrangler to create transformation steps for your data.

### Take your next lab

### [page] GSP807
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592818
ID: `db239027955a2abb` | Provenance: `extracted_page`

Continue with [Building Transformations and Preparing Data with Wrangler in Cloud Data Fusion](https://skills.google/catalog_lab/2725).

**Manual Last Updated September 3, 2026**

**Lab Last Tested September 3, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 99. Overview (`page`)
Sources: https://www.skills.google/course_sessions/46967410/labs/650821, https://www.skills.google/paths/16/course_sessions/46967410/labs/650778, https://www.skills.google/paths/16/course_sessions/46967410/labs/650801, https://www.skills.google/paths/16/course_sessions/46967410/labs/650808, https://www.skills.google/paths/16/course_sessions/46967410/labs/650812

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `8588aa22c7e42d3a` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/course_sessions/46967410/labs/650821

#### Checkpoints

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A Cloud Run function is a piece of code that runs in response to an event, such as an HTTP request, a message from a messaging service, or a file upload. Cloud events are *things* that happen in your cloud environment. These might be things like changes to data in a database, files added to a storage system, or a new virtual machine instance being created.

Since Cloud Run functions are event-driven, they only run when something happens. This makes them a good choice for tasks that need to be done quickly or that don't need to be running all the time.

This hands-on lab shows you how to create, deploy, and test a Cloud Run function which will load a BigQuery table using the Google Cloud SDK.

### What you'll do

- Create a Cloud Run function
- Deploy and test the Cloud Run function
- View data in BigQuery and Cloud Run function logs

## Setup and Requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `1a7a41c1750f6137` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `83ca36dbcb55ec86` | Provenance: `extracted_page`

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

**Note:** If you encounter a **"Regional Access Boundary HTTP request failed"** error message, you can safely ignore it and continue with the lab. This message is expected in this context and does not affect the successful completion of the lab.

## Task 1. Enable APIs

In this task, you enable the relevant APIs before you create the Cloud Run functions.

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `5c397990eb291914` | Provenance: `extracted_page`

1. In Cloud Shell, run the following command to set your Project ID variable:

export PROJECT\_ID=$(gcloud config get-value project)

2. Run the following commands to set the Region variable:

export REGION={{{project\_0.default\_region | "REGION"}}}
gcloud config set compute/region $REGION

3. Run the following commands to set the configuration variables:

gcloud config set run/region $REGION
gcloud config set run/platform managed
gcloud config set eventarc/location $REGION

4. Run the following commands to enable all necessary services:

gcloud services enable \
artifactregistry.googleapis.com \
cloudfunctions.googleapis.com \
cloudbuild.googleapis.com \
eventarc.googleapis.com \
run.googleapis.com \
logging.googleapis.com \
pubsub.googleapis.com
**Note:** For Eventarc, It may take a few minutes before all of the permissions are propagated to the service agent

## Task 2. Set required permissions

In this task, you grant the default Compute Engine service account the ability to receive Eventarc events, and the Cloud Storage service agent the permission to publish messages to Pub/Sub topics, enabling event-driven workflows and storage-triggered actions.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')

2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
--role="roles/eventarc.eventReceiver"

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `2d460cc9e6295c64` | Provenance: `extracted_page`

3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
--role='roles/pubsub.publisher'

## Task 3. Create the function

In this task, you create a simple function named **loadBigQueryFromAvro**. This function reads an Avro file that is uploaded to Cloud Storage and then creates and loads a table in BigQuery.

1. In Cloud Shell, run the following command to create and open a file named `index.js`:

nano index.js

2. Copy the following code for the Cloud Function into the `index.js` file:

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `21c6cda0377e351c` | Provenance: `extracted_page`

/\*\*
\* index.js Cloud Function - Avro on GCS to BQ
\*/
const {Storage} = require('@google-cloud/storage');
const {BigQuery} = require('@google-cloud/bigquery');
const storage = new Storage();
const bigquery = new BigQuery();
exports.loadBigQueryFromAvro = async (event, context) => {
try {
// Check for valid event data and extract bucket name
if (!event || !event.bucket) {
throw new Error('Invalid event data. Missing bucket information.');
}
const bucketName = event.bucket;
const fileName = event.name;
// BigQuery configuration
const datasetId = 'loadavro';
const tableId = fileName.replace('.avro', '');
const options = {
sourceFormat: 'AVRO',
autodetect: true,
createDisposition: 'CREATE\_IF\_NEEDED',
writeDisposition: 'WRITE\_TRUNCATE',
};
// Load job configuration
const loadJob = bigquery
.dataset(datasetId)
.table(tableId)
.load(storage.bucket(bucketName).file(fileName), options);
await loadJob;
console.log(`Job ${loadJob.id} completed. Created table ${tableId}.`);
} catch (error) {
console.error('Error loading data into BigQuery:', error);
throw error;
}
};

3. In nano press **(Ctrl+x)** , and then press **(Y)**, and then press **Enter** to save the file.

Create a function.

## Task 4. Create a Cloud Storage bucket and BigQuery dataset

In this task, you set up the background infrastructure to store assets used to invoke the Cloud Run function (a Cloud Storage bucket), and then store the output in BigQuery when it completes.

1. In Cloud Shell, run the following command to create a new Cloud Storage bucket as a staging location:

gcloud storage buckets create gs://$PROJECT\_ID --location=$REGION

2. Run the following command to create a BQ dataset to store the data:

bq mk -d loadavro

Create a Cloud Storage bucket and BigQuery dataset.

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `9bfcce853f22a627` | Provenance: `extracted_page`

## Task 5. Deploy your function

In this task, you deploy the new Cloud Run function and trigger it so that the data is loaded into BigQuery.

1. In Cloud Shell, run the following command to install the two javascript libraries to read from Cloud Storage and store the output in BigQuery:

npm install @google-cloud/storage @google-cloud/bigquery

2. Run the following command to deploy the function:

gcloud functions deploy loadBigQueryFromAvro \
--gen2 \
--runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
--source . \
--region $REGION \
--trigger-resource gs://$PROJECT\_ID \
--trigger-event google.storage.object.finalize \
--memory=512Mi \
--timeout=540s \
--service-account=$PROJECT\_NUMBER-compute@developer.gserviceaccount.com
**Note:** If you see an error message relating to eventarc service agent propagation, wait a few minutes and try the command again.

3. Run the following command to confirm that the trigger was successfully created. The output will be similar to the following:

gcloud eventarc triggers list --location=$REGION

NAME: loadbigqueryfromavro-177311
TYPE: google.cloud.storage.object.v1.finalized
DESTINATION: Cloud Functions: loadBigQueryFromAvro
ACTIVE: Yes
LOCATION: europe-west1

4. Run the following command to download the Avro file that will be processed by the Cloud Run function for storage in BigQuery:

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

5. Run the following command to move the Avro file to the staging Cloud Storage bucket you created earlier. This action will trigger the Cloud Run function:

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

Deploy a function.

## Task 6. Confirm that the data was loaded into BigQuery

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `b9e9409020b82814` | Provenance: `extracted_page`

In this task, you confirm that the data processed by the Cloud Run function has been successfully loaded into BigQuery by querying the `loadavro.campaigns` table using the `bq` command

1. In Cloud Shell, run the following command to view the data in the new table in BigQuery, using the **bq** command:

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'
**Note:** The Cloud Run function will typically process very quickly but it is possible the query run against BigQuery may not return results. If that is the case for you please wait a moment and run the query again.

The query should return results similar to the following:

Example output:

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

## Task 7. View logs

### [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `72e2a4284649fbf2` | Provenance: `extracted_page`

In this task, you retrieve all log entries that are associated with your service named loadBigQueryFromAvro.

1. In Cloud Shell, run the following command to examine the logs for your Cloud Run function:

gcloud logging read "resource.labels.service\_name=loadBigQueryFromAvro"

Messages in the log appear similar to the following:

resource:
labels:
configuration\_name: loadbigqueryfromavro
location: europe-west1
project\_id: qwiklabs-gcp-04-16fde64676e4
revision\_name: loadbigqueryfromavro-00001-wim
service\_name: loadbigqueryfromavro
type: cloud\_run\_revision
spanId: '5804952652695382607'
textPayload: |
Job undefined completed. Created table campaigns.
timestamp: '2025-03-10T17:24:43.560594Z'

## Congratulations!

You used the Google Cloud SDK to create, deploy, and test a Cloud Run function that created and loaded a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `d1adf41d3ea7c3a6` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778

#### Checkpoints

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery](http://bigquery.cloud.google.com/) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

In this lab you will ingest subsets of the NYC taxi trips data into tables inside of BigQuery.

### What you'll learn

- Loading data into BigQuery from various sources
- Loading data into BigQuery using the CLI and Console
- Using DDL to create tables

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `1a74809a864178dd` | Provenance: `extracted_page`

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

### Open BigQuery Console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and lists UI updates.

2. Click **Done**.

## Task 1. Create a new dataset to store tables

1. To create a dataset, click on the **View actions** icon (the three vertical dots) next to your project ID and select **Create dataset**.
2. Next, name your Dataset ID **nyctaxi** and leave all other options at their default values, and then click **Create dataset**.

You'll now see the nyctaxi dataset under your project name.

Click **Check my progress** to verify the objective.
Creating a dataset to store new tables

## Task 2. Ingest a new dataset from a CSV

In this section, you will load a local CSV into a BigQuery table.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `619ff036a263f11f` | Provenance: `extracted_page`

1. Download a subset of the NYC taxi 2018 trips data locally onto your computer from [this link](https://storage.googleapis.com/cloud-training/OCBL013/nyc_tlc_yellow_trips_2018_subset_1.csv).
2. In the BigQuery Console, Select the **nyctaxi** dataset then click **Create Table**

**Specify the below table options**:

**Source**:

- Create table from: **Upload**
- Choose File: **select the file you downloaded locally earlier**
- File format: **CSV**

**Destination**:

- Table name: **2018trips**
  Leave all other settings at default.

**Schema**:

- Check **Auto Detect** (**tip**: Not seeing the checkbox? Ensure the file format is CSV and not Avro)

**Advanced Options**

- Leave at default values

Click **Create Table**.

3. You should now see the **2018trips** table below the nyctaxi dataset.

Select the 2018trips table and view **details**:

4. Select **Preview** and confirm all columns have been loaded (sampled below):

You have successfully loaded a CSV file into a new BigQuery table.

### Running SQL Queries

Next, practice with a basic query on the 2018trips table.

1. In the Query Editor, write a query to list the top 5 most expensive trips of the year:

#standardSQL
SELECT
\*
FROM
nyctaxi.2018trips
ORDER BY
fare\_amount DESC
LIMIT 5

Click **Check my progress** to verify the objective.
Ingest a new Dataset from a CSV

## Task 3. Ingest a new dataset from Google Cloud Storage

Now, let's try to load another subset of the same 2018 trip data that is available on Cloud Storage. And this time, let's use the CLI tool to do it.

1. In your Cloud Shell, run the following command :

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `557e82f7749ec6fc` | Provenance: `extracted_page`

bq load \
--source\_format=CSV \
--autodetect \
--noreplace \
nyctaxi.2018trips \
gs://cloud-training/OCBL013/nyc\_tlc\_yellow\_trips\_2018\_subset\_2.csv
**Note:** With the above load job, you are specifying that this subset is to be appended to the existing 2018trips table that you created above.

2. When the load job is complete, you will get a confirmation on the screen.
3. Back on your BigQuery console, select the 2018trips table and view **details**. Confirm that the row count has now almost doubled.
4. You may want to run the same query like earlier to see if the top 5 most expensive trips have changed.

Click **Check my progress** to verify the objective.
Ingest a dataset from google cloud storage

## Task 4. Create tables from other tables with DDL

The 2018trips table now has trips from throughout the year. What if you were only interested in January trips? For the purpose of this lab, we will keep it simple and focus only on pickup date and time. Let's use DDL to extract this data and store it in another table

1. In the Query Editor, run the following CREATE TABLE command :

#standardSQL
CREATE TABLE
nyctaxi.january\_trips AS
SELECT
\*
FROM
nyctaxi.2018trips
WHERE
EXTRACT(Month
FROM
pickup\_datetime)=1;

2. Now run the below query in your Query Editor find the longest distance traveled in the month of January:

#standardSQL
SELECT
\*
FROM
nyctaxi.january\_trips
ORDER BY
trip\_distance DESC
LIMIT
1

Click **Check my progress** to verify the objective.
Create tables from other tables with DDL

## Congratulations!

You've successfully created a new dataset and ingested data into BigQuery from CSV, Google Cloud Storage, and other BigQuery tables.

## End your lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `5f65b97339563f46` | Provenance: `extracted_page`

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

**Manual Last Updated: July 27, 2022**

**Lab Last Tested: July 15, 2022**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `6fdff1ace0046961` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801

#### Checkpoints

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

This lab walks you through the process to create and execute a SQL workflow in Dataform to load data in BigQuery.

### Learning objectives

1. Create a Dataform repository.
2. Create and initialize a Dataform development workspace.
3. Create and execute a SQL workflow.
4. View execution logs in Dataform.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `e36fd8fb323b6c6b` | Provenance: `extracted_page`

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

## Task 1. Create a Dataform repository

1. In the Console, expand the Navigation menu, then select **BigQuery** > **Dataform**.
2. Click **CREATE REPOSITORY**.
3. On the **Create repository** page, do the following:

1. In the **Repository ID** field, enter `quickstart-repository`.
   2. In the **Region** list, select .
   3. Click **CREATE**.
   4. Once the repository is created, you will see the Dataform service account. **Copy and save the service account. You will need to use it later to assign necessary permissions.**
   5. Ignore the warning regarding the role needed to execure queries. You will grant the necessary permissions in a later step using the service account name you copied in the prior step.
   6. Click **Go to Repositories**.

**Note:** If you get permission denied error related to API request wait for few minutes and create the repository again.

### Test completed task

Click **Check my progress** to verify the objective.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `8d18f1216854a71b` | Provenance: `extracted_page`

Create a Dataform repository.

## Task 2. Create and initialize a Dataform development workspace

1. On the Dataform page, click on the **quickstart-repository** repository you just created.
2. Click **CREATE DEVELOPMENT WORKSPACE**.
3. In the **Create development workspace** window, do the following:

1. In the **Workspace ID** field, enter `quickstart-workspace`.
   2. Click **CREATE**.
4. Once created, click on the **quickstart-workspace** development workspace.
5. Click **INITIALIZE WORKSPACE**.

### Test completed task

Click **Check my progress** to verify the objective.

Create a Dataform workspace.

## Task 3. Create a SQLX file for defining a view

In this section, you define a view that you will later use as a data
source for a table.

1. In the **Files** pane, next to `definitions`, click the **More** menu (the 3 vertical dots that appear to the right of `definitions` when you hover over it).
2. Click **Create file**.
3. In the **Create new file** pane, do the following:

1. In the **Add a file path** field, enter
      `definitions/quickstart-source.sqlx`.
   2. Click **CREATE FILE**.

### Define a view

1. In the **Files** pane, expand the **definitions** folder.
2. Click `quickstart-source.sqlx`.
3. In the file, enter the following code snippet:

config {
   type: "view"
   }
   SELECT
   "apples" AS fruit,
   2 AS count
   UNION ALL
   SELECT
   "oranges" AS fruit,
   5 AS count
   UNION ALL
   SELECT
   "pears" AS fruit,
   1 AS count
   UNION ALL
   SELECT
   "bananas" AS fruit,
   0 AS count

## Task 4. Create a SQLX file for table definition

In the following sections, you define the table type in a SQLX file, and then
write a `SELECT` statement to define the table structure within the same file.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `493f39fa068bfcb4` | Provenance: `extracted_page`

1. In the **Files** pane, next to `definitions`, click the **More** menu, and then select **Create file**.
2. In the **Add a file path** field, enter `definitions/quickstart-table.sqlx`.
3. Click **CREATE FILE**.

### Define the table type, structure and dependencies

1. In the **Files** pane, expand the `definitions` directory.
2. Select `quickstart-table.sqlx`, and then enter the following table
   type and `SELECT` statement:

config {
   type: "table"
   }
   SELECT
   fruit,
   SUM(count) as count
   FROM ${ref("quickstart-source")}
   GROUP BY 1

**Note:** You might notice an error note in the compiled queries section. Ignore the message and proceed to further steps to execute the workflow.

## Task 5. Grant Dataform access to BigQuery

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Click **VIEW BY PRINCIPALS**. Next, click **GRANT ACCESS**
3. In the **New principals** field, enter the Dataform
   service account ID you copied in Task 1.
4. In the **Select a role** drop-down list, select the **BigQuery Job User** role.
5. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Editor** role.
6. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Viewer** role.
7. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Test completed task

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `57d81b30614496c0` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective. The new roles can take a couple of minutes to process, so if the check fails, wait a few minutes and try again.

Grant Dataform access to BigQuery.

## Task 6. Execute the workflow

1. In the Console, go to **Navigation Menu** > **BigQuery** > **Dataform**.
2. Click on **quickstart-repository** to open the repository.
3. Click on **quickstart-workspace** to open the development workspace.
4. On the **quickstart-workspace** page, click **START EXECUTION**.
5. In the **Authentication** section, select `Execute with user credentials of student-xx-xxxxxxxxxxxx@qwiklabs.net`.
6. Click the drop down labeled **Select actions to execute**.
7. Pick **Select all** from the drop down list. Now click **OK**
8. Leave all other items as the default values.
9. Click **START EXECUTION** at the bottom of the page.
10. Accept the sign in as your student account. On the next page of the sign in scroll to the bottom and click **Allow**.

Dataform uses the default repository settings to create the
    contents of your workflow in a BigQuery dataset called `dataform`.

### Test completed task

Click **Check my progress** to verify the objective.

Create and execute the SQL workflow.

### View execution logs

1. On the **quickstart-workspace** page, click **EXECUTIONS** to open the Executions pane.
2. To view details of your execution, click the latest execution.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `747120e276866f8f` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `b535df6124966131` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `2f3234f0ff585c0b` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `3e90cbbfcd19e84b` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `8f59889b4a774784` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `81b7b8d1f39bdba2` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `66cc64db60d7c189` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `690a543c9d2acfbe` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `cbbc4b0ad5697862` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you own a fleet of New York City taxi cabs and are looking to monitor how well your business is doing in real-time. You build a streaming data pipeline to capture taxi revenue, passenger count, ride status, and much more, and then visualize the results in a management dashboard.

## Objectives

In this lab you learn how to:

- Create a Dataflow job from a template
- Stream a Dataflow pipeline into BigQuery
- Monitor a Dataflow pipeline in BigQuery
- Analyze results with SQL
- Visualize key metrics in Data Studio

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `13030a0bcc4ba807` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `867671c7145a6ba8` | Provenance: `extracted_page`

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a BigQuery dataset

In this task, you create the `taxirides` dataset. You have two different options which you can use to create this, using the Google Cloud Shell or the Google Cloud Console.

In this lab you will be using an extract of the [NYC Taxi & Limousine Commission’s open dataset](https://data.cityofnewyork.us/). A small, comma-separated, datafile will be used to simulate periodic updates of taxi data.

[BigQuery](https://cloud.google.com/bigquery/) is a serverless data warehouse. Tables in BigQuery are organized into datasets. In this lab, taxi data will flow from the standalone file via Dataflow to be stored in BigQuery. With this configuration, any new datafile deposited into the source Cloud Storage bucket would automatically be processed for loading.

Use one of the following options to create a new BigQuery dataset:

### Option 1: The command-line tool

1. In **Cloud Shell** (), run the following command to create the `taxirides` dataset.

bq --location={{{project\_0.default\_region|Region}}} mk taxirides

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `ae20794e444190fb` | Provenance: `extracted_page`

2. Run this command to create the `taxirides.realtime` table (empty schema that you will stream into later).

bq --location={{{project\_0.default\_region|Region}}} mk \
--time\_partitioning\_field timestamp \
--schema ride\_id:string,point\_idx:integer,latitude:float,longitude:float,\
timestamp:timestamp,meter\_reading:float,meter\_increment:float,ride\_status:string,\
passenger\_count:integer -t taxirides.realtime

### Option 2: The BigQuery Console UI

**Note:** Skip these steps if you created the tables using the command line.

1. In the Google Cloud console, in the **Navigation menu**(), click **BigQuery**.
2. If you see the Welcome dialog, click **Done**.
3. Click on **View actions** () next to your Project ID, and then click **Create dataset**.
4. In Dataset ID, type **taxirides**.
5. In Data location, select:

{{{project\_0.default\_region|Region}}}

then click **Create Dataset**.

6. In the Explorer pane, click **expand node** () to reveal the new taxirides dataset.
7. Click on **View actions** () next to the **taxirides** dataset, and then click **Open**.
8. Click **Create Table**.
9. In Table, type **realtime**
10. For the schema, click **Edit as text** and paste in the following:

ride\_id:string,
point\_idx:integer,
latitude:float,
longitude:float,
timestamp:timestamp,
meter\_reading:float,
meter\_increment:float,
ride\_status:string,
passenger\_count:integer

11. In **Partition and cluster settings**, select **timestamp**.
12. Click **Create Table**.

## Task 2. Copy required lab artifacts

In this task, you move the required files to your Project.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `b807f49de9b217f0` | Provenance: `extracted_page`

[Cloud Storage](https://cloud.google.com/storage/) allows world-wide storage and retrieval of any amount of data at any time. You can use Cloud Storage for a range of scenarios including serving website content, storing data for archival and disaster recovery, or distributing large data objects to users via direct download.

A Cloud Storage bucket was created for you during lab start up.

1. In **Cloud Shell** (), run the following commands to move files needed for the Dataflow job.

gcloud storage cp gs://cloud-training/bdml/taxisrcdata/schema.json gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/transform.js gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/rt\_taxidata.csv gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

## Task 3. Set up a Dataflow Pipeline

In this task, you set up a streaming data pipeline to read files from your Cloud Storage bucket and write data to BigQuery.

[Dataflow](https://cloud.google.com/dataflow/) is a serverless way to carry out data analysis.

### Restart the connection to the Dataflow API.

1. In the Cloud Shell, run the following commands to ensure that the Dataflow API is enabled cleanly in your project.

gcloud services disable dataflow.googleapis.com
gcloud services enable dataflow.googleapis.com

### Create a new streaming pipeline:

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. In the top menu bar, click **Create Job From Template**.
3. Type **streaming-taxi-pipeline** as the Job name for your Dataflow job.
4. In **Regional endpoint**, select

{{{project\_0.default\_region|Region}}}

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `bec02df45bb4d00c` | Provenance: `extracted_page`

5. In **Dataflow template**, select the **Cloud Storage Text to Bigquery (Stream)** template under **Process Data Continuously (stream)**.

**Note**: Make sure to select the template option which matches with the parameters listed below.

6. In **Cloud Storage Input File(s)**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

7. In **Cloud Storage location of your BigQuery schema file, described as a JSON**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json

8. In **BigQuery Output table**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}:taxirides.realtime

9. In **Temporary directory for BigQuery loading process**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

10. Click **Required Parameters**.
11. In **Temporary location**, used for writing temporary files, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

12. In **JavaScript UDF path in Cloud Storage**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js

13. In **JavaScript UDF name**, paste or type:

transform

14. In **Max workers**, type **2**
15. In **Number of workers**, type **1**
16. Uncheck **Use default machine type**.
17. Under **General purpose**, choose the following:

Series: **E2**   
Machine type: **e2-medium (2 vCPU, 4 GB memory)**

18. Click **Run Job**.

A new streaming job has started! You can now see a visual representation of the data pipeline. It will take 3 to 5 minutes for data to begin moving into BigQuery.

**Note**: If the dataflow job fails for the first time then re-create a new job template with new job name and run the job.

## Task 4. Analyze the taxi data using BigQuery

In this task, you analyze the data as it is streaming.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `01356541fca8b15c` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. If the Welcome dialog appears, click **Done**.
3. In the Query Editor, type the following, and then click **Run**:

SELECT \* FROM taxirides.realtime LIMIT 10
**Note:** If no records are returned, wait another minute and re-run the above query (Dataflow takes 3-5 minutes to setup the stream).

Your output will look similar to the following:

## Task 5. Perform aggregations on the stream for reporting

In this task, you calculate aggregations on the stream for reporting.

1. In the **Query Editor**, clear the current query.
2. Copy and paste the following query, and then click **Run**.

WITH streaming\_data AS (
SELECT
timestamp,
TIMESTAMP\_TRUNC(timestamp, HOUR, 'UTC') AS hour,
TIMESTAMP\_TRUNC(timestamp, MINUTE, 'UTC') AS minute,
TIMESTAMP\_TRUNC(timestamp, SECOND, 'UTC') AS second,
ride\_id,
latitude,
longitude,
meter\_reading,
ride\_status,
passenger\_count
FROM
taxirides.realtime
ORDER BY timestamp DESC
LIMIT 1000
)
# calculate aggregations on stream for reporting:
SELECT
ROW\_NUMBER() OVER() AS dashboard\_sort,
minute,
COUNT(DISTINCT ride\_id) AS total\_rides,
SUM(meter\_reading) AS total\_revenue,
SUM(passenger\_count) AS total\_passengers
FROM streaming\_data
GROUP BY minute, timestamp
**Note**: Ensure Dataflow is registering data in BigQuery before proceeding to the next task.

The result shows key metrics by the minute for every taxi drop-off.

3. Click **Save > Save query**.
4. In the Save query dialog, in the **Name** field, type **My Saved Query**.
5. In **Region**, ensure that the region matches the Google Skills Lab Region.
6. Click **Save**.

## Task 6. Stop the Dataflow Job

In this task, you stop the Dataflow job to free up resources for your project.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `069dd41e2952f05f` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. Click the **streaming-taxi-pipeline**, or the new job name.
3. Click **Stop**, and then select **Cancel > Stop Job**.

## Task 7. Create a real-time dashboard

In this task, you create a real-time dashboard to visualize the data.

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. In the Explorer Pane, expand your **Project ID**.
3. Expand **Queries**, and then click **My Saved Query**.

Your query is loaded in to the query editor.

4. Click **Run**.
5. In the Query results section, click **Open in > Data Studio**.

Data Studio Opens. Click **Get started**.
6. In the Data Studio window, click your bar chart.

(

The Chart pane appears.

7. Click **Add a chart**, and then select **Combo chart**.
8. In the Setup pane, in Data Range Dimension, hover over **minute (Date)** and click **X** to remove it.
9. In the Data pane, click **dashboard\_sort** and drag it to **Setup > Data Range Dimension > Add dimension**.
10. In **Setup > Dimension**, click **minute**, and then select **dashboard\_sort**.
11. In **Setup > Metric**, click **dashboard\_sort**, and then select **total\_rides**.
12. In **Setup > Metric**, click **Record Count**, and then select **total\_passengers**.
13. In **Setup > Metric**, click **Add metric**, and then select **total\_revenue**.
14. In **Setup > Sort**, click **total\_rides**, and then select **dashboard\_sort**.
15. In **Setup > Sort**, click **Ascending**.

Your chart should look similar to this:

**Note:** Visualizing data at a minute-level granularity is currently not supported in Data Studio as a timestamp. This is why we created our own dashboard\_sort dimension.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `0d673e4a417355cd` | Provenance: `extracted_page`

16. When you're happy with your dashboard, click **Save and share** to save this data source.
17. If prompted to complete your account setup, type your country and company details, agree to the terms and conditions, and then click **Continue**.
18. If prompted which updates you want to receive, answer **no** to all, then click **Continue**.
19. If prompted with the **Review data access before saving** window, click **Acknowledge and save**.
20. If prompted to choose an account select your **Student Account**.
21. Whenever anyone visits your dashboard, it will be up-to-date with the latest transactions. You can try it yourself by clicking **More options** (), and then **Refresh data**.

## Task 8. Create a time series dashboard

In this task, you create a time series chart.

1. Click this [Data Studio link](https://lookerstudio.google.com) to open Data Studio in a new browser tab.
2. On the **Reports** page, in the **Start with a Template** section, click the **[+] Blank Report** template.
3. A new, empty report opens with the **Add data to report** window.
4. From the list of **Google Connectors**, select the **BigQuery** tile.
5. Click **Custom Query**, and then select your ProjectID. This should appear in the following format, **qwiklabs-gcp-xxxxxxx**.
6. In Enter Custom Query, paste the following query:

SELECT
\*
FROM
taxirides.realtime
WHERE
ride\_status='enroute'

7. Click **Add > Add To Report**.

A new untitled report appears. It may take up to a minute for the screen to finish refreshing.

### Create a time series chart

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `6ffcae5be0b87b8a` | Provenance: `extracted_page`

1. In the **Data** pane, click **Add a Field** > **Add calculated field**.
2. Click **All Fields** on the left corner.
3. Change the **timestamp** field type to **Date & Time > Date Hour Minute (YYYYMMDDhhmm)**.
4. In the change timestamp dialog, click **Continue**, and then click **Done**.
5. In the top menu, click **Add a chart**.
6. Choose **Time series chart**.
7. Position the chart in the bottom left corner - in the blank space.
8. In **Setup > Dimension**, click **timestamp (Date)**, and then select
   **timestamp**.
9. In **Setup > Dimension**, click **timestamp**, and then select **calendar**.
10. In **Data Type**, select **Date & Time** > **Date Hour Minute**.
11. Click outside the dialog to close it. You do not need to add a name.
12. In **Setup > Metric**, click **Record Count**, and then select **meter reading**.

## Congratulations!

In this lab, you used Dataflow to stream data through a pipeline into BigQuery.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c8b9a9356fc9d0b7` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821

#### Checkpoints

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A Cloud Run function is a piece of code that runs in response to an event, such as an HTTP request, a message from a messaging service, or a file upload. Cloud events are *things* that happen in your cloud environment. These might be things like changes to data in a database, files added to a storage system, or a new virtual machine instance being created.

Since Cloud Run functions are event-driven, they only run when something happens. This makes them a good choice for tasks that need to be done quickly or that don't need to be running all the time.

This hands-on lab shows you how to create, deploy, and test a Cloud Run function which will load a BigQuery table using the Google Cloud SDK.

### What you'll do

- Create a Cloud Run function
- Deploy and test the Cloud Run function
- View data in BigQuery and Cloud Run function logs

## Setup and Requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `4328d8b3d802ddaa` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `87dbd9a15cbdd271` | Provenance: `extracted_page`

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

**Note:** If you encounter a **"Regional Access Boundary HTTP request failed"** error message, you can safely ignore it and continue with the lab. This message is expected in this context and does not affect the successful completion of the lab.

## Task 1. Enable APIs

In this task, you enable the relevant APIs before you create the Cloud Run functions.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `ccb5a7bd9511205d` | Provenance: `extracted_page`

1. In Cloud Shell, run the following command to set your Project ID variable:

export PROJECT\_ID=$(gcloud config get-value project)

2. Run the following commands to set the Region variable:

export REGION={{{project\_0.default\_region | "REGION"}}}
gcloud config set compute/region $REGION

3. Run the following commands to set the configuration variables:

gcloud config set run/region $REGION
gcloud config set run/platform managed
gcloud config set eventarc/location $REGION

4. Run the following commands to enable all necessary services:

gcloud services enable \
artifactregistry.googleapis.com \
cloudfunctions.googleapis.com \
cloudbuild.googleapis.com \
eventarc.googleapis.com \
run.googleapis.com \
logging.googleapis.com \
pubsub.googleapis.com
**Note:** For Eventarc, It may take a few minutes before all of the permissions are propagated to the service agent

## Task 2. Set required permissions

In this task, you grant the default Compute Engine service account the ability to receive Eventarc events, and the Cloud Storage service agent the permission to publish messages to Pub/Sub topics, enabling event-driven workflows and storage-triggered actions.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')

2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
--role="roles/eventarc.eventReceiver"

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c00d82c770035cfa` | Provenance: `extracted_page`

3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
--role='roles/pubsub.publisher'

## Task 3. Create the function

In this task, you create a simple function named **loadBigQueryFromAvro**. This function reads an Avro file that is uploaded to Cloud Storage and then creates and loads a table in BigQuery.

1. In Cloud Shell, run the following command to create and open a file named `index.js`:

nano index.js

2. Copy the following code for the Cloud Function into the `index.js` file:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `052728201fd50864` | Provenance: `extracted_page`

/\*\*
\* index.js Cloud Function - Avro on GCS to BQ
\*/
const {Storage} = require('@google-cloud/storage');
const {BigQuery} = require('@google-cloud/bigquery');
const storage = new Storage();
const bigquery = new BigQuery();
exports.loadBigQueryFromAvro = async (event, context) => {
try {
// Check for valid event data and extract bucket name
if (!event || !event.bucket) {
throw new Error('Invalid event data. Missing bucket information.');
}
const bucketName = event.bucket;
const fileName = event.name;
// BigQuery configuration
const datasetId = 'loadavro';
const tableId = fileName.replace('.avro', '');
const options = {
sourceFormat: 'AVRO',
autodetect: true,
createDisposition: 'CREATE\_IF\_NEEDED',
writeDisposition: 'WRITE\_TRUNCATE',
};
// Load job configuration
const loadJob = bigquery
.dataset(datasetId)
.table(tableId)
.load(storage.bucket(bucketName).file(fileName), options);
await loadJob;
console.log(`Job ${loadJob.id} completed. Created table ${tableId}.`);
} catch (error) {
console.error('Error loading data into BigQuery:', error);
throw error;
}
};

3. In nano press **(Ctrl+x)** , and then press **(Y)**, and then press **Enter** to save the file.

Create a function.

## Task 4. Create a Cloud Storage bucket and BigQuery dataset

In this task, you set up the background infrastructure to store assets used to invoke the Cloud Run function (a Cloud Storage bucket), and then store the output in BigQuery when it completes.

1. In Cloud Shell, run the following command to create a new Cloud Storage bucket as a staging location:

gcloud storage buckets create gs://$PROJECT\_ID --location=$REGION

2. Run the following command to create a BQ dataset to store the data:

bq mk -d loadavro

Create a Cloud Storage bucket and BigQuery dataset.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c7adb991ad1dd234` | Provenance: `extracted_page`

## Task 5. Deploy your function

In this task, you deploy the new Cloud Run function and trigger it so that the data is loaded into BigQuery.

1. In Cloud Shell, run the following command to install the two javascript libraries to read from Cloud Storage and store the output in BigQuery:

npm install @google-cloud/storage @google-cloud/bigquery

2. Run the following command to deploy the function:

gcloud functions deploy loadBigQueryFromAvro \
--gen2 \
--runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
--source . \
--region $REGION \
--trigger-resource gs://$PROJECT\_ID \
--trigger-event google.storage.object.finalize \
--memory=512Mi \
--timeout=540s \
--service-account=$PROJECT\_NUMBER-compute@developer.gserviceaccount.com
**Note:** If you see an error message relating to eventarc service agent propagation, wait a few minutes and try the command again.

3. Run the following command to confirm that the trigger was successfully created. The output will be similar to the following:

gcloud eventarc triggers list --location=$REGION

NAME: loadbigqueryfromavro-177311
TYPE: google.cloud.storage.object.v1.finalized
DESTINATION: Cloud Functions: loadBigQueryFromAvro
ACTIVE: Yes
LOCATION: europe-west1

4. Run the following command to download the Avro file that will be processed by the Cloud Run function for storage in BigQuery:

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

5. Run the following command to move the Avro file to the staging Cloud Storage bucket you created earlier. This action will trigger the Cloud Run function:

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

Deploy a function.

## Task 6. Confirm that the data was loaded into BigQuery

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `46aae0a397d6a109` | Provenance: `extracted_page`

In this task, you confirm that the data processed by the Cloud Run function has been successfully loaded into BigQuery by querying the `loadavro.campaigns` table using the `bq` command

1. In Cloud Shell, run the following command to view the data in the new table in BigQuery, using the **bq** command:

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'
**Note:** The Cloud Run function will typically process very quickly but it is possible the query run against BigQuery may not return results. If that is the case for you please wait a moment and run the query again.

The query should return results similar to the following:

Example output:

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

## Task 7. View logs

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `544407992fee9e1c` | Provenance: `extracted_page`

In this task, you retrieve all log entries that are associated with your service named loadBigQueryFromAvro.

1. In Cloud Shell, run the following command to examine the logs for your Cloud Run function:

gcloud logging read "resource.labels.service\_name=loadBigQueryFromAvro"

Messages in the log appear similar to the following:

resource:
labels:
configuration\_name: loadbigqueryfromavro
location: europe-west1
project\_id: qwiklabs-gcp-04-16fde64676e4
revision\_name: loadbigqueryfromavro-00001-wim
service\_name: loadbigqueryfromavro
type: cloud\_run\_revision
spanId: '5804952652695382607'
textPayload: |
Job undefined completed. Created table campaigns.
timestamp: '2025-03-10T17:24:43.560594Z'

## Congratulations!

You used the Google Cloud SDK to create, deploy, and test a Cloud Run function that created and loaded a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `bd0b2b698d66c695` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452

#### Checkpoints

Create a connection to AlloyDB

Check my progress

/ 30

Set IAM permissions for the connection service account

Check my progress

/ 30

Running a federated query from BigQuery

Check my progress

/ 40

Create a connection to AlloyDB

Check my progress

/ 30

Set IAM permissions for the connection service account

Check my progress

/ 30

Running a federated query from BigQuery

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery federated queries](https://cloud.google.com/bigquery/docs/federated-queries-intro) In this lab, you will explore the power of federated queries to gain real-time insights by directly querying an operational database from within BigQuery. You will learn how to connect BigQuery to an AlloyDB for PostgreSQL database, enabling you to join historical analytical data with live transactional data without the need for complex and time-consuming ETL pipelines. This hands-on experience demonstrates a key capability of a modern data lakehouse: the ability to unify data across disparate systems for comprehensive analysis.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `402b82743260f90b` | Provenance: `extracted_page`

You will begin by configuring an external connection in BigQuery that securely links to a sample AlloyDB instance containing web log data. Next, you will grant the connection you just created permission to query AlloyDB. Finally, you will construct a SQL query using the `EXTERNAL_QUERY` function. This powerful function allows you to execute a query against the AlloyDB database and treat its results as a temporary table within your BigQuery environment.

The core task involves writing a single federated query that joins a customer dataset stored natively in BigQuery with live web log data in AlloyDB. By mastering this technique, you can unlock sophisticated, real-time use cases that combine deep historical context with immediate operational awareness. For example, Cymbal E-commerce could use this approach to answer the business question: "What have our historically highest-spending customers been viewing on our website?"

### What you'll do

- Create a connection to AlloyDB in BigQuery
- Give the connection service account permission to AlloyDB through an IAM role
- Write a query with the `EXTERNAL_QUERY SQL` function
- Run the query and examine the results

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

### What you need

To complete this lab, you need:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `b1a848f9bc4ffb6a` | Provenance: `extracted_page`

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you have a personal Google Cloud account or project, do not use it for this lab.

**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `b5791c614c7bf508` | Provenance: `extracted_page`

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Verify or enable required APIs

1. In the Google Cloud Console, enter **BigQuery Connection API** in the top search bar.
2. Click on the result **BigQuery Connection API**.
3. If the API is not already enabled, click **Enable** to enable the API.

## Task 1. Create a connection to AlloyDB

In this task, you create a new connection to AlloyDB for BigQuery to use.

### Create the connection

1. In the Google Cloud Console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. Under **Explorer**, click **+ Add data**.
3. In the fly out on the left under **Data Source Type** select **Databases**.
4. On the right of the fly out under **Featured data sources** click the card for **Google Cloud AlloyDB**.
5. In the resulting selection of cards click on **BigQuery Federation**.
6. In the **External data source** entry screen use the following values:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `7a29951428304160` | Provenance: `extracted_page`

| Property | Value |
| --- | --- |
| Connection type | AlloyDB |
| Connection ID | AlloyDB-weblog |
| Location type | Region |
| Region | {{{project\_0.default\_region | Region}}} |
| Friendly name | leave blank |
| Description | leave blank |
| Encryption | Default |
| Username | postgres |
| Password | {{{user\_0.password | Password}}} |
| Database | postgres |
| AlloyDB Instance | //alloydb.googleapis.com/projects/{{{project\_0.project\_id | Project ID}}}/locations/{{{project\_0.default\_region | Region}}}/clusters/cymbal-cluster/instances/cymbal-instance |

7. Click **Create connection**

Click **Check my progress** to verify the objective.
Create a connection to AlloyDB

## Task 2. Set IAM permissions for the connection service account

To access data in AlloyDB the service account that was created automatically when you made the connection needs to be given permission to AlloyDB.

### Set IAM permissions

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `9db9ade2be80ae9e` | Provenance: `extracted_page`

1. In BigQuery Classic Explorer panel expand the entry that is the project id for the lab.
2. Now expand the entry **Connections**.
3. Click on the entry that you just created. The details for the connection will appear in the main panel on the right. Copy the entry listed for the **Service account id**. Here is an example of what it appears like: service-164632061610@gcp-sa-bigqueryconnection.iam.gserviceaccount.com
4. From the navigation menu select **IAM & Admin** and from the flyout submenu select **IAM**.
5. Click **+ Grant access**.
6. For **New principals** paste in the connection service account id you copied in step 3.
7. Click the **Select a role** drop down. In the **Filter** area that appears enter **AlloyDB**. Scroll until you find **AlloyDB Client** and select it.
8. Click **Add another role**.
9. Click the new **Select a role** drop down. In the **Filter** area that appears enter **BigQuery**. Scroll until you find **BigQuery Connection User** and select it.
10. Click the **Save** box at the bottom of the screen.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

Click **Check my progress** to verify the objective.
Set IAM permissions for the connection service account

## Task 3. Running a federated query from BigQuery

In this task you will run a query combining Cymbal's customer information in BigQuery with their weblog information in AlloyDB.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `ff62f877378a7b6b` | Provenance: `extracted_page`

1. In the Google Cloud Console **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. In BigQuery Classic Explorer panel expand the entry that is the project id for the lab.
3. Now expand the entry **Connections**.
4. Click the 3 vertical dots to the right of the connection you created. Select **Query**
5. Update the query by replacing the **SELECT** statement in the **EXTERNAL\_QUERY** portion of the query with the following code. Don't replace the entire query, only the portion within the **EXTERNAL\_QUERY** block between the **" "** marks:

SELECT customer\_id, CAST(log\_id AS VARCHAR(200)) AS log\_id, timestamp, url FROM web\_log LIMIT 100
6. Click **Run**. The returned data is from AlloyDB even through you are in BigQuery!
7. We will now extend the query to combine data in BigQuery native tables with the data in AlloyDB.
8. Replace the current query with the following code:

WITH log AS (
   SELECT customer\_id, log\_id, timestamp, url FROM EXTERNAL\_QUERY("{{{project\_0.project\_id | Project ID}}}.{{{project\_0.default\_region | Region}}}.AlloyDB-weblog", "SELECT customer\_id, CAST(log\_id AS VARCHAR(200)) AS log\_id, timestamp, url FROM web\_log LIMIT 100"))
   SELECT log.customer\_id
   , log.timestamp
   , log.url
   , C.\*
   FROM customers.customer\_details AS C
   INNER JOIN log
   ON C.id = log.customer\_id
   ORDER BY C.id
   LIMIT 100;
9. Click **Run**. The returned data combines data in AlloyDB and data in BigQuery!

Click **Check my progress** to verify the objective.
Running a federated query from BigQuery

## Congratulations!

You configured and used a BigQuery external connection to allow BigQuery to access and process data stored in AlloyDB.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `bbdd4f7ca1c83c81` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457

#### Checkpoints

Create a connection to Cloud Storage

Check my progress

/ 40

Create and load the Iceberg table in Cloud Storage with BigQuery

Check my progress

/ 30

Query the Iceberg table from BigQuery

Check my progress

/ 30

Create a connection to Cloud Storage

Check my progress

/ 40

Create and load the Iceberg table in Cloud Storage with BigQuery

Check my progress

/ 30

Query the Iceberg table from BigQuery

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Query Iceberg tables in Cloud Storage with BigQuery](https://cloud.google.com/bigquery/docs/iceberg-tables) In this lab, you'll explore how BigQuery's Lakehouse tables can query data in open-source formats directly within Cloud Storage. You'll learn how to create a Lakehouse table that points to an existing Iceberg table, enabling you to analyze data without moving or duplicating it. This powerful feature allows you to maintain a single source of truth in an open format while leveraging BigQuery's high-performance analytics engine. This hands-on experience is a cornerstone of a modern data lakehouse, where you can unify your data regardless of its format or location.

You'll start by creating a connection that allows BigQuery to securely access data in Cloud Storage. Then, you'll define a Lakehouse table over a sample Iceberg table that contains raw web log data. Iceberg is an open table format designed for huge analytic datasets, and it's often used with processing engines like Apache Spark.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `ecc6f0d7ab45f91a` | Provenance: `extracted_page`

Finally you will run a query that seamlessly joins the Iceberg data in Cloud Storage with a native BigQuery table containing customer information. By mastering these techniques, Cymbal E-commerce can answer critical business questions that span different data sources. For example: "Which products are most frequently viewed by our highest-value customers right before they make a purchase?"

### What you'll do

- Create an Iceberg table from a CSV file in Cloud Storage using BigQuery and Lakehouse.
- Query the Iceberg table to analyze data stored in Cloud Storage.
- Join the Lakehouse table with a native BigQuery table to combine datasets.
- Create a Cloud resource connection to Cloud Storage.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you have a personal Google Cloud account or project, do not use it for this lab.

**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `caf8f5ac8746ab63` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `a1a59dbca6637c50` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Verify or enable required APIs

1. In the Google Cloud console, enter **Lakehouse API** in the top search bar.
2. Click on the result for **Lakehouse API**.
3. If the API is not already enabled, click **Enable** to enable the API.

### Check IAM permissions.

1. From the navigation menu select **IAM & Admin** and from the flyout submenu select **IAM**.
2. Find your username
3. Verify you have the role **BigQuery Connection Admin** and **BigQuery Connection User**

## Task 1. Create a connection to Cloud Storage

In this task, you create a new connection to Cloud Storage for BigQuery to use for reading the data in a CSV file in Cloud Storage as an external table.

### Create the connection

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. In the **Explorer** panel on the left, expand your project .
3. Click the three vertical dots (**⋮**) next to the **cymbal\_lake** dataset and select **Create table**.
4. In the **Create table** pane, configure the following values:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `c66e897224bc4145` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Property** | **Value** |
| **Create table from** | Google Cloud Storage |
| **Select file from GCS bucket or use a URI pattern** | cloud-training/OCBL462/cymbal\_synthetic\_weblog\_data.csv |
| **File format** | CSV |
| **Source Data Partitioning** | Leave un-checked |
| **Project** | {{{project\_0.project\_id | Project ID}}} |
| **Dataset** | cymbal\_lake |
| **Table** | web\_log |
| **Table type** | External table |
| **Create a Lakehouse table using a Cloud resource connection** | Check the box for this item |
| |  |  | | --- | --- | | Click the **Connection ID** drop down and select **Create a new Cloud resource connection** | | | **Connection type** | Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource) | | **Connection ID** | gcs-bucket-{{{project\_0.project\_id | Project ID}}}\_eds | | **Location type** | Region | | **Region** | {{{project\_0.default\_region | Region}}} | | **Friendly name** | Leave blank | | **Description** | Leave blank | | Click **Create connection** | | | |
| **Schema, Auto detect** | Check the box for this item |

5. Leave everything else at the defaults and click **Create table**.

To verify the objective, click **Check my progress**.
Create a connection to Cloud Storage

## Task 2. Create and load the Iceberg table in Cloud Storage with BigQuery

In this task you ingest the data from the external table you just created and load it into Iceberg format in a Cloud Storage bucket.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `f90622c6d787053a` | Provenance: `extracted_page`

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. If not already open click **Classic Explorer** and expand your project .
3. Expand the entry for **cymbal\_lake**.
4. Click the 3 vertical dots to the right of the entry for **web\_log**. Select **Query** from the popup menu.
5. Close the **reference** panel by clicking the **X** in the top right corner.
6. Replace the SQL query with the following code:

CREATE TABLE cymbal\_lake.iceberg\_web\_log
   WITH CONNECTION `projects/{{{project\_0.project\_id | Project ID}}}/locations/{{{project\_0.default\_region | Region}}}/connections/gcs-bucket-{{{project\_0.project\_id | Project ID}}}\_eds`
   OPTIONS (
   table\_format = 'ICEBERG',
   storage\_uri = 'gs://gcs-bucket-{{{project\_0.project\_id | Project ID}}}') AS
   SELECT \* FROM `cymbal\_lake.web\_log`;
7. Click the **Run** button. After processing you will get an error message. Don't close it as you need the BigQuery service account ID from it to set the proper permission. The error message will be like this example:

Access Denied: BigQuery BigQuery: Permission denied while writing data. bqcx-542604010272-n24h@gcp-sa-bigquery-condel.iam.gserviceaccount.com does not have storage.objects.create access to the Google Cloud Storage object. Permission 'storage.objects.create' denied on resource (or it may not exist). Please make sure gs://gcs-bucket-<ql-variable key="project\_0.project\_id"/>/data/46d259a5-5da4-4e66-afa8-ae849d1bef50-17da16d07142b039-f-00000-of-00001.parquet is accessible via appropriate IAM roles, e.g. Storage Object Viewer or Storage Object Creator

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `befb421b0f3a050d` | Provenance: `extracted_page`

8. Copy the user ID from the error message. It will be in this format **bqcx-xxxxxxxxxxxx-xxxx@gcp-sa-bigquery-condel.iam.gserviceaccount.com**
9. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Storage** > **Buckets**.
10. Click the 3 vertical dots at the right end of the row with your bucket **gcs-bucket-** and select **Edit access**.
11. In the box **Access control** click the link to **Switch to uniform**.
12. In the popup select **Uniform**. Click **Save**.
13. Click **+ Add principal**
14. In **New principal** paste in the user ID you copied from the BigQuery error message.
15. Click **Select a role**.
16. In the **Filter** enter **Storage Object User** and select **Storage Object User** from the resulting list, click **Save**.
17. Return to BigQuery and rerun the create table query by repeating Task 2 step 6.

To verify the objective, click **Check my progress**.
Create and load the Iceberg table in Cloud Storage with BigQuery

## Task 3. Query the Iceberg table from BigQuery

You will now work with BigQuery to access the data in the Iceberg table you just created in Cloud Storage.

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. If not already open expand the entry in **Classic Explorer** for your project and expand your project id .
3. Expand the entry for **cymbal\_lake**.
4. Click the 3 vertical dots to the right of the entry for **iceberg\_web\_log**. Select **Query** from the popup menu.
5. Close the **reference** panel by clicking the **X** in the top right corner.
6. Replace the SQL query with the following code:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `9e37b5a22139d2e1` | Provenance: `extracted_page`

SELECT \* FROM cymbal\_lake.iceberg\_web\_log LIMIT 1000;
7. Click the **Run** button. The returned data is from your Iceberg table in Cloud Storage!
8. Replace the SQL query with the following code:

SELECT \* FROM cymbal\_lake.iceberg\_web\_log AS WL
   INNER JOIN customers.customer\_details AS CD
   ON WL.customer\_id = CD.id
   LIMIT 1000;
9. Click the **Run** button. The returned data is from your Iceberg table in Cloud Storage joined to customer data in a native BigQuery table!

To verify the objective, click **Check my progress**.
Query the Iceberg table from BigQuery

## Congratulations!

You configured an external table in BigQuery to access data from a CSV file in Cloud Storage. You then created an Iceberg table in Cloud Storage and populated it with data from the CSV file by using BigQuery. Finally, you ran a query combining data in the Iceberg table with data in a native BigQuery table. While this was a simple example, it demonstrates the power and flexibility that Cymbal's BigQuery and Lakehouse provides to turn data into a powerful business tool.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `a976bc38b27f0db9` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467

#### Checkpoints

Create an ML model

Check my progress

/ 25

Create a table by using a BigQuery ML model to generate numerical vector representations

Check my progress

/ 25

Create a vector index on the 'embeddings' table

Check my progress

/ 25

Perform a text similarity search using the vector index

Check my progress

/ 25

Create an ML model

Check my progress

/ 25

Create a table by using a BigQuery ML model to generate numerical vector representations

Check my progress

/ 25

Create a vector index on the 'embeddings' table

Check my progress

/ 25

Perform a text similarity search using the vector index

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery Vector Search](https://cloud.google.com/bigquery/docs/vector-search-intro) Vector search allows you to find the most similar items in your dataset by comparing the mathematical representations of their features, known as embeddings, rather than relying on exact keyword matches.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `e612c447828ae125` | Provenance: `extracted_page`

Have you ever been shopping online and been impressed by how a website can recommend products that are incredibly similar to what you're searching for, even if you can't quite describe them with words? This is often powered by vector search, a technique that goes beyond simple keyword matching. Instead of just searching for text, vector search analyzes the underlying features and characteristics of an item, allowing it to find things that are conceptually or visually similar. In this lab, you'll get hands-on experience using the powerful and scalable vector search capabilities built directly into BigQuery.

For a global retailer like Cymbal E-commerce, this technology is a game-changer for customer experience. Imagine a customer searching for a "lightweight jacket for hiking." A traditional keyword search might miss the perfect product if its description uses "windbreaker" instead of "jacket." With vector search, Cymbal can analyze embeddings—numerical representations of product images and descriptions—to return a list of all relevant outerwear, regardless of the exact terminology. This helps customers discover the products they want faster, making them happier and boosting sales. Let's dive in and build this for Cymbal!

In this lab, you learn how to use BigQuery to perform vector searches.

**Note:** In this lab, you'll use a public database of patents instead of Cymbal's proprietary product listings and detailed descriptions for privacy reasons. The process is the same; you only need to change the dataset, table, and column names to match your source data.

### What you'll do

- Use an ML model to generate embeddings
- Create a vector index
- Use the `VECTOR_SEARCH` function against the embeddings you created

## Setup and requirements

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `80ea6c81c1d0baf0` | Provenance: `extracted_page`

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you have a personal Google Cloud account or project, do not use it for this lab.

**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `8e22cb478a61048b` | Provenance: `extracted_page`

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

### Verify or enable required APIs

1. In the Google Cloud Console, enter **BigQuery API** in the top search bar.
2. Click on the result for **BigQuery API** under Marketplace.
3. If the API is not already enabled, click **Enable** to enable the API.
4. Repeat steps 1-3 for **BigQuery Connection API** and again for **Agent Platform API**.

## Task 1. Create a remote model for text embedding generation

In this task, you create an Agent Platform text embedding generation model that is required for a vector search and to create the embeddings for the database.

### Create an AI model

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `d552a5a42a366be2` | Provenance: `extracted_page`

1. In the Google Cloud Console **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. Select the **Untitled query** tab.
3. Enter the following code:

CREATE OR REPLACE MODEL `bqml\_lab.embedding\_model`
   REMOTE WITH CONNECTION DEFAULT
   OPTIONS (ENDPOINT = '{{{project\_0.startup\_script.text\_embedding\_model\_id | model\_name | disablehighlight}}}');
4. Click **Run**. The query will take a couple of minutes to run. If you get an error regarding a missing service account, simply rerun the same query.

**Note:** If a `service account does not exist` error appears, simply retry the query after a short wait as the service account may still be provisioning

Click **Check my progress** to verify the objective.
Create an ML model

5. Replace the query with the following code:

CREATE OR REPLACE TABLE `bqml\_lab.embeddings` AS
   SELECT \* FROM ML.GENERATE\_EMBEDDING( MODEL `bqml\_lab.embedding\_model`,
   ( SELECT
   title,
   url,
   abstract AS content
   FROM
   `bqml\_lab.patent\_data`
   LIMIT 25000))
   WHERE LENGTH(ml\_generate\_embedding\_status) = 0;
6. Click **Run**. The query may take 30 minutes or longer to complete.

Click **Check my progress** to verify the objective.
Create a table named 'embeddings' by using a BigQuery ML model

7. Replace the query with the following code:

CREATE OR REPLACE VECTOR INDEX my\_index
   ON `bqml\_lab.embeddings`(ml\_generate\_embedding\_result)
   OPTIONS(index\_type = 'IVF',
   distance\_type = 'COSINE',
   ivf\_options = '{"num\_lists":500}');
8. Click **Run**. The query will take a few minutes to run.

Click **Check my progress** to verify the objective.
Create a vector index on the 'embeddings' table

9. Enter the following code to check the status of the index:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `89ad84e5235e6633` | Provenance: `extracted_page`

SELECT table\_name,
   index\_name,
   index\_status,
   coverage\_percentage,
   last\_refresh\_time,
   disable\_reason
   FROM `{{{project\_0.project\_id | "Project ID"}}}.bqml\_lab.INFORMATION\_SCHEMA.VECTOR\_INDEXES`;
10. Click **Run**. The index is ready to be used when the `coverage_percentage` column value is greater than 0 and the `last_refresh_time` column value isn't NULL. If the index is not ready the first time you run the above query rerun it occasionally to check on the index status. Continue the lab when you see results indicating the index is ready to use.

### Perform a text similarity search using the vector index

You will use the `VECTOR_SEARCH` function to search for entries relevant to your search term which is the phrase "improving online shopper search results" in this example. The model you use to generate the embeddings when searching must be the same as the one you use to generate the embeddings in the table you are comparing against, otherwise the search results won't be accurate.

1. In the BigQuery query tab replace the code with the following:

SELECT query.query, base.title, base.content
   FROM VECTOR\_SEARCH(
   TABLE `bqml\_lab.embeddings`, 'ml\_generate\_embedding\_result',
   (
   SELECT ml\_generate\_embedding\_result, content AS query
   FROM ML.GENERATE\_EMBEDDING(
   MODEL `bqml\_lab.embedding\_model`,
   (SELECT 'improving online shopper search results' AS content))
   ),
   top\_k => 5, options => '{"fraction\_lists\_to\_search": 0.01}');
2. Click **Run**.
3. Optional: If you want to try other searches replace `'improving online shopper search results'` in the code with a different search.

Click **Check my progress** to verify the objective.
Perform a text similarity search using the vector index

## Congratulations!

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `157a9a2efce35683` | Provenance: `extracted_page`

You created an AI model, embeddings for your data, a vector index, and queried using the index to find the items most closely related to your search term.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `2f84ac3c1a20645a` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `fa03afab026a90c3` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `61a21d7ccbcd7919` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `436a1dde96c38285` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `e916a665787dd688` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `ee044294848afcc3` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `59ebfd2f6f166b0d` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `43b2d446eea7ecbb` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `ec0d87d0a0f858f4` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `7f2fd23df5984f7d` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `569e859379d37275` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `fe988ff8227636f9` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `4bfd7e5af5c29e0c` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `98cec202a3a0727e` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `529436d0f4fbe849` | Provenance: `extracted_page`

- Now that you've mastered a simple pipeline, you're ready for a more advanced challenge. Try the next lab in this series: **Validate Data Quality in a Batch Pipeline with Dataflow job builder**, where you'll learn to use custom Python functions and handle data errors.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `4456fbf6b070c926` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `5108858a806542aa` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `8df81f5307e21423` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `a7351a307cd171d6` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `4f3763c4edbe3892` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `edef60d5c3b4d629` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `608bb154fe00e6a5` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `2902611e743de475` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `b06bb7c42d83065a` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `5c3e72b7df49bd20` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `9660b75b648e15e3` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `71d8f0863d3c41bc` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348

#### Checkpoints

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn to set up IAM permissions and use private IP addresses for your Datafow jobs.

### Objectives

- Use IAM permissions that affect whether a job can be launched.
- Use Private IP addresses for your Dataflow jobs.

## Setup and requirements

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `c7baa3604b96ba58` | Provenance: `extracted_page`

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

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a Cloud Storage bucket

1. In Cloud Shell, to set up your variables, run the following command:

PROJECT=`gcloud config list --format 'value(core.project)'`
   USER\_EMAIL=`gcloud config list account --format "value(core.account)"`
   REGION={{{ project\_0.default\_region | "REGION" }}}
2. Create a Cloud Storage bucket:

gcloud storage buckets create gs://$PROJECT --project=$PROJECT

Click **Check my progress** to verify the objective.
Create a Cloud Storage bucket.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `915758ce4c3c2b78` | Provenance: `extracted_page`

## Task 2. Launch a Dataflow job

In this task, you try to run a Dataflow job. It will initially fail because of the lack of IAM permissions. After you assign the required role, the job runs successfully.

1. Firstly, verify the IAM roles associated with the account:

gcloud projects get-iam-policy $PROJECT \
   --format='table(bindings.role)' \
   --flatten="bindings[].members" \
   --filter="bindings.members:$USER\_EMAIL"
2. Attempt to launch a Dataflow job:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs

This will fail as expected because of missing IAM permissions.

3. Add the Dataflow Admin role to the user account:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/dataflow.admin
4. Launch the Dataflow job again:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs
5. On the Google Cloud console title bar, type **Dataflow** in the Search field, then click **Dataflow** in the **Products & Pages** section.

Please wait for about 5 minutes for your job to complete before you proceed.

Click **Check my progress** to verify the objective.
Launch a Dataflow job.

## Task 3. Launch in private IPs

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `0b9128c6f6f72b85` | Provenance: `extracted_page`

In this task, you first try to launch a Dataflow job with the **--disable-public-ips** directive. It will fail in the first attempt because the network does not have Private Google Access (PGA) turned on. You configure PGA and re-run the command to launch the job.

1. In Cloud Shell, to launch a Dataflow job using the **--disable-public-ips** directive, run the following command:
   gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips

This job will fail as expected because PGA is not turned on.

2. To verify, go to the **Google Cloud console**, on the **Navigation menu**, click **Dataflow > Jobs**, and notice that job2 failed.
3. Click on **job2**, then scroll to the bottom to click on "SHOW" next to *Logs* to see the cause of error.
4. In Cloud Shell, run the following commands to give the user the required role to enable PGA, and then enable PGA:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/compute.networkAdmin
   gcloud compute networks subnets update default \
   --region=$REGION \
   --enable-private-ip-google-access
5. Repeat step 1:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `4a7b8c161f514258` | Provenance: `extracted_page`

gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips
6. In the **Google Cloud console**, on the **Navigation menu**, click **Compute Engine > VM Instances**, and notice that the VM launched has no external IP address.

**Note:** The VM instance will be deleted once the job status will change to succeeded.

Click **Check my progress** to verify the objective.
Launch in Private IPs.

## Congratulations!

This concludes the lab. In the lab, you used the correct IAM roles to launch a Dataflow job. Next, you changed the subnet to Private Google Access and launched the VMs that do not use an external IP address as part of your Dataflow job.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `9c8d212bdb69f748` | Provenance: `extracted_page`

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `3d2a2c087e419f72` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613

#### Checkpoints

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

Prerequisites:

- Basic familiarity with Java.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `68f673868a286fee` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `2b06e0ab45b1c0e6` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `d43a79921591067e` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `53b0f3e65fb82d41` | Provenance: `extracted_page`

Apache Beam is an open source, advanced, unified and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis..

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 1\_Basic\_ETL/labs
export BASE\_DIR=$(pwd)

#### Modifying the pom.xml file

Before you can begin editing the actual pipeline code, you need to add in necessary dependencies.

1. Add the following dependencies to your `pom.xml` file, which is located in `1_Basic_ETL/labs` , inside the dependencies tag:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `9d2e8364b6ea15d0` | Provenance: `extracted_page`

<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-core</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-direct-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-io-google-cloud-platform</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-google-cloud-dataflow-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-extensions-google-cloud-platform-core</artifactId>
<version>${beam.version}</version>
</dependency>

2. A `<beam.version>` tag has already been added in the `pom.xml` to indicate which version of Beam to install.
3. Save the file.
4. Lastly, download these dependencies for use in your pipeline:

# Download dependencies listed in pom.xml
mvn clean dependency:resolve

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the shell to clone a repository containing scripts for generating synthetic web server logs:

# Change to the directory containing the relevant code
cd $BASE\_DIR/../..
# Create GCS buckets and BQ dataset
source create\_batch\_sinks.sh
# Run a script to generate a batch of web server log events
bash generate\_batch\_events.sh
# Examine some sample events
head events.json

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `00baa8bb6d2f7a89` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://<YOUR-PROJECT-ID>/events.json`.

2. Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

1. Open up `MyPipeline.java` in your IDE, which can be found in `1_Basic_ETL/labs/src/main/java/com/mypackage/pipeline`. Make sure the following packages are imported:

import com.google.gson.Gson;
import org.apache.beam.runners.dataflow.options.DataflowPipelineOptions;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.PipelineResult;
import org.apache.beam.sdk.io.TextIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.schemas.JavaFieldSchema;
import org.apache.beam.sdk.schemas.annotations.DefaultSchema;
import org.apache.beam.sdk.transforms.DoFn;
import org.apache.beam.sdk.transforms.ParDo;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `f879d068dbcc97d0` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/Pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/PipelineOptions.html) object and the final line of the method runs the pipeline.

Pipeline pipeline = Pipeline.create(options);
// Do stuff
pipeline.run();

All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html). To create your pipeline’s initial `PCollection`, apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.

There are two kinds of root transforms in the Beam SDKs: Read and Create. Read transforms read data from an external source, such as a text file or a database table. Create transforms create a `PCollection` from an in-memory `java.util.Collection` and are especially useful for testing.

The following example code shows how to apply a `TextIO.Read` root transform to read data from a text file. The transform is applied to a `Pipeline` object p, and returns a pipeline data set in the form of a `PCollection<String>`. "ReadLines" is your name for the transform, which will be helpful later when working with larger pipelines:

PCollection<String> lines = pipeline.apply("ReadLines", TextIO.read().from("gs://path/to/input.txt"));

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `5ccc829b6fe77894` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called “input” and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [TextIO.read()](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/TextIO.html) transform.
5. Add any appropriate import statements to the top of `MyPipeline.java`, in this case `import org.apache.beam.sdk.values.PCollection;`

## Task 3. Run your pipeline to verify that it works

- Return to the terminal and return to `$BASE_DIR` folder and execute the `mvn compile exec:java` command:

cd $BASE\_DIR
# Set up environment variables
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME}
**Note:** In Case build fails, run the command: **mvn clean install**

At the moment, your pipeline doesn’t actually do anything; it simply reads in data. However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Adding in a transformation

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `c98a814f587df255` | Provenance: `extracted_page`

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/PTransform.html) class. At runtime, these operations will be performed on a number of independent workers. The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Final Output PCollection] = [Initial Input PCollection].apply([First Transform])
.apply([Second Transform])
.apply([Third Transform]);

For this task, use a new sort of transform: [a ParDo](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/ParDo.html). `ParDo` is a Beam transform for generic parallel processing. The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

`ParDo` is useful for a variety of common data processing operations, including:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6db8e14b67b18197` | Provenance: `extracted_page`

- Filtering a data set. You can use `ParDo` to consider each element in a `PCollection` and either output that element to a new collection, or discard it.
- Formatting or type-converting each element in a data set. If your input `PCollection` contains elements that are of a different type or format than you want, you can use `ParDo` to perform a conversion on each element and output the result to a new `PCollection`.
- Extracting parts of each element in a data set. If you have a `PCollection` of records with multiple fields, for example, you can use a `ParDo` to parse out just the fields you want to consider into a new `PCollection`.
- Performing computations on each element in a data set. You can use `ParDo` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

1. To complete this task, write a `ParDo` transform that reads in a JSON string representing a single event, parses it using [Gson](https://github.com/google/gson), and outputs the custom object returned by Gson.

`ParDo` functions can be implemented in two ways, either inline or as a static class. Write inline `ParDo` functions like this:

pCollection.apply(ParDo.of(new DoFn<T1, T2>() {
@ProcessElement
public void processElement(@Element T1 i, OutputReceiver<T2> r) {
// Do something
r.output(0);
}
}));

Alternatively, they can be implemented as static classes that extend [DoFn](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/DoFn.html). This allows them to be more easily integrated with testing frameworks:

static class MyDoFn extends DoFn<T1, T2> {
@ProcessElement
public void processElement(@Element T1 json, OutputReceiver<T2> r) throws Exception {
// Do something
r.output(0);
}
}

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6bc7ba109c37925e` | Provenance: `extracted_page`

And then, within the pipeline itself:

[Initial Input PCollection].apply(ParDo.of(new MyDoFn());

2. In order to use `Gson`, you will need to create an inner class inside of `MyPipeline`. To take advantage of Beam Schemas, add the @DefaultSchema annotation. More on that later. Here’s an example of how to use `Gson`:

// Elsewhere
@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
String field2;
}
// Within the DoFn
Gson gson = new Gson();
MyClass myClass = gson.fromJson(jsonString, MyClass.class);

3. Name your inner class `CommmonLog`. To construct this inner class with the right state variables, refer to the sample JSON above: the class should have one state variable for every key in the incoming JSON, and this variable should agree in type and name with the value and key.
4. Use `String` for the "timestamp" for now, `Long` for "INTEGER" (BigQuery Integer is INT64), `Double` for "FLOAT" (BigQuery FLOAT is FLOAT64), and match the following BigQuery schema:

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

## Task 5. Writing to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a `CommonLog` for each element. The next step is to write these `CommonLog` objects into a BigQuery table.

While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script.

You can examine the dataset:

# Examine dataset
bq ls
# No tables yet
bq ls logs

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `62f43e49e1363279` | Provenance: `extracted_page`

To output your pipeline’s final `PCollection`s, you apply a Write transform to that `PCollection`. Write transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use Write to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `TextIO.Write` transform to write a `PCollection` of String to a text file:

PCollection<String> pCollection = ...;
pCollection.apply("WriteMyFile", TextIO.write().to("gs://path/to/output"));

1. In this case, instead of using `TextIO.write()`, use [BigQueryIO.write()](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html).

This function requires a number of things to be specified, including the specific table to write to, the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform [*will* create tables that don't exist](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.CreateDisposition.html#CREATE_IF_NEEDED) and [*won't* write to a non-empty table](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.WriteDisposition.html#WRITE_EMPTY).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `c9efd0f2d17b0140` | Provenance: `extracted_page`

Since the addition of Beam Schemas to the SDK, you can instruct the transform to infer the table schema from the object passed to it using `.useBeamSchema()` and by marking the input type. Alternatively, you can explicitly provide the schema with `.withSchema()` but would need to build a BigQuery TableSchema object to pass. Because you annotated the `CommonLog` class with `@DefaultSchema(JavaFieldSchema.class)`, each transform is aware of the names and types of the fields in the object, including `BigQueryIO.write()`.

2. Examine the various alternatives in the ['Writing' section of BigQueryIO](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html). In this case, since you annotated your `CommonLog` object, utilize `.useBeamSchema()`, and target `<YOUR-PROJECT-ID>:logs.logs` table like this:

pCollection.apply(BigQueryIO.<MyObject>write()
.to("my-project:output\_dataset.output\_table")
.useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
);
**Note:** WRITE\_TRUNCATE will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. WRITE\_APPEND or WRITE\_EMPTY are safer.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6f8186b49b361f52` | Provenance: `extracted_page`

The set of all available types in Beam Schemas can be found in the [Schema. FieldType](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/schemas/Schema.FieldType.html) documentation. All the possible BigQuery datatypes in [Standard SQL](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types) that can be used can be found in the [setType](https://developers.google.com/resources/api-libraries/documentation/bigquery/v2/java/latest/com/google/api/services/bigquery/model/TableFieldSchema.html#setType-java.lang.String-) documentation and if you're curious, inspect the Beam Schema to BigQuery [conversion](https://github.com/apache/beam/blob/2bd3c5c0860846d47218b2d8715dc84e2161bdcc/sdks/java/io/google-cloud-platform/src/main/java/org/apache/beam/sdk/io/gcp/bigquery/BigQueryUtils.java#L424).

## Task 6. Run your pipeline

Return to the terminal, change the value of the `RUNNER` environment variable to `DataflowRunner` and run your pipeline using the same command as earlier. Once it has started, navigate to the [Dataflow](https://console.cloud.google.com/dataflow) product page and note the arrangement of your pipeline. If you gave your transforms names, they will be displayed. Clicking on each one will reveal in real time the number of elements being processed each second.

The overall shape should be a single path, starting with the Read transform and ending with the Write transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `ecea31f3d7ab9d1a` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export PIPELINE\_FOLDER=gs://${PROJECT\_ID}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER}"

- Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `1fc6828fe07b9578` | Provenance: `extracted_page`

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would allow you also to pipelines to run.

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Creating a JSON schema file

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `69ae787d766af5eb` | Provenance: `extracted_page`

While you didn't have to pass a `TableSchema` object to the `BigQueryIO.writeTableRows()` transform since you utilized `.usedBeamSchema()` , you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Open up the terminal and navigate back to the main directory. Run the following command to grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra sed commands are to build a full JSON object that DataFlow will expect.

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Writing a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

To complete this task, use the IDE to create a `.js` file with the contents below and then copy it to Google Cloud Storage.

1. Copy the function below to its own `transform.js` file in the 1\_Basic\_ETL/ folder:

function transform(line) {
return line;
}

2. Then run the following to copy the file to Google Cloud Storage:

cd 1\_Basic\_ETL/
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Writing a JavaScript User-Defined Function

## Task 3. Running a Dataflow Template

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `a3a89ac912e8b138` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a job name for your Dataflow job.
4. For **Regional endpoint** select  region.
5. Under Dataflow template, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section - NOT the Streaming section.
6. For **Cloud Storage input path**, enter the path to `events.json` in the form `gs://<YOUR-PROJECT-ID>/events.json`
7. For **Cloud Storage location of your BigQuery schema file**, write the path to your schema.json file, in the form `gs://<YOUR-PROJECT-ID>/schema.json`
8. For **BigQuery output table**, enter `<myprojectid>:logs.logs`
9. For **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
10. For **Temporary location**, enter a second new folder within this same bucket.
11. Leave **Encryption** at **Google-managed key**.
12. Click to open **Optional Prameters**.
13. For **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js` , in the form `gs://<YOUR-PROJECT-ID>/transform.js`
14. For **Javascript UDF name**, enter `transform`
15. Click the **Run job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `16ac8d2ae667a4be` | Provenance: `extracted_page`

1. Recall the [code for the Dataflow Template](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) you just used.
2. Scroll down to the main method. The code should look familiar to the pipeline you authored!

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `d07acb47718fabad` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
- It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L142) transform.
- The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L144) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
- The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L148) uses a library function to convert the JSON into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L344).
- The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L151) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible. It also is using

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `02f4ffae23df1348` | Provenance: `extracted_page`

an explicitally set schema, vs one inferred from Beam schema using `.useBeamSchema()` as you did.

3. Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `2dee7c2f654fb87f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614

#### Checkpoints

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn how to:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

**Prerequisites:**

- Basic familiarity with Python.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `aeb125a37be862e3` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `c5dbb2d0a5c2dd71` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f5881e3f04d57003` | Provenance: `extracted_page`

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

### Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

Apache Beam is an open source, advanced, unified, and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `30d44728eec0457e` | Provenance: `extracted_page`

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis.

#### Open the appropriate lab

- Return to the terminal in your IDE, and copy and paste the following command:

cd 1\_Basic\_ETL/lab
export BASE\_DIR=$(pwd)

#### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal, create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the terminal to clone a repository containing scripts for generating synthetic web server logs:

cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
bash generate\_batch\_events.sh
head events.json

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `410aa639ae808e36` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

2. In another browser tab, navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, you can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

1. In your file explorer, navigate to the lab folder `1_Basic_ETL/lab` and click **my\_pipeline.py**. This will open the file in an editor panel. Make sure the following packages are imported:

import argparse
import time
import logging
import json
import apache\_beam as beam
from apache\_beam.options.pipeline\_options import GoogleCloudOptions
from apache\_beam.options.pipeline\_options import PipelineOptions
from apache\_beam.options.pipeline\_options import StandardOptions
from apache\_beam.runners import DataflowRunner, DirectRunner
from apache\_beam.options.pipeline\_options import WorkerOptions

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `ebee009a1b91b5c0` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) object and the final line of the method runs the pipeline:

options = PipelineOptions()
# Set options
p = beam.Pipeline(options=options)
# Do stuff
p.run()

- All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pvalue.html). To create your pipeline’s initial `PCollection`, you will need to apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.
- There are two kinds of root transforms in the Beam SDKs: **Read** and **Create**. **Read** transforms read data from an external source, such as a text file or a database table. **Create** transforms create a `PCollection` from an in-memory `list` and are especially useful for testing.

The following example code shows how to apply a `ReadFromText` root transform to read data from a text file. The transform is applied to a `Pipeline` object, `p`, and returns a pipeline dataset in the form of a `PCollection[str]` (using notation coming from [parameterized type hints](https://beam.apache.org/documentation/sdks/python-type-safety/#parameterized-type-hints)). *"ReadLines"* is your name for the transform, which will be helpful later when working with larger pipelines.

lines = p | "ReadLines" >> beam.io.ReadFromText("gs://path/to/input.txt")

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f15b78344e678d5e` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called *“input”* and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [`textio.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) transform.
5. Add any appropriate import statements to the top of `my_pipeline.py`.
6. To save your work, click on **File** and select **Save** in the top navigation menu.

## Task 3. Run your pipeline to verify that it works

- Return to the terminal, and return to the `$BASE_DIR` folder and execute the following commands. Be sure to set the `PROJECT_ID` environment variable before running the pipeline:

cd $BASE\_DIR
# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DirectRunner \
--machine\_type=e2-standard-2

At the moment, your pipeline doesn’t actually do anything; it simply reads in data.

However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Google Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Add in a transformation

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `02264b9c0c244ad7` | Provenance: `extracted_page`

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.ptransform.html#apache_beam.transforms.ptransform.PTransform) class. At runtime, these operations will be performed on a number of independent workers.

The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, represented by the pipe operator `|` in Python, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Output\_PCollection] = ([Input\_PCollection] | [First Transform]
| [Second Transform]
| [Third Transform])

For this task, you will use a new sort of transform, [a ParDo](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.ParDo). `ParDo` is a Beam transform for generic parallel processing.

The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `902b26ff0d4f8874` | Provenance: `extracted_page`

`ParDo` is useful for a variety of common data processing operations, however there are special `PTransform`s in Python to make the process simpler, including:

- **Filtering a dataset.** You can use `Filter` to consider each element in a `PCollection` and either output that element to a new `PCollection`, or discard it depending on the output of a Python callable which returns a boolean value.
- **Formatting or type-converting each element in a dataset.** If your input `PCollection` contains elements that are of a different type or format than you want, you can use `Map` to perform a conversion on each element and output the result to a new `PCollection`.
- **Extracting parts of each element in a dataset.** If you have a `PCollection` of records with multiple fields, for example, you can also use `Map` or `FlatMap` to parse out just the fields you want to consider into a new `PCollection`.
- **Performing computations on each element in a dataset.** You can use `ParDo`, `Map`, or `FlatMap` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

To complete this task, you need to write a `Map` transform that reads in a JSON string representing a single event, parses it using the Python [`json` package](https://docs.python.org/3/library/json.html), and outputs the dictionary returned by `json.loads`.

`Map` functions can be implemented in two ways, either *inline* or via a *predefined callable*. You write inline `Map` functions like this:

p | beam.Map(lambda x : something(x))

Alternatively, `beam.Map` can be used with a Python callable defined earlier in the script:

def something(x):
y = # Do something!
return y
p | beam.Map(something)

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `bc515dcaf96084a2` | Provenance: `extracted_page`

If you need more flexibility, than `beam.Map` (and other lightweight `DoFn`s) offers, then you can implement `ParDo` with custom `DoFn`s that subclass [DoFn](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.DoFn). This allows them to be more easily integrated with testing frameworks.

class MyDoFn(beam.DoFn):
def process(self, element):
output = #Do Something!
yield output
p | beam.ParDo(MyDoFn())

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 5. Write to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a Python dictionary for each element. The next step is to write these objects into a BigQuery table.

1. While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script. You can examine the dataset using the following code:

# Examine dataset
bq ls
# No tables yet
bq ls logs

To output your pipeline’s final `PCollection`s, you apply a *Write* transform to that `PCollection`. *Write* transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use *Write* to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `WriteToText` transform to write a `PCollection` of string to a text file:

p | "WriteMyFile" >> beam.io.WriteToText("gs://path/to/output")

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `df8cecd6cdcd1b79` | Provenance: `extracted_page`

2. In this case, instead of using `WriteToText`, use [`WriteToBigQuery`](https://beam.apache.org/releases/pydoc/2.9.0/apache_beam.io.gcp.bigquery.html).

This function requires a number of things to be specified, including the specific table to write to and the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform *will* create tables that don't exist and *won't* write to a non-empty table.

3. However, we do need to specify our schema. There are two ways to do this. We can specify the schema as a single string or in JSON format. For example, suppose our dictionary has three fields: name (of type `str`), ID (of type `int`) and balance (of type `float`). Then we can specify the schema in a single line:

table\_schema = 'name:STRING,id:INTEGER,balance:FLOAT'

Or specify it as JSON:

table\_schema = {
"fields": [
{
"name": "name",
"type": "STRING"
},
{
"name": "id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "balance",
"type": "FLOAT",
"mode": "REQUIRED"
}
]
}

In the first case (the single string), all fields are assumed to be `NULLABLE`. We can specify the mode if we use the JSON approach instead.

4. Once we have defined the table schema, then we can add the sink to our DAG:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `d6b4aaa9e7a2486b` | Provenance: `extracted_page`

p | 'WriteToBQ' >> beam.io.WriteToBigQuery(
'project:dataset.table',
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
**Note:** `WRITE_TRUNCATE` will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. `WRITE_APPEND` or `WRITE_EMPTY` are safer.

Remember to define the table schema **and** add the BigQuery sink to your pipeline. Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 6. Run your pipeline

1. Return to the terminal, and run your pipeline using almost the same command as earlier. However, now use the `DataflowRunner` to run the pipeline on Dataflow.

# Set up environment variables
cd $BASE\_DIR
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipelines
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--machine\_type=e2-standard-2

The overall shape should be a single path, starting with the `Read` transform and ending with the `Write` transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `4a37a94d5da61f2a` | Provenance: `extracted_page`

**Note:** 
If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to `DirectRunner` to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by `DirectRunner`.

2. Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if there were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would also allow you to run pipelines.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `b18cb9024a2fdce9` | Provenance: `extracted_page`

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Create a JSON schema file

Just like before, you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Return to the terminal in your IDE. Run the following commands to navigate back to the main directory, then grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra `sed` commands are to build a full JSON object that Dataflow will expect.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `a4bb0e47e44dea39` | Provenance: `extracted_page`

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Write a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

1. To complete this task, create a **New File** in the **dataflow\_python** folder in the file explorer of your IDE.
2. To create **New File**, click on **File >> New >> Text File**.
3. Rename the file name as **transform.js**, to rename the file name right click on it.
4. Open **transform.js file** in the editor panel, click on the file to open it.
5. Copy the function below to the transform.js file and save it:

function transform(line) {
return line;
}

6. Then run the following to copy the file to Google Cloud Storage:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Write a JavaScript user-defined function in Javascript file

## Task 3. Run a Dataflow Template

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f11f026a5d120bac` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a Job name for your Dataflow job.
4. Under **Dataflow template**, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section, NOT the Streaming section.
5. Under **Cloud Storage Input File**, enter the path to `events.json` in the form
6. Under **Cloud Storage location of your BigQuery schema file**, write the path to your `schema.json` file, in the form
7. Under **BigQuery output table**, enter
8. Under **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
9. Under **Temporary location**, enter a second new folder within this same bucket.
10. Leave **Encryption** at **Google-managed encryption key**.
11. Click to open **Optional Prameters**.
12. Under **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js`, in the form
13. Under **JavaScript UDF name**, enter `transform`.
14. Uncheck **Use default machine type**.
15. Under **General purpose**, choose the following:

Series: **E2**   
    Machine type: **e2-standard-2 (2 vCPU, 8 GB memory)**
16. Click **Run Job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

The code for the Dataflow Template you just used is located in this [TextIOToBigQuery](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) guide.

- Scroll down to the main method. The code should look familiar to the pipeline you authored!

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `6c49670c5b41a7a7` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
  - It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) transform.
  - The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
  - The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L103) uses a library function to convert the Json into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L324).
  - The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L106) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `5a9062aed99f9e10` | Provenance: `extracted_page`

Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `f258906a38410d2e` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620

#### Checkpoints

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

Basic familiarity with Java.

## Setup and requirements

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `e133fedf65ba2131` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `fc8c62c8dc301400` | Provenance: `extracted_page`

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `77a6b9f0b5fdd6c2` | Provenance: `extracted_page`

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Part 1: Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 1. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 3\_Batch\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `80bae03cf7a70262` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://my-project-id/events.json`.

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click *Check my progress* to verify the objective.
Generate synthetic data

## Task 2. Sum pageviews per user

1. Open up `BatchUserTrafficPipeline.java` in your IDE, which can be found in `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing.

2. The next step in the pipeline is to aggregate the events by each unique `user_id` and count pagviews for each. Any easy way to do this on `Rows` or objects with a Beam schema is to use the `Group.byFieldNames()` transform and then perform some aggregations on the resulting group. For example:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `414da509e24dba4e` | Provenance: `extracted_page`

purchases.apply(Group.<MyObject>byFieldNames("userId", "address"));

will return a PCollection of rows with two fields, "key" and "values". The "key" field is itself a `Row` with schema `<userID:STRING, address:STRING>` representing every unique combination of `userID` and `address`. The "values" field is of type `ITERABLE[ROW[MyObject]]` containing all of the objects in that unique group.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING, streetAddress:STRING} |
| values | ITERABLE[ROW[Purchase]] |

3. This is most useful when you can perform aggregate calculations on this grouping and name the resulting fields, like so:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"));

This returns a "key" "value" `Row`, as opposed to "values" plural.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING} |
| value | ROW{numPurchases: INT64, totalSpendCents: INT64, largestPurchases: INT64} |

The [Sum](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Sum.html) and [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html) transforms are perfect for this use. Sum and Count are examples of [Combine](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Combine.html) transforms that can act on groups of data.

**Note:** In this example you could aggregate on any of the fields for `Count.combineFn()`, or even on the wildcard field `*`, as this transform is simply counting how many elements are in the entire group.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `8a956bbe1427579a` | Provenance: `extracted_page`

4. The next step in the pipeline is to aggregate events by user\_id, sum the pageviews, and also calculate some additional aggregations on num\_bytes, for example total user bytes.

To complete this task, add another transform to the pipeline which groups the events by `user_id` and then performs the relevant aggregations. Keep in mind the input, the CombineFns to use, and how you name the output fields.

## Task 3. Flatten the schema

At this point, your new transform is returning a `PCollection` with schema `<Key,Value>` as already mentioned. If you run your pipeline as is, it will be written to BigQuery as two nested [RECORDS](https://cloud.google.com/bigquery/docs/nested-repeated), even though there is essentially only one row of values in each.

1. You can avoid this by adding a `Select` transform like the following:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"))
.apply(Select.fieldNames("key.userId", "value.numPurchases", "value.totalSpendCents", "value.largestPurchases")

This will retain the relevant field names in the new flattened Schema, and remove "key" and "value".

2. To complete this task, add a `Select` Transform to flatten the schema of your new row.

**Note:** Remember to change the object hint in `BigQueryIO.<CommonLog>write()` to `<Row>` if you haven't already.

## Task 4. Run your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `ea2e753cb1423e59` | Provenance: `extracted_page`

- Return to Cloud Shell and execute the following command to run your pipeline using the Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchUserTrafficPipeline.java).

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchUserTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by user and running your pipeline

## Task 5. Verify results in BigQuery

1. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.
2. If you are curious, comment out your `Select` transform step and re-run the pipeline to see the resulting BigQuery schema.

## Part 2: Aggregating site traffic by minute

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `5662435a6f09d489` | Provenance: `extracted_page`

In this part of the lab, you create a new pipeline called BatchMinuteTraffic. BatchMinuteTraffic expands on the basic batch analysis principles used in BatchUserTraffic and, instead of aggregating by users across the entire batch, aggregates by when events occurred.

- In the IDE, open up the file `BatchMinuteTrafficPipeline.java` inside `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

## Task 1. Add timestamps to each element

An unbounded source provides a timestamp for each element. Depending on your unbounded source, you may need to configure how the timestamp is extracted from the raw data stream.

However, bounded sources (such as a file from TextIO, as is used in this pipeline) do not provide timestamps.

1. You can parse the timestamp field from each record and use the [WithTimestamps](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/WithTimestamps.html) transform to attach the timestamps to each element in your PCollection:

PCollection<MyClass> unstamped = ...;
PCollection<MyClass> stamped =
unstampedLogs.apply(WithTimestamps.of((MyClass m) -> org.joda.time.Instant.parse(m.getTimestamp())));

2. To complete this task, add a transform to the pipeline that adds timestamps to each element of the pipeline.

## Task 2. Window into one-minute windows

Windowing subdivides a `PCollection` according to the timestamps of its individual elements. Transforms that aggregate multiple elements, such as `GroupByKey` and Combine, work implicitly on a per-window basis — they process each `PCollection` as a succession of multiple, finite windows, though the entire collection itself may be of unbounded size.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `a700c3d5015d6364` | Provenance: `extracted_page`

You can define different kinds of windows to divide the elements of your `PCollection`. Beam provides several windowing functions, including:

- Fixed-time windows
- Sliding-time windows
- Per-session windows
- Single global window
- Calendar-based windows (not supported by the Beam SDK for Python)

In this lab, you use fixed-time windows. A fixed-time window represents a consistent duration, non-overlapping time interval of consistent duration in the data stream. Consider windows with a five-minute duration: all of the elements in your unbounded `PCollection` with timestamp values from 0:00:00 up to (but not including) 0:05:00 belong to the first window, elements with timestamp values from 0:05:00 up to (but not including) 0:10:00 belong to the second window, and so on.

1. Implement a fixed-time window with a one-second duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that windows elements into windows one minute long.

To learn more about other types of windowing, read [the section on window functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions) in the Apache Beam documentation.

## Task 3. Count events per window

Next, the pipeline needs to compute the number of events that occurred within each window. In the BatchUserTraffic pipeline, a Sum transform was used to sum per key. However, unlike in that pipeline, in this case the elements have been windowed and the desired computation needs to respect window boundaries.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `06aa5f2ef2f3f349` | Provenance: `extracted_page`

Despite this new constraint, the Combine transform is still appropriate. That’s because Combine transforms automatically respect window boundaries.

1. Refer to the documentation for [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) for how to add a new transform that counts the number of elements per window.

As of Beam 2.22, the best option to count elements of rows while windowing is to use `Combine.globally(Count.<T>combineFn()).withoutDefaults()` (that is, without using full-on SQL, which we will cover more in the next lab). This transform will output type `PCollection<Long>` which, you'll notice, is no longer using Beam schemas.

2. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) if you get stuck.

## Task 4. Convert back to a row and add timestamp

In order to write to BigQuery, each element needs to be converted back to a Row object with "pageviews" as a field and additional field called "minute". The idea is to use the boundary of each window as one field and the combined number of pageviews as the other.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `52e2ddf21c3139af` | Provenance: `extracted_page`

Thus far, the elements have always conformed to a Beam schema once converted from a JSON String to CommonLog object, and sometimes reverting back to Row object. The original schema was inferred from the CommonLog POJO via the `@DefaultSchema(JavaFieldSchema.class)` annotation and any subsequently added/deleted fields were specified in pipeline transforms. However, at this point in the pipline, as per the output of the Count transform, every element is of type Long. Therefore, a new Row object will need to be created from scratch.

1. Schemas can be created and registered manually as follows. This code would be added outside the main() method, similar to the `CommonLog` object definition:

// Define the schema for the records.
Schema appSchema =
Schema
.builder()
.addInt32Field("appId")
.addStringField("description")
.addDateTimeField("rowtime")
.build();

2. Subsequent `Row` objects of this schema could then be created in a PTransform, potentially based on inputs such as a `Long`, like:

Row row =
Row
.withSchema(appSchema)
.addValues(1, "Some cool app", new Date())
.build();

3. Usually Beam will require an indication of the new schema on the PTransform if the transform is creating a new row as opposed to mutating a previous one:

.apply().setRowSchema(appSchema)

More on creating versus inferring schemas in [Apache's Beam SQL walkthrough](https://beam.apache.org/documentation/dsls/sql/walkthrough/).

One other issue, at this point, is that the Count transform is only providing elements of type Long that no longer bear any sort of timestamp information.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `3ee15b0561b7b33a` | Provenance: `extracted_page`

In fact, however, they do, though not in so obvious a way. Apache Beam runners know by default how to supply the value for a number of additional parameters, including event timestamps, windows, and pipeline options; see [Apache's DoFn parameters documentation](https://beam.apache.org/documentation/programming-guide/#other-dofn-parameters) for a full list.

4. To complete this task, write a ParDo function that accepts elements of type Long and emits elements of type Row with schema type `pageViewsSchema`, which has been provided for you, and that has an additional input parameter of type [IntervalWindow](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/IntervalWindow.html). Use this additional parameter to create an instance of [Instant](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html), and use this to derive a string representation for the minute field":"

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.start().getMillis());
...
r.output(...);
}

## Task 5. Run the pipeline

- Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `6638da5b73dbcb2c` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchMinuteTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by minute and running the pipeline

## Task 6. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `d9ea84572dcfcdf7` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `42f449e8b27c962f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

**NOTE:** Lab level is **advanced** and skilled knowledge of python is required.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `12bedd744f366376` | Provenance: `extracted_page`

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

## Part A. Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Workbench instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform**, or else you can go to [Agent Platform Dashboard](https://console.cloud.google.com/agent-platform/dashboard?) and click on **Enable APIs > Enable**.
2. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
3. Click **Create New**.
4. **Configure the Instance**:

| **Name** | **Region** | **Zone** | **Advanced Options (Optional)** |
| --- | --- | --- | --- |
| lab-workbench |  |  | If needed, click "Advanced Options" for further customization (e.g., machine type, disk size) |

5. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `ced68765048ecf93` | Provenance: `extracted_page`

6. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.
7. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Enable Notebook API

1. In the terminal you just opened, run the following command to verify that the Notebook API is enabled.

gcloud services enable notebooks.googleapis.com

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `d6ea26b8fe097a4a` | Provenance: `extracted_page`

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 2. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE environment, run the following commands:

# Change directory into the lab
cd 3\_Batch\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `c6e5f670fb9a40f9` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 3. Sum page views per user

This task has two mini challenges. You can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

In the file explorer, navigate to below mentioned path and open the `batch_user_traffic_pipeline.py` file.

training-data-analyst/quests/dataflow\_python/3\_Batch\_Analytics/lab

### Mini Challenge - #TODO 1:

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing and are marked as `#TODOs`.

This is a data modeling task. In this step, you should consider, after you group all the log events by user, what information do you want to calculate for each one?

You need to define the structure (the schema) that will hold the results of your aggregation. You must look at the CommonLog class to see what fields are available to aggregate.

### How to solve it:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `d1d2700cf967b140` | Provenance: `extracted_page`

1. **Identify the Key:** The class name is `PerUserAggregation`, so the primary piece of information you need to keep is the `user_id`.
2. **Choose Metrics to Calculate:** What can you calculate from a user's collection of `CommonLog` entries?

- **A count:** How many times did the user access the server?
   - **A sum:** What is the total number of bytes (num\_bytes) they downloaded?
   - **A min/max:** What was their first and last activity timestamp?
3. For example:

user\_id: str
page\_views: int
...

### Mini Challenge - #TODO 2:

This is a technical requirement of the Apache Beam framework. The challenge is testing your knowledge of how Beam handles custom data types.

When Apache Beam runs a pipeline, it often needs to send data between different computers (called workers). To do this, it must **serialize** your Python object (like a `PerUserAggregation instance`) into a stream of bytes, send it over the network, and then **deserialize** it back into an object on the other side. A `Coder` is the object that tells Beam how to perform this serialization and deserialization.

If you don't tell Beam how to encode/decode your custom `PerUserAggregation` class, the pipeline will fail with an error.

### How to solve it:

The solution is right in the line above the `#TODOs`. Beam provides a `RowCoder` that works perfectly with NamedTuple classes. You simply need to register a `RowCoder` for your new PerUserAggregation class, just as it was done for `CommonLog`.

4. For example:

beam.coders.registry.register\_coder(PerUserAggregation, ...)

## Task 4. Run your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `064ef9896edafe5f` | Provenance: `extracted_page`

Return to the Terminal and execute the following command to run your pipeline using the Cloud Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

- In below code snippet, replace `ENTER_REGION_ID` and `ENTER_ZONE_ID` field as per the table below

| **Region** | **Zone** |  |
| --- | --- | --- |
|  |  |  |

- Replace the regional and zonal values as per your lab specifications.

# 1. Set all environment variables
export GCE\_METADATA\_MTLS\_MODE=none
export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export ZONE=ENTER\_ZONE\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export MACHINE\_TYPE=e2-standard-2
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
# 2. Double-check the input file exists
# This command should NOT return an error.
echo "Verifying input file exists at ${INPUT\_PATH}..."
gcloud storage ls ${INPUT\_PATH}
# 3. Execute the pipeline script
echo "Running the Dataflow pipeline..."
python3 batch\_user\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--worker\_machine\_type=${MACHINE\_TYPE} \
--worker\_zone=${ZONE} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_path=${INPUT\_PATH} \
--table\_name=${TABLE\_NAME}

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `3e8e8be0ce248038` | Provenance: `extracted_page`

- You can check your submitted job in the [Dataflow Dashboard](https://console.cloud.google.com/dataflow/jobs?)
- Once job status is successful, let's verify results in BigQuery. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by user and running your pipeline

## Part B. Aggregating site traffic by minute

In this part of the lab, you create a new pipeline called `batch_minute_traffic`. It expands on the basic batch analysis principles used in `batch_user_traffic` and, instead of aggregating by users across the entire batch, aggregates by when events occurred. There are again multiple `#TODOs` which basically you need to fix or can take help from the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py)

In the IDE, navigate to below path and open the file `batch_minute_traffic_pipeline.py`.

3\_Batch\_Analytics/lab

**Note:** Before start working with the main script(batch\_minute\_traffic\_pipeline.py), make sure you go through the two helper files **pipeline\_utils.py** and **setup.py**. To run our dataflow jobs, we will take help of these helper files as pipeline\_utils holds custom Python logic (classes and functions) in a separate module that can be packaged and sent to remote Dataflow workers. Whereas, setup.py acts as the instruction manual for Dataflow, telling it exactly how to bundle your pipeline\_utils.py file into a proper package to be installed on every worker.

## Task 5. Add timestamps to each element

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `8e7cd328ba9c9559` | Provenance: `extracted_page`

These `#TODOs` items guide you through building a classic time-series aggregation pipeline in Apache Beam. Each one represents a core concept in batch and stream processing.
The goal of this pipeline is to process a JSON file of web events (events.json), count how many events occurred every minute, and write these minute-by-minute counts to a BigQuery table.

The pipeline flow looks like this:
`Read Text` -> `Parse to CommonLog` -> `TODOs` -> `Write to BigQuery`

The `#TODOs` are the core concept of the pipeline, where the actual aggregation logic happens.

### Mini Challenge - #TODO 1:

You have a collection of CommonLog objects. The next step in the pipeline is to group these events by time (WindowByMinute). Apache Beam cannot do this unless it knows the **event time** for each piece of data. Your challenge is to tell Beam how to find this timestamp within your `CommonLog` object.

### How to solve it:

1. The `add_timestamp` function (defined in pipeline\_utils.py) parses the timestamp string from each log record and attaches it to the element as a proper Beam timestamp, which is required for windowing.
2. For Example:

| 'AddEventTimestamp' >> beam.Map(...)

## Task 6. Window into one-minute windows

Let's move to second task of the script where we transform groups elements as per the challenge.

### Mini Challenge - #TODO 2:

3. This transform groups elements into fixed-size, non-overlapping windows of 60 seconds (one minute) based on their event timestamps.
4. For Example:

| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(...))

5. To learn more about other types of windowing, read the Apache Beam documentation [Section 8.2. Provided windowing functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `b1c4f47135be9550` | Provenance: `extracted_page`

## Task 7. Count events per window

Let's move to the third task of the script where we count events per window.

### Mini Challenge - #TODO 3:

6. This combiner counts the number of elements within each one-minute window. Use `.without_defaults()` to make sure that no output is generated for empty windows.
7. For Example:

| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn())...()

8. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) if you get stuck.

## Task 8. Convert back to a row and add timestamp

Let's move to the final task of the script where we convert back to a row and add timestamp

### Mini Challenge - #TODO 4:

9. The `GetTimestampFn` (defined in pipeline\_utils.py) takes the integer count for each window and formats it into a dictionary, adding the window's start time as a string to match the BigQuery schema.
10. To complete this task, write a `ParDo function` that accepts elements of type int, passes in the additional parameter to access window information. Note that the timestamp field in the BigQuery table schema is a STRING, so you will have to convert the timestamp to a string.
11. For Example:

| "AddWindowTimestamp" >> beam.ParDo(...())
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
table\_name,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)

## Task 9. Run the pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `02584a0f3594c4b7` | Provenance: `extracted_page`

Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally. For now, we run the pipeline using `Dataflow`.

- Replace the regional and zonal values as per your lab specifications.

| **Region** |  |  |
| --- | --- | --- |
|  |  |  |

export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export MACHINE\_TYPE=e2-standard-2
pip install "apache-beam[dill]"
python3 batch\_minute\_traffic\_pipeline.py \
--project ${PROJECT\_ID} \
--region ${REGION} \
--worker\_machine\_type ${MACHINE\_TYPE} \
--staging\_location ${PIPELINE\_FOLDER}/staging \
--temp\_location ${PIPELINE\_FOLDER}/temp \
--runner ${RUNNER} \
--input\_path ${INPUT\_PATH} \
--table\_name ${TABLE\_NAME} \
--setup\_file ./setup.py

## Task 10. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by minute and running the pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `4192d508c6142801` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b46c23aefbdfec3c` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622

#### Checkpoints

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to BatchMinuteTrafficPipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `37aad7367b61c1ed` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `029afafa616128c7` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `f81ab2c364521f91` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 5\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

#### Set up the data environment

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `e73276b67d0f7b7e` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In previous labs, you used [TextIO.read()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.html) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `5b64635b1ee1b980` | Provenance: `extracted_page`

To read from Pub/Sub using Apache Beam’s IO connectors, open the file `StreamingMinuteTrafficPipeline.java` and add a transform to the pipeline that uses the [PubsubIO.readStrings()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.html#readStrings--) function. This function returns an instance of [PubsubIO.Read](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html), which has a method for specifying the source topic as well as the [timestamp attribute](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html#withTimestampAttribute-java.lang.String-). Note that there is already a command-line option for the Pub/Sub topic name. Set the timestamp attribute to “timestamp”, which corresponds to an attribute that will be added to each Pub/Sub message. In the event that message publication time is sufficient, this step would be unnecessary.

**Note:** Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e. late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload.You can see the client code generating the messages you'll use in [Github](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `cae00473176ed494` | Provenance: `extracted_page`

To complete this task, add a transform that reads from the Pub/Sub topic specified by the `inputTopic` command-line parameter. Then, use the provided `DoFn`, `JsonToCommonLog`, to convert each JSON string into a `CommonLog` instance. Collect the results from this transform into a `PCollection` of `CommonLog` instances.

## Task 2. Window the data

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/5_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java) if you get stuck.

### Window into one-minute windows

1. Implement a fixed-time window with a one-minute duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `windowDuration` seconds long, with `windowDuration` as another command-line parameter.

## Task 3. Aggregate the data

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b260403701160971` | Provenance: `extracted_page`

In the previous lab, you used the [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) transform to count the number of events per window. Do the same here.

### Count events per window

1. To count the number of events within a non-global window, you can write code like the following:

PCollection<Long> counts = pColl.apply("CountPerWindow",
Combine.globally(Count.<MyClass>combineFn()).withoutDefaults());

2. As before, you would need to convert back from the `<Long>` value to a `<Row>` value and extract the timestamp as follows:

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.end().getMillis());
Row row = Row.withSchema(appSchema)
.addValues(.......)
.build()
...
r.output(...);
}

3. Remember to indicate the schema for serialization purposes as such:

apply().setRowSchema(appSchema)

4. To complete this task, pass the windowed `PCollection` as input to a transform that counts the number of events per window.
5. Add an additional transform to convert the results back to a PCollection of `Row`s with the schema `pageviewsSchema` that has been provided for you.

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `d83d807e71d25058` | Provenance: `extracted_page`

This task makes use of code that has been provided.

To complete this task:

1. Create a new command-line parameter called `aggregateTableName` for the table intended to house aggregated data.
2. Add a transform, as before, that writes to BigQuery and uses `.useBeamSchema()`.

**Note:** When in a streaming context, `BigQueryIO.write()` does not support `WriteDisposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

#### BigQuery insertion method

`BigQueryIO.Write` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing).

In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via `.withMethod()`, and also set the frequency with `.withTriggeringFrequency(org.joda.time.Duration)`.

Refer to the [BigQueryIO.Write.Method documentation](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.Method.html) to learn more.

rowsPCollection.apply("WriteToBQ",
BigQueryIO.<Row>write().to(myTableName).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_APPEND)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

### Write raw data to BigQuery

To complete this task:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `8ae70a4419db5cd5` | Provenance: `extracted_page`

1. Find the command-line parameter for the name of the table intended to house the raw data.
2. Examine the pipeline branch that has been authored for you already. It is capturing processing time in addition to the event time.

## Task 5. Run your pipeline

1. To run your pipeline, construct a command resembling the example below:

**Note:** It may need to be modified to reflect the names of any command-line options that you have included.

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--workerMachineType=e2-standard-2 \
--workerDiskType=compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--aggregateTableName=${AGGREGATE\_TABLE\_NAME} \
--rawTableName=${RAW\_TABLE\_NAME}"

2. Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `68b51056b2b528a8` | Provenance: `extracted_page`

**Note:** There is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate, then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the logs.minute\_traffic table with something like the following query:

SELECT minute, pageviews
FROM `logs.windowed\_traffic`
ORDER BY minute ASC

You should see that the number of pageviews hovered around 100 views a minute.

Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

2. Now, enter the following query:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `9c536cf0b6bc7a9f` | Provenance: `extracted_page`

SELECT
UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(processing\_timestamp) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(event\_timestamp)) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Data Studio, a lightweight data visualization and BI engine.

3. To enable Data Studio:

- Visit [Data Studio](https://datastudio.google.com).
- Click **Create** in the upper left.
- Click **Report**.
- In the Account Setup screen, enter **Country** and **Company** name.
- Accept the Data Studio Terms of Service and click **Continue**.
- Select **No** for receiving **Tips and recommendations, Product announcements** and **Market research**.
- Click **Continue**.
- Return to the BigQuery UI.

4. In the BigQuery UI, click on the **Open in** button and choose **Data Studio**.

This will open a new window.

5. Select the existing bar chart. In the right-hand panel, change the chart type to **scatter chart**.
6. In the **Setup** column of the panel on the right-hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `33b9fe07acf219b3` | Provenance: `extracted_page`

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Data Studio window.
2. Then, to turn on lag, return to the window containing IDE Terminal.
3. Next, stop the running script using `CTRL+C` in the Terminal.
4. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Data Studio view as before.

The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## End your lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b8667625204d3288` | Provenance: `extracted_page`

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `599dca0095e00e36` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623

#### Checkpoints

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to batch\_minute\_traffic\_pipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `a7d69ca1ae709084` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `593c87bea85ab4ad` | Provenance: `extracted_page`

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

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `2bee7e47ae11fd9a` | Provenance: `extracted_page`

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

### Open the appropriate lab

- In your terminal, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 5\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `3c874eb5df638306` | Provenance: `extracted_page`

3. Finally, grant the `dataflow.worker` role to the Compute Engine default service account:

PROJECT\_ID=$(gcloud config get-value project)
export PROJECT\_NUMBER=$(gcloud projects list --filter="$PROJECT\_ID" --format="value(PROJECT\_NUMBER)")
export serviceAccount=""$PROJECT\_NUMBER"-compute@developer.gserviceaccount.com"

4. In the Cloud Console, navigate to **IAM & ADMIN > IAM**, click on **Edit principal** icon for `Compute Engine default service account`.
5. Add **Dataflow Worker** as another role and click **Save**.

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In the previous labs, you used [`beam.io.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

1. In the file explorer, navigate to `training-data-analyst/quest/dataflow_python/5_Streaming_Analytics/lab/` and open the `streaming_minute_traffic_pipeline.py` file.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `c232f7d588b176c1` | Provenance: `extracted_page`

- To read from Pub/Sub using Apache Beam’s IO connectors, add a transform to the pipeline which uses the [`beam.io.ReadFromPubSub()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.pubsub.html?highlight=pubsub#apache_beam.io.gcp.pubsub.ReadFromPubSub) class. This class has attributes for specifying the source topic as well as the `timestamp_attribute`. By default, this attribute is set to the message publishing time.

**Note:** 
Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e., late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload. You can see the [client code generating the messages you'll use here](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

To complete this task:

- Add a transform that reads from the Pub/Sub topic specified by the `input_topic` command-line parameter.
- Then, use the provided function, `parse_json` with `beam.Map` to convert each JSON string into a `CommonLog` instance.
- Collect the results from this transform into a `PCollection` of `CommonLog` instances using `with_output_types()`.

2. In the first `#TODO`, add the following code:

beam.io.ReadFromPubSub(input\_topic)

## Task 2. Window the data

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `230fb5cd8f63033b` | Provenance: `extracted_page`

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/5_Streaming_Analytics/solution/streaming_minute_traffic_pipeline.py) if you get stuck.

### Window into one-minute windows

To complete this task:

1. Add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `window_duration` seconds long, with `window_duration` as another command-line parameter.
2. Use the following code to add a transform to your pipeline that windows elements into one-minute windows:

"WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60))

## Task 3. Aggregate the data

In the previous lab, you used the [`CountCombineFn()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.combiners.html#apache_beam.transforms.combiners.Count) combiner to count the number of events per window. Do the same here.

### Count events per window

To complete this task:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `08214595a8140b23` | Provenance: `extracted_page`

1. Pass the windowed `PCollection` as input to a transform that counts the number of events per window.
2. After this, use the provided `DoFn`, `GetTimestampFn`, with `beam.ParDo` to include the window start timestamp.
3. Use the following code to add a transform to your pipeline that counts the number of events per window:

"CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

To complete this task:

- Create a new command-line parameter called `agg_table_name` for the table intended to house aggregated data.
- Add a transfrom as before that writes to BigQuery.

**Note:** 
When in a streaming context, `beam.io.WriteToBigQuery()` does not support `write_disposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

### BigQuery insertion method

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `4e971dbf75519ee3` | Provenance: `extracted_page`

`beam.io.WriteToBigQuery` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing). In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via the `method` keyword argument, and also set the frequency with the `triggering_frequency` keyword argument. Learn more from the [Write data to BigQuery section of the apache\_beam.io.gcp.bigquery module documentation](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.bigquery.html#apache_beam.io.gcp.bigquery.WriteToBigQuery).

- Use the following code to add a transform to your pipeline that writes aggregated data to the BigQuery table.

'WriteAggToBQ' >> beam.io.WriteToBigQuery(
agg\_table\_name,
schema=agg\_table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_APPEND
)

## Task 5. Run your pipeline

- Return to the terminal and execute the following code to run your pipeline:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `86cce003a254d56c` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--agg\_table\_name=${AGGREGATE\_TABLE\_NAME} \
--raw\_table\_name=${RAW\_TABLE\_NAME}
**Note:** If you get a Dataflow pipeline failed error saying that it is unable to open the `pipeline.py` file, run the pipeline again and it should run with no issues.

Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors. Note that there is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `ac014d809517ce0f` | Provenance: `extracted_page`

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate. Then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the `logs.minute_traffic` table with the following query:

SELECT timestamp, page\_views
FROM `logs.windowed\_traffic`
ORDER BY timestamp ASC

You should see that the number of pageviews hovered around 100 views a minute.

2. Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

3. Now, enter the following query:

SELECT
UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(TIMESTAMP(processing\_timestamp)) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(TIMESTAMP(event\_timestamp))) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Looker Studio, a lightweight data visualization and BI engine.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `2295b48d4a2ea1a0` | Provenance: `extracted_page`

4. To enable Looker Studio:

- Visit [Looker Studio](https://lookerstudio.google.com/).
- Click **Create** in the upper left.
- Click **Report**.
- Select **Country** name and enter a **Company** name. Check the checkbox to acknowledge you have read and agree to the Looker Studio Additional Terms, then click **Continue**.
- Select "No" to all options, then click **Continue**.
- Return to the BigQuery UI.

5. In the BigQuery UI, click on the **Open in** dropdown and choose **Looker Studio**.

This will open a new window.

6. Click **Get Started**.

Notice that default visualizations are created for the data.

7. To remove the default visualizations, right-click on each, and select **Delete**.
8. Click **Add a chart** on the top menu bar.
9. Select the **Scatter chart** type.
10. In the **Data** column of the panel on the right hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `b5fd4d7f36a92c11` | Provenance: `extracted_page`

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Looker Studio window.
2. Then, to turn on lag, return to the terminal and stop the running script using `CTRL+C`.
3. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Looker Studio view as before. The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `a8146e4b2654ebe0` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `13ebc13621e1aedb` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab you:

- Implement a pipeline that has branches
- Filter data before writing
- Handle data as a `<Row>` object
- Add custom command line parameters to a pipeline

### Prerequisites

Basic familiarity with Java

In the previous lab, you created a basic extract-transform-load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure though. In this lab, you build a more sophisticated, non-sequential pipeline.

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery.

In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very-low-cost highly durable storage service, Coldline storage in Google Cloud Storage.

## Setup and requirements

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `d2c68ba3e2500599` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `bb231535d087e2b7` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `32cf7d8d8157dc7b` | Provenance: `extracted_page`

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

### Multiple transforms process the same PCollection

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `555f03afc4426489` | Provenance: `extracted_page`

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.
One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections.

[PCollection1] = [Initial Input PCollection].apply([A Transform])
[PCollection2] = [Initial Input PCollection].apply([A Different Transform])

### Implementing a branching pipeline

If you get stuck in this or later sections, refer to [the solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- Create a new terminal in your IDE environment if you haven't already, and then copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Setup the data environment

1. Open up `MyPipeline.java` in your IDE, which can be found in `2_Branching_Pipelines/labs/src/main/java/com/mypackage/pipeline`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `f8826708a1db308a` | Provenance: `extracted_page`

pipeline.apply("ReadFromGCS", TextIO.read().from(input))
.apply("ParseJson", ParDo.of(new JsonToCommonLog()))
.apply("WriteToBQ",
BigQueryIO.<CommonLog>write().to(output).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [TextIO.write()](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/io/TextIO.Write.html) before each element is converted from Json to `<CommonLog>`.

If you get stuck in this or later sections, refer to the solution, which can be found in the [training-data-analyst file](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java)

### First, why schemas?

Schemas provide us a type-system for Beam records that is independent of any specific programming-language type. There might be multiple Java classes that all have the same schema (for example a Protocol-Buffer class or a POJO class), and Beam will allow us to seamlessly convert between these types. Schemas also provide a simple way to reason about types across different programming-language APIs.

A PCollection with a schema does not need to have a Coder specified, as Beam knows how to encode and decode Schema rows. Beam uses a special coder to encode schema types. Before the introduction of the Schema API, Beam would have to know how to encode all objects in the pipeline.

## Task 2. Filter data by field

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `49b266ca75d38f48` | Provenance: `extracted_page`

At the moment, the new pipeline doesn’t actually consume less resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data. The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data needs to be sent to BigQuery.

Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary.

While you could write a `DoFn` that transforms each object and only returns a subset of the fields, Apache Beam provides a rich variety of [relational transforms](https://beam.apache.org/documentation/programming-guide/#using-schemas) for `PCollection`s that have a schema. The fact that each record is composed of named fields allows for simple and readable aggregations that reference fields by name, similar to the aggregations in a SQL expression.

`Select` and `DropFields` are two of these transforms:

PCollection<MyClass> pCollection = ...;
pCollection.apply("SelectUserState", Select.fieldNames("state")));

PCollection<MyClass> pCollection = ...;
pCollection.apply("DropPII", DropFields.fields("ssn", "state"));

**Important:** Each of these examples will return `PCollection<Row>` instead of `PCollection<MyClass>`. The `Row` class can support any schema and can be considered a generic schematized object. Any `PCollection` with a schema can be cast as a `PCollection` of rows.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `b752003f54225a7c` | Provenance: `extracted_page`

Both of the above transforms will not return a full `CommonLog` object, since fields are being removed, and the transform will thus revert to returning a `Row`. While you could create a new named schema or register an intermediate POJO schema, it's easier to just use `Row` for the time being.

- To complete this task, add the following imports and change the set of fields that are saved in BigQuery so that only those analysts intend to use are sent by adding one of these transforms to the pipeline.

import org.apache.beam.sdk.values.Row;
import org.apache.beam.sdk.schemas.transforms.Select;
import org.apache.beam.sdk.schemas.transforms.DropFields;

**Remember:** If you already have the BigQueryIO.`<CommonLog>`write() method chained, you will need to change it to `<Row>` because of the new type.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. The previous task demonstrated one method: using a Schema Transform. In this implementation, you filtered out parts of each element, resulting in a new `Row` object with a schema and a subset of the fields remaining. You can just as easily be used to filter out entire elements, as in the example below:

purchases.apply(Filter.<MyObject>create()
.whereFieldName(“costCents”, (Long c) -> c > 100 \* 20)
.whereFieldName(“shippingAddress.country”, (String c) -> c.equals(“de”));
**Note:** This Filter transform, org.apache.beam.sdk.schemas.transforms.Filter, is not to be confused with the older, non-schema Filter Function org.apache.beam.sdk.transforms.Filter

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `cc82d51c29a43cf5` | Provenance: `extracted_page`

- To complete this task, first, add the below import statements to your code and then add a Filter transform to the pipeline. You may filter on whatever criteria you wish. You may need to add type hints to your lambda function, i.e. (Integer c) -> c > 100.

import org.apache.beam.sdk.schemas.transforms.Filter;

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* json file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

The pipeline currently uses a `PipelineOptionsFactory` to generate an instance of a custom class called Options, but this class doesn’t change anything from the `PipelineOptions` class, so it is effectively an instance of `PipelineOptions`:

public interface Options extends PipelineOptions {
}
public static void main(String[] args) {
Options options = PipelineOptionsFactory.fromArgs(args).withValidation().as(Options.class);
run(options);
}

The [PipelineOptions](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/options/PipelineOptions.html) class interprets command-line arguments that follow the format:

--<option>=<value>

However, it is a small set of predefined parameters; you can see the get- functions [here](https://beam.apache.org/releases/javadoc/2.12.0/index.html?org/apache/beam/runners/dataflow/options/DataflowPipelineOptions.html).

To add a custom parameter, do two things.

1. First, add a state variable to the Options class, as in the example below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `c24cfef58e37b362` | Provenance: `extracted_page`

public interface Options extends PipelineOptions {
@Description("My custom command line argument.")
@Default.String("DEFAULT")
String getMyCustomOption();
void setMyCustomOption(String myCustomOption);
}

2. Second, register your interface with `PipelineOptionsFactory` inside the main() method and then pass the interface when creating the `PipelineOptions` object. When you register your interface with `PipelineOptionsFactory`, the --help can find your custom options interface and add it to the output of the --help command. `PipelineOptionsFactory` will also validate that your custom options are compatible with all other registered options.

The following example code shows how to register your custom options interface with `PipelineOptionsFactory`:

PipelineOptionsFactory.register(Options.class);
Options options = PipelineOptionsFactory.fromArgs(args)
.withValidation()
.as(Options.class);

3. To access a command-line parameter in code, simply call the parameter’s get function:

String myCustomOption = option.getMyCustomOption();

4. To complete this task, first add the following import statements and then add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name and update the pipeline code to access those parameters instead of constants.

import org.apache.beam.sdk.options.Default;
import org.apache.beam.sdk.options.Description;

## Task 5. Add NULLABLE fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then a resulting BigQuery table with a schema that reflects this.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `3efe9caf404cbb68` | Provenance: `extracted_page`

Javax notations can be added to your Class definition, which are then incorporated into the Apache Beam schema like this:

@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
@javax.annotation.Nullable String field2;
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the class definition.

## Task 6. Run your pipeline from the command line

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}"

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `5ef536162b4d7a59` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click *Check my progress* to verify the objective.
Run your pipeline from the command line

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `3b5197945027c26d` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `d5392fd35a54fd05` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Implement a pipeline that has branches.
- Filter data before writing.
- Add custom command-line parameters to a pipeline.

Prerequisites:

- Basic familiarity with Python.

In the previous lab, you created a basic Extract-Transform-Load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure, though. In this lab, you build a more sophisticated, non-sequential pipeline.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `8dc0fd7fbbb7ca09` | Provenance: `extracted_page`

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery. In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very low-cost, highly durable storage service: Coldline storage in Google Cloud Storage.

## Setup and requirements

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `96ea476dc6635516` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `91622373ddcdff9d` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Multiple transforms process the same PCollection

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `6f1ca1236197ebc0` | Provenance: `extracted_page`

One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections:

[PCollection1] = [Initial Input PCollection] | [A Transform]
[PCollection2] = [Initial Input PCollection] | [A Different Transform]

## Implementing a branching pipeline

If you get stuck in this or later sections, the solution is available from the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- In the terminal in your IDE environment, and run the following commands:

# Change directory into the lab
cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal in your IDE environment, run the commands below create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `7d34df30ae20d5e5` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

1. Open up `my_pipeline.py` in your IDE, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/labs/`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

(p
| 'ReadFromGCS' >> beam.io.ReadFromText(input)
| 'ParseJson' >> beam.Map(parse\_json)
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
output,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
)

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [`textio.WriteToText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.WriteToText) before each element is converted from `json` to `dict`.

If you get stuck in this or later sections, refer to the solution, which can be found on the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Filter data by field

At the moment, the new pipeline doesn’t actually consume fewer resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `4f190682734c9e6a` | Provenance: `extracted_page`

The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data necessarily need to be sent to BigQuery.

1. Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary. Since we have parsed the JSON elements into dictionaries, we can easily use the `pop` method to drop a field from within a Python callable:

def drop\_field(element):
element.pop('field\_name')
return element

2. To complete this task, use a Python callable with `beam.Map` to drop the field `user_agent`, which our analysts will not be using in BigQuery.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. Since we are working with a PCollection of Python dictionaries, the easiest manner will be to leverage a lambda (anonymous) function as our filter, a function returning a boolean value, with `beam.Filter`. For example:

purchases | beam.Filter(lambda element : element['cost\_cents'] > 20\*100)

- To complete this task, add a `beam.Filter` transform to the pipeline. You may filter on whatever criteria you wish, but as a suggestion, try eliminating rows where `num_bytes` is greater than or equal to 120.

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* JSON file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `194e1fcd8e67d231` | Provenance: `extracted_page`

Currently, we use an `ArgumentParser` to read in and parse command-line arguments. We then pass these arguments into the `PipelineOptions()` object we specify when creating our pipeline:

parser = argparse.ArgumentParser(description='...')
# Define and parse arguments
options = PipelineOptions()
# Set options values from options
p = beam.Pipeline(options=options)

The [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) is used to interpret the options being read by the `ArgumentParser`. To add a new command-line argument to the parser, we can use the syntax:

parser.add\_argument('--argument\_name', required=True, help='Argument description')

To access a command-line parameter in code, parse the arguments and refer to the field in the resulting dictionary:

opts = parser.parse\_args()
arg\_value = opts.arg\_name

- To complete this task, add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name, and update the pipeline code to access those parameters instead of constants.

## Task 5. Add nullable fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then for the resulting BigQuery table.

We can update the JSON BigQuery schema by adding a new property `mode` for a field we wish to be nullable:

{
"name": "field\_name",
"type": "STRING",
"mode": "NULLABLE"
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the BigQuery schema.

## Task 6. Run your pipeline from the command line

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `47ff242a666f342e` | Provenance: `extracted_page`

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline/pipeline\_output
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}
**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `d0a6529480133f09` | Provenance: `extracted_page`

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right-hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once the pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click **Check my progress** to verify the objective.
Run your pipeline from the command line

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `a534fa54864ff3ed` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654

#### Checkpoints

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
  1. Writing a composite transform for more modular code.
  2. Writing a transform that emits multiple outputs of different types.
  3. Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `55368056166b644c` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `be617f4fc4037976` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `f56061bcc9329555` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Lab part 1. Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

commonLogs
.apply("WindowCommonLogs",
Window.into(
FixedWindows.of(
Duration.standardMinutes(
options.getWindowDuration()))))
.apply("CountEventsPerWindow",
Combine.globally(
Count.<CommonLog>combineFn()).withoutDefaults());

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `2b72d42cbb7f2640` | Provenance: `extracted_page`

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `751d30d7d12412a8` | Provenance: `extracted_page`

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrive after this horizon are simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before.

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In your IDE, open `StreamingMinuteTrafficPipeline.java` which is located in `7_Advanced_Streaming_Analytics/labs/src/main/java/com/mypackage/pipeline`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `d5a799232038800e` | Provenance: `extracted_page`

In Apache Beam, allowed lateness is set using the [withAllowedLateness()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Window.html) method, as in the example below:

PCollection<String> items = ...;
PCollection<String> windowed\_items = items.apply(
Window.<String>into(FixedWindows.of(Duration.standardMinutes(1)))
.withAllowedLateness(Duration.standardDays(1)));

2. To complete this task, examine the windowing transform and add a call to `.withAllowedLateness()`, passing in a valid `Duration` constructed from the appropriate command-line parameter. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

Pipeline designers also have discretion over when to emit preliminary results. For example, say that the watermark for the end of a window has not yet been reached but 75% of the expected data have already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when a trigger's conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `4c955a08372bc923` | Provenance: `extracted_page`

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a `PCollection` by invoking the method `.triggering()` on the result of your `Window.into()` transform. Window.triggering() accepts a [trigger](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Trigger.html) as its argument. Apache Beam comes with a number of provided triggers:

- [AfterWatermark](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterWatermark.html) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterProcessingTime.html) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterPane](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterPane.html) for firing off a property of the elements in the current pane, such as the number of elements that have been assigned to the current pane.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `13f73ed187f4c042` | Provenance: `extracted_page`

This code sample sets a time-based trigger for a `PCollection` which emits results one minute after the first element in that window has been processed. The last line in the code sample, `.discardingFiredPanes()`, sets the window’s accumulation mode:

PCollection<String> pc = ...;
pc.apply(Window.<String>into(FixedWindows.of(1, TimeUnit.MINUTES))
.triggering(AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardMinutes(1))
.discardingFiredPanes());

- To complete this task, add a call to `Window.triggering()` inside the windowing transform, passing in a valid `Trigger`. When designing your trigger, keep in mind this use case, in which data are windowed into one-minute windows and data can arrive late.

If you want an example of a trigger, take a look at the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/7_Advanced_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java).

## Lab part 2. Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the prior lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `30808606107cfc1e` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input for multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `73ac8d7bc8620c7e` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called [`PCollectionTuple`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html). A PCollectionTuple is an immutable tuple of heterogeneously typed [`PCollection`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html), "keyed" by [`TupleTag`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/TupleTag.html).

Here is an example of a `PCollectionTuple` being instantiated with two different types of PCollections. Then, those `PCollection` are retrieved using the [`PCollectionTuple.get()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html#get-org.apache.beam.sdk.values.TupleTag) method:

PCollection<String> pc1 = ...;
PCollection<Integer> pc2 = ...;
TupleTag<String> tag1 = new TupleTag<>();
TupleTag<Integer> tag2 = new TupleTag<>();
PCollectionTuple pcs =
PCollectionTuple.of(tag1, pc1)
.and(tag2, pc2);
PCollection<Integer> pcX = pcs.get(tag1);
PCollection<String> pcY = pcs.get(tag2);

To use this method in the context of a `PTransform,` you can write code like the following example, which assigns a `TupleTag` to an element based on its contents:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `de481c02134c5f5e` | Provenance: `extracted_page`

final TupleTag<String> aTag = new TupleTag<String>(){};
final TupleTag<String> bTag = new TupleTag<String>(){};
PCollectionTuple mixedCollection =
input.apply(ParDo
.of(new DoFn<String, String>() {
@ProcessElement
public void processElement(ProcessContext c) {
if (c.element().startsWith("A")) {
// Emit to main output, which is the output with tag aTag.
c.output(c.element());
} else if(c.element().startsWith("B")) {
// Emit to output with tag bTag.
c.output(bTag, c.element());
}
}
})
// Specify main output. In this example, it is the output
// with tag startsWithATag.
.withOutputTags(aTag,
// Specify the output with tag bTag, as a TupleTagList.
TupleTagList.of(bTag)));
// Get subset of the output with tag bTag.
mixedCollection.get(aTag).apply(...);
// Get subset of the output with tag startsWithBTag.
mixedCollection.get(bTag).apply(...);

- To complete this task, declare two `TupleTag` constants at the top of the class, and change the `JsonToCommonLog` transform so that it returns a `PCollectionTuple` and tags unparsed elements with one tag and parsed elements with the other. Instead of an `if/then/else` block, use a `try/catch` statement.

## Task 2. Make code more modular with a composite transform

Transforms can have a nested structure, where a complex transform performs multiple simpler transforms (such as more than one `ParDo`, `Combine`, `GroupByKey`, or even other composite transforms). These transforms are called composite transforms. Nesting multiple transforms inside a single composite transform can make your code more modular and easier to understand.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `7e8a3348aca26b1e` | Provenance: `extracted_page`

1. To create your own composite transform, create a subclass of the `PTransform` class and override the expand method to specify the actual processing logic. For the `PTransform` class type parameters, you pass the `PCollection` types that your transform takes as input, and produces as output.

The following code sample shows how to declare a `PTransform` that accepts a `PCollection` of strings for input, and outputs a `PCollection` of integers:

#TODO: JsonToRow

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
...
}

2. Within your `PTransform` subclass, you’ll need to override the expand method. The expand method is where you add the processing logic for the `PTransform`. Your override of the expand method must accept the appropriate type of input `PCollection` as a parameter, and specify the output `PCollection` as the return value.

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
@Override
public PCollection<Integer> expand(PCollection<String>) {
...
// transform logic goes here
...
}
}

3. To invoke your transform, use [`PCollection.apply()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html#apply-java.lang.String-org.apache.beam.sdk.transforms.PTransform-) on the `PCollection` and pass an instance of the composite transform:

PCollection<Integer> i = stringPColl.apply("CompositeTransform", new MyCompositeTransform());

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `8f595cda958e77f0` | Provenance: `extracted_page`

4. To complete this task, take the `JsonToCommonLog` transform that you just modified and convert it into a composite transform. Note that this will cause an issue with the current write transform, which expects instances of `CommonLog`. Save the results of the composite transform in a new `PCollectionTuple` and use `.get()` to retrieve the `PCollection` that the write transform expects.

## Task 3. Write malformed data for later analysis

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using [`TextIO.write()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html). However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `594be279ae3a9d1d` | Provenance: `extracted_page`

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pCollection.apply("FireEvery10s",
Window.<String>configure()
.triggering(Repeatedly.forever(
AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardSeconds(10))))
.discardingFiredPanes())

Once you’ve set a `Trigger`, you need to modify the call to `TextIO.write()` to perform the writes. When writing downstream of a windowing transform, chain a call to [`withWindowedWrites()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html#withWindowedWrites) and specify a number of shards so that writing can be done in parallel:

fixedWindowedItems.apply(
"WriteWindowedPCollection",
TextIO
.write()
.to("gs://path/to/somewhere")
.withWindowedWrites()
.withNumShards(NUM\_SHARDS));

- To complete this task, create a new transform using `.get()` on the `PCollectionTuple` to retrieve the malformed data. Use your judgment and knowledge of triggers to set appropriate firing conditions for this trigger.

## Task 4. Run your pipeline

1. To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `3a0362054c65ffe8` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--allowedLateness=${ALLOWED\_LATENESS} \
--outputTableName=${OUTPUT\_TABLE\_NAME} \
--deadletterBucket=${DEADLETTER\_BUCKET}"

The code for this quest includes a script for publishing JSON events using Pub/Sub.

2. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

**Note:** The `true` flag adds late events to the stream.

bash generate\_streaming\_events.sh true

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 5. Test your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `8cb255f28980b911` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages** tab and then click on the **Publish Message** button.
4. On the following page, enter a message to be published.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages.

5. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}/deadletter
gsutil ls $BUCKET
gsutil cat $BUCKET/\*/\*

Click *Check my progress* to verify the objective.
Test your pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `953feca86a3ef08b` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `4b0a5b8e6a1539fc` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
- Writing a composite transform for more modular code.
- Writing a transform that emits multiple outputs of different types.
- Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `f8acfa86c20ec6bc` | Provenance: `extracted_page`

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `b0b71c2c2efdd0ac` | Provenance: `extracted_page`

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

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `543af577411ff7e3` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `382dc831518dc784` | Provenance: `extracted_page`

parsed\_msgs
| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(window\_duration))
| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `bcf09a54b7201f0d` | Provenance: `extracted_page`

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrives after this horizon is simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `ca1e68feadba8a8e` | Provenance: `extracted_page`

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Install required dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../../
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In the file explorer, navigate to `training-data-analyst/quests/dataflow_python/7_Advanced_Streaming_Analytics/lab` and open the `streaming_minute_traffic_pipeline.py` file.

In Apache Beam, allowed lateness is set using the `allowed_lateness` keyword argument with the `AfterWatermark()` trigger within the `WindowInto` PTransform, as in the example below:

items = p | ...
Windowed\_items = items | beam.WindowInto(beam.window.FixedWindows(60), # 1 minute
trigger=AfterWatermark(),
allowed\_lateness=60\*60\*24) # 1 day

2. To complete this task, examine the windowing transform and allowed lateness defined by the command-line argument `allowed_lateness`. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `1a65ced98364becb` | Provenance: `extracted_page`

Pipeline designers also have discretion over when to emit preliminary results. In the previous step we used the AfterWatermark() trigger with a specified allowed lateness. For example, say that the watermark for the end of a window has not yet been reached, but 75% of the expected data has already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when the trigger’s conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a PCollection by setting the `trigger` keyword argument of your `WindowInto` PTransform. Apache Beam comes with a number of provided triggers:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `3d0594bc48fd3a70` | Provenance: `extracted_page`

- [AfterWatermark](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterWatermark) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/pydoc/2.2.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterCount](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing when the number of elements in the window reaches a certain count.

This code sample sets a time-based trigger for a PCollection that emits results one minute after the first element in that window has been processed. In the last line of the code sample, we set the window’s accumulation mode by defining the keyword argument `accumulation_mode` to `AccumulationMode.DISCARDING`:

items = p | ...
windowed\_items = items | beam.WindowInto(FixedWindows(60), # 1 minute
trigger=AfterProcessingTime(60),
accumulation\_mode=AccumulationMode.DISCARDING)

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `8e44a8b2cdc3270d` | Provenance: `extracted_page`

1. To complete this task, add the keyword argument `trigger` to `WindowInto` passing in the `AfterWatermark` trigger. When designing your trigger, keep in mind this use case, in which data is windowed into one-minute windows and data can arrive late. Also, as an argument to the AfterWatermark trigger, add a late trigger for every late element (within the allowed lateness).
   If you are stuck, take a look at the [solution](https://github.com/GoogleCloudPlatform//training-data-analyst/tree/master/quests/dataflow_python/7_Advanced_Streaming_Analytics/solution).
2. Fill out the following `#TODO` near line 113 to set trigger and accumulation mode:

trigger=AfterProcessingTime(120),
accumulation\_mode=AccumulationMode.DISCARDING)

3. Fill out the following `#TODO` near line 119 to set allowed lateness, trigger, and accumulation mode:

trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=int(allowed\_lateness),
accumulation\_mode=AccumulationMode.ACCUMULATING)

## Lab part 2: Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the previous lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `a77f5397864eb7c0` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input the multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `7b5fb29892e396cd` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called `TaggedOutput` to key the outputs of the DoFn with multiple (possibly heterogeneous) outputs.

Here is an example of `TaggedOutput` being used to tag different outputs from a DoFn. Those PCollections are then recovered using the `with_outputs()` method and referenced with the tag name specified in the `TaggedOutput`.

class ConvertToCommonLogFn(beam.DoFn):
def process(self, element):
try:
row = json.loads(element.decode('utf-8'))
yield beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))
except:
yield beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))
…
rows = (p | 'ReadFromPubSub' >> beam.io.ReadFromPubSub(input\_topic)
| 'ParseJson' >> beam.ParDo(ConvertToCommonLogFn()).with\_outputs('parsed\_row', 'unparsed\_row')
.with\_output\_types(CommonLog))
(rows.unparsed\_row | …
(rows.parsed\_row | …

To complete this task, declare two TaggedOutput returns in the `ConvertToCommonLogFn` class as above. In the `try` statement, return the parsed row as an instance of the `CommonLog` class, and in the `catch` statement return the unparsed (decoded) row.

1. Fill out the first `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))

2. Fill out the second `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))

## Task 2. Write malformed data for later analysis

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `af9c2182751da06d` | Provenance: `extracted_page`

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using `beam.io.WriteToText()`. However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pcollection | “FireEvery10s” >> WindowInto(FixedWindows(10)
trigger=AfterProcessingTime(10))
accumulation\_mode=AccumulationMode.DISCARDING

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `5599a0ae803ca5d2` | Provenance: `extracted_page`

Once you’ve set a Trigger, we will need to change the sink from `beam.io.WriteToText()` (which does not support streaming) to `beam.io.fileio.WriteToFiles()` to perform the writes. When writing downstream of a windowing transform, we specify a number of shards so that writing can be done in parallel:

windowed\_items = p | 'WriteWindowedPCollection' >> fileio.WriteToFiles("gs://path/to/somewhere",
shards=int(num\_shards),
max\_writers\_per\_bundle=0)

1. To complete this task, create a new transform using `rows.unparsed_row` as the input to retrieve the malformed data. Use a processing time trigger of 120 seconds for your fixed window of length 120 seconds with accumulation mode set to `AccumulationMode.DISCARDING`.
2. Fill out the `#TODO` to use `beam.fileio.WriteToFiles` to write out to GCS:

fileio.WriteToFiles(output\_path,shards=1,max\_writers\_per\_bundle=0)

## Task 3. Run your pipeline

To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `88adcd3aa938deb1` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export ZONE={{{project\_0.startup\_script.lab\_zone|Zone}}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--allowed\_lateness=${ALLOWED\_LATENESS} \
--table\_name=${OUTPUT\_TABLE\_NAME} \
--dead\_letter\_bucket=${DEADLETTER\_BUCKET} \
--worker\_disk\_type="compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard" \
--worker\_machine\_type=e2-standard-2 \
--allow\_unsafe\_triggers \
--setup\_file=./setup.py

The code for this quest includes a script for publishing JSON events using Pub/Sub. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

**Note:** The `true` flag adds late events to the stream.

cd /home/jupyter/training-data-analyst/quests/dataflow\_python/
bash generate\_streaming\_events.sh true

Click **Check my progress** to verify the objective.
Run your pipeline

## Task 4. Test your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `5f05d33b8468c35a` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages**.
4. Click **Select a Cloud Pub/Sub Subscription to pull messages from\*** and select the my topic subscription from the dropdown.

**Note:** You may need to click refresh to see the subscription.

5. Click the **Publish Message** button.
6. On the following page, enter a message to be published, and then click **Publish**.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
gcloud storage ls $BUCKET/deadletter
gcloud storage cat $BUCKET/deadletter/\*

Click **Check my progress** to verify the objective.
Test your pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `943939dba508d41b` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `e0137f0b9bd1ea80` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234

#### Checkpoints

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Create an alerting policy.
- Perform simple troubleshooting for pipelines.
- See how the Diagnostic and BQ tabs work.
- Explore the Error Reporting page.

### Prerequisites

Basic familiarity with Python.

## Setup and requirements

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `ea6e232d1de8f92e` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `84fb95aae5ba4e7b` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

## Task 1. Create virtual environment and install dependencies

1. Create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

## Task 2. Create alerting policy

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `6a3c6904597f945b` | Provenance: `extracted_page`

In this section, you will create an alert policy that gets triggered when the condition is met.

1. From the left navigation pane, navigate to **Monitoring** > **Alerting**.
2. On the Alerting page, click on **+ CREATE POLICY**.
3. Click on **Select a metric** dropdown and deselect **Active**.

a. Type **Dataflow Job** in filter by resource and metric name and click on **Dataflow Job > Job**. Select `Failed` and click **Apply**.

b. Set **Rolling windows** to 2 mins and **Rolling windows function** to `Sum`.

c. Click **Next**. Set **0** as your **Threshold value**.
4. Click on the **NEXT** button to go to the **Configure notifications and finalize alert** step.
5. On the form that loads, click on the **Notification Channels** drop-down menu, and click on **MANAGE NOTIFICATION CHANNELS**.

This opens a new window that lists the supported notification channel types.

6. Scroll down to the row that says **Email** and click on **ADD NEW** on the far right.

a. For **Email Address**, enter your personal email address.

**Note:** 
   The Google Skills student account email will not work as it is a temporary account.

b. For **Display Name**, enter `Qwiklabs Student`.

c. Click on **Save**. You can now close this window and go back to the previous **Create alerting policy** window.
7. Click on the refresh icon to the left of **MANAGE NOTIFICATION CHANNELS**.
8. Next, click on the **Notification Channels** drop-down menu again. This time you should see the display name of the student account you just added.
9. Check the checkbox to the left of the name **Qwiklabs Student** and click **OK**.
10. Enter `Failed Dataflow Job` as the **Alert Name** in the textbox.
11. Click **Next** again.
12. Review the alert and click **Create Policy**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `bba8c05be200f0a5` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Create Alerting Policy

## Task 3. Failure starting the pipeline on Dataflow

1. Review the code for your pipeline below:

import argparse
import logging
import argparse, logging, os
import apache\_beam as beam
from apache\_beam.io import WriteToText
from apache\_beam.options.pipeline\_options import PipelineOptions
class ReadGBK(beam.DoFn):
def process(self, e):
k, elems = e
for v in elems:
logging.info(f"the element is {v}")
yield v
def run(argv=None):
parser = argparse.ArgumentParser()
parser.add\_argument(
'--output', dest='output', help='Output file to write results to.')
known\_args, pipeline\_args = parser.parse\_known\_args(argv)
read\_query = """(
SELECT
version,
block\_hash,
block\_number
FROM
`bugquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 1
LIMIT
1000000 )
UNION ALL (
SELECT
version,
block\_hash,
block\_number
FROM
`bigquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 2
LIMIT
1000 ) ;"""
p = beam.Pipeline(options=PipelineOptions(pipeline\_args))
(p
| 'Read from BigQuery' >> beam.io.ReadFromBigQuery(query=read\_query, use\_standard\_sql=True)
| "Add Hotkey" >> beam.Map(lambda elem: (elem["version"], elem))
| "Groupby" >> beam.GroupByKey()
| 'Print' >> beam.ParDo(ReadGBK())
| 'Sink' >> WriteToText(known\_args.output))
result = p.run()
if \_\_name\_\_ == '\_\_main\_\_':
logger = logging.getLogger().setLevel(logging.INFO)
run()

2. In **Cloud Shell**, open a new file named `my_pipeline.py`. Copy and paste the code from above into this file and save it, using your preferred text editor (the example below refers to Vim):

vi my\_pipeline.py

3. After you paste the code into the file, be sure to save it.
4. Run the command below to create a storage bucket:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `fbf5f6025f3a6cd2` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

5. Next, you will attempt to launch the pipeline using the command below (note that the command will fail):

# Attempt to launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

The above command to launch the pipeline will fail with a stacktrace similar to the one shown in the screenshot below:

This failure is on the Beam end. In the code, we specify `WriteToText(known_args.output)`.
Since we did not pass in the --output flag, the code did not pass Beam validation, and was not able to launch in Dataflow. As this did not reach Dataflow, no job ID is associated with this launch operation. This means you should not get any alert email in your inbox.

Click *Check my progress* to verify the objective.
Failure starting the pipeline on Dataflow

## Task 4. Invalid BigQuery table

In this section, you try to launch the pipeline again with the required **--output** flag. While this does succeed in launching the Dataflow pipeline, the job will fail after a few minutes because we intentionally add an invalid BigQuery table. This should trigger the alerting policy and result in an alert email being sent.

1. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `dce7f10842da5cc5` | Provenance: `extracted_page`

**Note:** Sometimes, the region your lab is in might have limited resource availability. If running the above script returns a `ZONE_RESOURCE_POOL_EXHAUSTED` error try changing the request by adding this line to change your resource request to a configuration that often has less demand:
`--worker_disk_type=compute.googleapis.com/projects/${PROJECT_ID}/zones/<YOUR-CURRENT-ZONE>/diskTypes/pd-standard`

2. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
3. Click **Jobs**.
4. Click on the Dataflow job listed on that page.

If you wait for about four minutes, you will see that the job fails. This triggers the alerting policy and you can look in your email inbox to view the alert email.

5. Below the Dataflow pipeline job graph, you will see the **Logs** panel. Click **Show**. This will expose the following tabs: **Jobs logs**, **Worker logs**, **Diagnostics**, **BigQuery jobs** and **Data Sampling**.
6. Click on the **Job logs** tab and explore the log entries.
7. Next, click on the **Worker logs** tab and explore those logs as well.

**Note:** 
You will notice that the logs can be expanded when you click on them.
Logs that get repeated can appear in the **Diagnostics** tab.

8. When you click on the **Diagnostics** tab, you will see a clickable link.
9. Click on it and this takes you to the Error Reporting page. This shows us an expanded view of the error. Looking at the stack trace, you will see the issue: a typo in the pipeline code!

In the code, **bigquery** is intentionally misspelled as **bugquery**, so this fails the Dataflow job and triggers the alerting policy to send an email. In the next section, you will fix the code and relaunch the pipeline.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `15ffb2a27eb78571` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Invalid BigQuery table

## Task 5. Too much logging

1. Using a text editor (such as Vim or your preferred editor), open the `my_pipeline.py` file and fix the code by replacing `bugquery` with `bigquery`.

**Note:** 
   In the code, you will find the misspelled **bugquery** in the **SELECT** statement as `bugquery-public-data.crypto_bitcoin.transactions`. Change it to `bigquery-public-data.crypto_bitcoin.transactions`.
2. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner

The pipeline will take about seven minutes to complete.

3. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
4. Click **Jobs**. When you click on this new job, in the job graph page on the far right you should see **Job status** as `succeeded`. If the job is not complete, please wait for it to complete and succeed.
5. Expand on the **Logs** at the bottom and review the logs in the **Worker logs** tab.

In the **Worker logs** tab, you will see log entries with the format `the element is {'version' : ....... }`, as shown in the screenshot below:

These entries are being logged because of the following line in the pipeline code:

logging.info(f"the element is {v}")

6. Click on the **Diagnostics** tab and you will see a message about throttling logs.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `f142f4c9ed7d39a5` | Provenance: `extracted_page`

7. Click on it and navigate to the **Error Reporting** page. Excessive logging is raised as a job insight, with a public doc link showing what the issue is.

The simple fix to this issue would be to remove the logging line of code from your pipeline code and rerun the dataflow pipeline. Upon completion, you should no longer see the same message in the **Diagnostics** tab.

**Note:** You are not required to rerun this pipeline in order to complete this lab.

8. Go back to the Dataflow Jobs page by clicking the back button on your browser.
9. Under the expanded logs panel, click on the **BigQuery jobs** tab. From the **Data Location** drop-down menu, select us (multiple regions in United States) and click on **Load BigQuery jobs**. Then click **Confirm**.

You will see two jobs listed that were part of the pipeline.

10. Click on **Command line** on the far right of the first job, and, on the pop-up, click on **Run in Cloud Shell**.

This will paste the command in your Cloud Shell. Make sure to run the command.

11. The output of the command shows the file locations used to read/write to BigQuery, their size, and how long the job took. If a BigQuery job has failed, this would be the place to look for the cause of failure.

Click *Check my progress* to verify the objective.
Too much logging

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `26d94dfdb4ca818f` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `18374b9d20145120` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248

#### Checkpoints

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/package-summary.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `ff4c7288d9763f1f` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `6fd4e4424787b204` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `3d6e81ab72fc67e8` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

## Lab part 1. Performing unit tests for DoFns and PTransforms

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/transforms/Create.html) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic.

- When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object:

TestPipeline p = TestPipeline.create();

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `6a6b7bcc5c8542c0` | Provenance: `extracted_page`

The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

List<String> input = Arrays.asList(testInput);
// Some code to create a TestPipeline p
outputPColl = p.apply(Create.of(input).apply(...);

Finally, we want to check that the output PCollection matches the expected output. We use the `PAssert` class to verify this. For example, we can use the `containsInAnyOrder` method to verify that the output PCollection has the correct elements:

PAssert.that(outputPColl).containsInAnyOrder(expectedOutput);

## Task 1. Explore the main pipeline code

1. Navigate to **8a\_Batch\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherRecord.java**.

This file contains the definition of the `WeatherRecord` class we will use in our pipeline. The `WeatherRecord` class has an associated schema, and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar. However, note that we must override the `equals` method in defining the class.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `30778caf0fb04c87` | Provenance: `extracted_page`

@Override
public boolean equals(final Object obj){
if(obj instanceof WeatherRecord){
final WeatherRecord other = (WeatherRecord) obj;
return (locId.equals(other.locId))
&& (Double.compare(lat, other.lat) == 0)
&& (Double.compare(lng, other.lng) == 0)
&& (date.equals(other.date))
&& (Double.compare(lowTemp, other.lowTemp) == 0)
&& (Double.compare(highTemp, other.highTemp) == 0)
&& (Double.compare(precip, other.precip) == 0);
} else{
return false;
}
}

Why is this? `PAssert` will use the `equals` method to verify membership in the output `PCollection`. However, the default equals method for a POJO (Plain Old Java Object) only compares the addresses of the objects. We want to be sure that we are instead comparing the contents of the objects. This is simple to do as shown above.

3. Now open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 65) and `ConvertTempUnits` (starting on line 81). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 103). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 123. This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `a9a7bcb87d111583` | Provenance: `extracted_page`

If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 2. Add dependencies for testing

1. Now open **8a\_Batch\_Testing\_Pipeline/lab/pom.xml**.

We need to add a few dependecies for testing. Any Beam Java code for testing must link in `JUnit` and `Hamcrest`. In Maven, we simply need to update the `pom.xml` file.

2. To complete this task, copy and paste the following XML into the `pom.xml` file where noted in a comment:

<dependency>
<groupId>junit</groupId>
<artifactId>junit</artifactId>
<version>4.13.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-core</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-library</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>

Note that the scope for these dependencies is "test". We will need these packages when we run a test with `mvn test`, but not when executing the main pipeline.

## Task 3. Write first DoFn unit test in Apache Beam

1. Now navigate to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java**.

This file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43).

2. First we create a class for testing our pipeline and create a `TestPipeline` object:

@RunWith(JUnit4.class)
public class WeatherStatisticsPipelineTest {
@Rule
public final transient TestPipeline p = TestPipeline.create();

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `75a708c3faae5048` | Provenance: `extracted_page`

We will use this `TestPipeline` object in all of the following tests, though we will not need to worry about side effects of reusing the same object due to the `transient` keyword when creating the object.

3. Now look at the (incomplete) code for our first test:

@Test
@Category(NeedsRunner.class)
public void testConvertCsvToWeatherRecord() throws Exception {
String testInput = "x,31.4,-39.2,2/2/21,4.0,7.5,0.1";
List<String> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(/\* Create PCollection from in-memory object \*/)
.apply(ParDo.of(new ConvertCsvToWeatherRecord()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
// Include PAssert statement to check for correct results
p.run().waitUntilFinish();
}

We annotate the method we will use to test our pipeline with the `@Test` annotation. We create a single test input (`testInput`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a `List` object `input`.

There are a couple of pieces missing in the rest of the code for the test.

4. To complete this task, first add the `Create` transform to convert `input` into a `PCollection`.
5. Second, include a `PAssert` statement using the `containsInAnyOrder` method to compare `input` with `testOutput`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 4. Run first DoFn unit test

1. Create a new terminal in your IDE environment, if you have not already, and paste the following command:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `8bc048c546bbc7b5` | Provenance: `extracted_page`

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

Now we're ready to run our test.

2. To do so, simply run the following command in your terminal:

mvn test

If you correctly completed the previous task, you should see the following in your terminal after the test completes (the exact time elapsed will differ):

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 5.479 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]

## Task 5. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the second unit test (around lines 67-80). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

@Test
@Category(NeedsRunner.class)
public void testConvertTempUnits() throws Exception {
WeatherRecord testInput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
List<WeatherRecord> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(Create.of(input))
.apply(ParDo.of(new ConvertTempUnits()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 39.2, 45.5, 0.1);
PAssert.that(output).containsInAnyOrder(testOutput);
p.run().waitUntilFinish();
}

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `979b9b11883a27c1` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended.

2. Save `WeatherStatisticsPipelineTest.java` and return to your terminal.
3. Once again, execute the follow command to run the tests:

mvn test

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

[ERROR] Failures:
[ERROR] WeatherStatisticsPipelineTest.testConvertTempUnits:76 ParDo(ConvertTempUnits)/ParMultiDo(ConvertTempUnits).output:
Expected: iterable with items [] in any order
but: not matched:

At first glance, this may not seem like the most useful error message. However, we can see that the expected `WeatherRecord` in `testOutput` was not matched. Maybe there is something wrong with how we performed the temperature conversion.

4. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java** and scroll down to the definition of `ConvertTempUnits` (around line 81).
5. To complete this task, find the error in the `DoFn` processing logic and rerun the `mvn test` command to confirm that the test now succeeds. As a reminder, the formula for converting degrees Celsius to Farenheit is given below:

tempF = tempC \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 6. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the final two tests (starting around line 84).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `1385fbf88e761e12` | Provenance: `extracted_page`

The first test we just uncommented is testing the composit `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

@Test
@Category(NeedsRunner.class)
public void testComputeStatistics() throws Exception {
WeatherRecord[] testInputs = new WeatherRecord[3];
//Define Testing Inputs (Omitted here)
List<WeatherRecord> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new ComputeStatistics());
String testOutputs[] = new String[]{"[\"x\",34.2,45.5,0.4]",
"[\"y\",72.5,82.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `ParDo(new DoFn())`.

The final test is for the end-to-end pipeline. In the pipeline code (**WeatherStatisticsPipeline.java**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`.

2. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead:

@Test
@Category(NeedsRunner.class)
public void testWeatherStatsTransform() throws Exception {
String[] testInputs = new String[] //Define Testing Inputs (Omitted here)
List<String> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new WeatherStatsTransform());
String testOutputs[] = new String[]{"[\"x\",38.3,45.5,0.4]",
"[\"y\",54.5,63.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

3. Now return to your terminal and execute the follow command to run the tests one more time:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `0f2e62e5bd01e5a2` | Provenance: `extracted_page`

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 13.602 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0
[INFO]

Click **Check my progress** to verify the objective.
Perform unit tests for DoFns and PTransforms

## Lab part 2. Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Use the [`TestStream`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestStream.html) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect in specific windows.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `67c46484c4818449` | Provenance: `extracted_page`

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. Navigate to **8b\_Stream\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiRide.java**.

This file contains the definition of the `TaxiRide` class we will use in our pipeline. The `TaxiRide` class has an associated schema and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar.

3. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiStreamingPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 94) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 113). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `d6e3f5b5910bc6f1` | Provenance: `extracted_page`

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.).

4. We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

.apply("FilterForPickups", Filter.<TaxiRide>create().whereFieldName("ride\_status", status -> "pickup".equals(status)))

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

.apply("WindowByMinute", Window.<TaxiRide>into(FixedWindows.of(Duration.standardSeconds(60)))
.triggering(AfterWatermark.pastEndOfWindow()
.withLateFirings(AfterProcessingTime.pastFirstElementInPane()))
.withAllowedLateness(Duration.standardMinutes(1))
.accumulatingFiredPanes())

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 1 minute. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > TaxiStreamingPipelineTest.java**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark.

The code from the first test (starting on line 66) is included below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `7c58bd78ddcfc1bf` | Provenance: `extracted_page`

TestStream<String> createEvents = TestStream.create(StringUtf8Coder.of())
.advanceWatermarkTo(startTime)
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime),
TimestampedValue.of(json.format(json, "enroute"),
startTime),
TimestampedValue.of(json.format(json, "pickup"),
startTime))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(1))))
.advanceWatermarkTo(startTime.plus(Duration.standardMinutes(1)))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(2))))
.advanceWatermarkToInfinity();

We create a new `TestStream` using the `create` method while also specifying the coder. We will pass in the JSON message as a string, so we can use the `StringUtf8Coder`. What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

- Set the initial watermark to the variable `startTime` (`Instant(0)`).
- Add three elements to the string with an event timestamp of `startTime`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp of one minute after `startTime`.
- Advance the watermark to one minute past `startTime`, triggering the first window.
- Add another "pickup" event, but with an event timestamp of two minutes after `startTime`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

2. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `bb2812dee9c5e7b6` | Provenance: `extracted_page`

PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
IntervalWindow window2 = new IntervalWindow(startTime.plus(Duration.standardMinutes(1)),
startTime.plus(Duration.standardMinutes(2)));
IntervalWindow window3 = new IntervalWindow(startTime.plus(Duration.standardMinutes(2)),
startTime.plus(Duration.standardMinutes(3)));
PAssert.that(outputCount).inWindow(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inWindow(window2).containsInAnyOrder(1L);
PAssert.that(outputCount).inWindow(window3).containsInAnyOrder(1L);
p.run().waitUntilFinish();

In the above code, we define out output `PCollection` (`outputCount`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `PAssert` with the `inWindow` method to verify results per window.

3. Now return to the termnial in your IDE (or open a new terminal) and run the following commands to relocate to the correct directory and install dependencies:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

4. Now run the test above by executing the following command:

mvn test

You should see the following output after the test (though the elapsed time may differ):

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `f811e8cb217807db` | Provenance: `extracted_page`

[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 31.629 s
[INFO] Finished at: 2021-05-13T12:24:20-04:00
[INFO] ------------------------------------------------------------------------

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java** and scroll down to where the `testTaxiRideLateData` method is commented out (around line 104).
2. Uncomment the code for this test, as we will be completing the code for this task:

@Test
@Category(NeedsRunner.class)
public void testTaxiRideLateData() throws Exception {
Instant startTime = new Instant(0);
String json = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,"
+ "\"longitude\":0.0,\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,"
+ "\"meter\_increment\":0.1,\"ride\_status\":\"%s\",\"passenger\_count\":1}";
TestStream<String> createEvents = /\* CreateTestStream \*/
PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
PAssert.that(outputCount).inOnTimePane(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inFinalPane(window1).containsInAnyOrder(3L);
p.run().waitUntilFinish();
}

The code for the test is complete outside of the creating of the `TestStream`.

3. To complete this task, create a `TestStream` object that performs the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `b54efabfada050c6` | Provenance: `extracted_page`

- Advances the watermark to `startTime`.
- Adds two `TimestampedValue`s with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to one minute after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to two minutes after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included. We can check this by using the `inOnTimePane` and `inFinalPane` methods of the `PAssert` class.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8b_Stream_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java).

## Task 4. Run test for late data handling

- Now return to your terminal and execute the following command to run the tests one more time:

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `314d47bb8a61da06` | Provenance: `extracted_page`

[INFO] Results:
[INFO]
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 24.849 s
[INFO] Finished at: 2021-05-13T13:10:32-04:00
[INFO] ------------------------------------------------------------------------

Click **Check my progress** to verify the objective.
Test stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `9dc69107820eca61` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

#### Before you click the Start Lab button

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `320d8715ccf14b8a` | Provenance: `extracted_page`

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `9c8cb6a53a4e46f4` | Provenance: `extracted_page`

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

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `978064a27e2f5fee` | Provenance: `extracted_page`

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Performing unit tests for DoFns and PTransforms

## Task 1. Prepare environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c32bfdb818425cce` | Provenance: `extracted_page`

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.transforms.core.html#apache_beam.transforms.core.Create) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic. When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object. The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

with TestPipeline() as p:
INPUTS = [fake\_input\_1, fake\_input\_2]
test\_output = p | beam.Create(INPUTS) | # Transforms to be tested

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `5438705f8aecab8e` | Provenance: `extracted_page`

Finally, we want to check that the output PCollection matches the expected output. We use the `assert_that` method to verify this. For example, we can use the `equal_to` method to verify that the output PCollection has the correct elements:

assert\_that(test\_output, equal\_to(EXPECTED\_OUTPUTS))

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

4. Finally, create a storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

Click **Check my progress** to verify the objective.
Prepare environment

## Task 2. Explore the main pipeline code

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `b3c0e9712b14c02c` | Provenance: `extracted_page`

1. In the file explorer, navigate to **8a\_Batch\_Testing\_Pipeline/lab**. This directory contains two files: `weather_statistics_pipeline.py` containing our main pipeline code, and `weather_statistics_pipeline_test.py` containing our testing code.
2. First, open **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py**.

We will explore our pipeline code briefly before working on our unit tests. First we see the `WeatherRecord` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class WeatherRecord(typing.NamedTuple):
loc\_id: str
lat: float
lng: float
date: str
low\_temp: float
high\_temp: float
precip: float

3. Now scroll down to where we start defining our `DoFns` and `PTransforms` (line 17).

The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 17) and `ConvertTempUnits` (starting on line 27). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 41). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 55). This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `ab562f29b18eb912` | Provenance: `extracted_page`

**Note:** If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 3. Add dependencies for testing

1. Now open the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** in your file explorer.

We need to add a few dependecies for testing. We will be taking advantage of testing utilities included in Apache Beam and the `unittest` package in Python.

2. To complete this task, add the following import statements where prompted at the top of **weather\_statistics\_pipeline\_test.py**:

from apache\_beam.testing.test\_pipeline import TestPipeline
from apache\_beam.testing.util import BeamAssertException
from apache\_beam.testing.util import assert\_that, equal\_to

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 4. Write first DoFn unit test in Apache Beam

Notice that the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

Before exploring our Beam code, note that we have defined a custom `main` method to manage running our tests and writing the test output to a text file. This way we have a record of the tests to refer to after the current terminal session has ended. This could also be managed using the `logging` module, for example.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c9a93cc9518dd2d3` | Provenance: `extracted_page`

def main(out = sys.stderr, verbosity = 2):
loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(sys.modules[\_\_name\_\_])
unittest.TextTestRunner(out, verbosity = verbosity).run(suite)
# Testing code omitted
if \_\_name\_\_ == '\_\_main\_\_':
with open('testing.out', 'w') as f:
main(f)

1. We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43). First we create a class for testing our pipeline and create a `TestPipeline` object:

class ConvertToWeatherRecordTest(unittest.TestCase):
def test\_convert\_to\_csv(self):
with TestPipeline() as p:
...

2. Now look at the (incomplete) code for our first test:

LINES = ['x,0.0,0.0,2/2/2021,1.0,2.0,0.1']
EXPECTED\_OUTPUT = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1)]
input\_lines = p | # TASK 4: Create PCollection from LINES
output = input\_lines | beam.ParDo(ConvertCsvToWeatherRecord())
# TASK 4: Write assert\_that statement

We create a single test input (`LINES`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a list. We also define the expected output (`EXPECTED_OUTPUT`) as a list of `WeatherRecords`.

There are a couple of pieces missing in the rest of the code for the test.

3. To complete this task, first add the `Create` transform to convert `LINES` into a `PCollection`.
4. Second, include an `assert_that` statement using the `equal_to` method to compare `output` with `EXPECTED_OUTPUT`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 5. Run first DoFn unit test

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `22464c7d398b9fc3` | Provenance: `extracted_page`

- Return to your terminal and run the following command:

python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The output from the tests will be written to the `testing.out` file. We can view the contents of this file by executing `cat testing.out` in our terminal. If the previous task was completed correctly, the contents of the `testing.out` file should be the following (the time elapsed may differ):

test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 0.918s
OK
**Note:** The test above could have been run using the command "python3 -m unittest test\_script.py" instead. We ran the python script directly to access the main method, but the approach mentioned here tends to be more common in practice.

## Task 6. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the second unit test (around lines 33-50). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

class ConvertTempUnitsTest(unittest.TestCase):
def test\_convert\_temp\_units(self):
with TestPipeline() as p:
RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', -3.0, -1.0, 0.3)]
EXPECTED\_RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 33.8, 35.6, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', 26.6, 30.2, 0.3)]
input\_records = p | beam.Create(RECORDS)
output = input\_records | beam.ParDo(ConvertTempUnits())
assert\_that(output, equal\_to(EXPECTED\_RECORDS))

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `3f617bc018ac0088` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended. Save **weather\_statistics\_pipeline\_test.py** and return to your terminal.

2. Execute the follow commands to run the tests and view the output:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ERROR
...
apache\_beam.testing.util.BeamAssertException: Failed assert: [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] == [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], unexpected elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], missing elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] [while running 'assert\_that/Match']

Looking a little more closely at the `BeamAssertException`, we can see that the values for `low_temp` and `high_temp` are incorrect. Something is wrong in the processing logic of the `ConvertTempUnits` `DoFn`!

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `dc349a326544499b` | Provenance: `extracted_page`

3. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py** and scroll down to the definition of `ConvertTempUnits` (around line 32). To complete this task, find the error in the `DoFn` processing logic and rerun the following commands to confirm that the test now succeeds:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

As a reminder, the formula for converting degrees Celsius to degrees Farenheit is given below:

temp\_f = temp\_c \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 7. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the final two tests (starting around line 53).

The first test we just uncommented is testing the composite `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

def test\_compute\_statistics(self):
with TestPipeline() as p:
INPUT\_RECORDS = # Test input omitted here
EXPECTED\_STATS = # Expected output omitted here
inputs = p | beam.Create(INPUT\_RECORDS)
output = inputs | ComputeStatistics()
assert\_that(output, equal\_to(EXPECTED\_STATS))

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `beam.ParDo(DoFn())`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `6ee4b0e3b1d4ad15` | Provenance: `extracted_page`

The final test is for the end-to-end pipeline. In the pipeline code (**weather\_statistics\_pipeline.py**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead.

2. Now return to your terminal and execute the follow command to run the tests one more time:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ok
test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
test\_weather\_stats\_transform (\_\_main\_\_.WeatherStatsTransformTest) ... ok
----------------------------------------------------------------------
Ran 4 tests in 2.295s
OK

3. Now, copy the `testing.out` file to the storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8a\_Batch\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Performing unit tests for DoFns and PTransforms

## Lab part 2: Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `222770b5c5c2a783` | Provenance: `extracted_page`

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Use the [`TestStream`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_stream.html#apache_beam.testing.test_stream.TestStream) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. In file explorer, navigate to **8b\_Stream\_Testing\_Pipeline/lab**.

This directory contains two files: `taxi_streaming_pipeline.py` containing our main pipeline code, and `taxi_streaming_pipeline_test.py` containing our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline.py**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `51315561331e89af` | Provenance: `extracted_page`

We will explore our pipeline code briefly before working on our unit tests. First we see the `TaxiRide` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class TaxiRide(typing.NamedTuple):
ride\_id: str
point\_idx: int
latitude: float
longitude: float
timestamp: str
meter\_reading: float
meter\_increment: float
ride\_status: str
passenger\_count: int

Next is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 22) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 36). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.). We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

... | "FilterForPickups" >> beam.Filter(lambda x : x.ride\_status == 'pickup')

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

... | "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60),
trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=60,
accumulation\_mode=AccumulationMode.ACCUMULATING)

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c20ec96919db7528` | Provenance: `extracted_page`

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 60 seconds. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark. The code from the first test (starting on line 66) is included below:

test\_stream = TestStream().advance\_watermark\_to(0).add\_elements([
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_enroute, 0),
TimestampedValue(base\_json\_pickup, 60)
]).advance\_watermark\_to(60).advance\_processing\_time(60).add\_elements([
TimestampedValue(base\_json\_pickup, 120)
]).advance\_watermark\_to\_infinity()

2. We create a new `TestStream` object, and then we will pass in the JSON message as a string (named `base_json_pickup` or `base_json_enroute`, depending on the ride status). What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `29a7e207b45dcd03` | Provenance: `extracted_page`

- Set the initial watermark to time `0` (all timestamps are in seconds).
- Add three elements to the stream via the `add_elements` method with an event timestamp of `0`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp `60`.
- Advance the watermark and processing time to `60`, triggering the first window.
- Add another "pickup" event, but with an event timestamp `120`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

3. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
EXPECTED\_WINDOW\_COUNTS = {IntervalWindow(0,60): [3],
IntervalWindow(60,120): [1],
IntervalWindow(120,180): [1]}
assert\_that(taxi\_counts, equal\_to\_per\_window(EXPECTED\_WINDOW\_COUNTS),
reify\_windows=True)

In the above code, we define our output `PCollection` (`taxi_counts`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `assert_that` with the `equal_to_per_window` method to verify results per window.

4. Save the file, return to your terminal and run the following commands to relocate to the correct directory:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

5. Now run the test above and view the output by executing the following commands:

python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `d8504515b3fb43aa` | Provenance: `extracted_page`

You should see the following output after the test (though the elapsed time may differ):

test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 1.113s
OK

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py** and scroll down to where the `test_late_data_behavior` method is commented out (around line 60). Uncomment the code for this test, as we will be completing the code for this task.

class TaxiLateDataTest(unittest.TestCase):
def test\_late\_data\_behavior(self):
options = PipelineOptions()
options.view\_as(StandardOptions).streaming = True
with TestPipeline(options=options) as p:
base\_json\_pickup = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,\"longitude\":0.0," \
"\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,\"meter\_increment\":0.1," \
"\"ride\_status\":\"pickup\",\"passenger\_count\":1}"
test\_stream = # TASK 3: Create TestStream Object
EXPECTED\_RESULTS = {IntervalWindow(0,60): [2,3]} #On Time and Late Result
taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
assert\_that(taxi\_counts, equal\_to(EXPECTED\_RESULTS))

Note that `EXPECTED_RESULTS` contains two results for `IntervalWindow(0,60)`. These represent the results from on-time and late triggers for this window.

The code for the test is complete outside of the creating of the `TestStream`.

2. To complete this task, create a `TestStream` object that performs the following tasks:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `fb55b486cde879e3` | Provenance: `extracted_page`

1. Advances the watermark to `0` (all timestamps are in seconds).
   2. Adds two `TimestampedValues` with value `base_json_pickup` and timestamp `0`.
   3. Advances the watermark and processing time to `60`.
   4. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   5. Advances the watermark and processing time to `300`.
   6. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   7. Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8b_Stream_Testing_Pipeline/solution/taxi_streaming_pipeline_test.py).

## Task 4. Run test for late data handling

1. Now return to your terminal and execute the following command to run the tests one more time:

rm testing.out
python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_late\_data\_behavior (\_\_main\_\_.TaxiLateDataTest) ... ok
test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 2 tests in 2.225s
OK

2. Now, copy the `testing.out` file to the storage bucket:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `534932ac399a1a9e` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8b\_Stream\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Testing stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `08f57fd33c0e77b0` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

There are many Dataflow templates that have already been created as part of Google Cloud Platform, which you can explore in the [Get started with Google documentation](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates). But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `453b70cf3c20ad68` | Provenance: `extracted_page`

Converting a pipeline into a custom Dataflow Flex Template requires the use of an Uber JAR to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

### Prerequisites

Basic familiarity with Java.

### What you learn

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

## Setup and requirements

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `e40382089db3c58c` | Provenance: `extracted_page`

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `d7aba945ef5854c8` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `5135cf4c35e21dcd` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Set up the data environment

### Update your pipeline code

- Update the `MyPipeline.java` in your IDE by using the solution file, which can be found in `2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline`:

cp /home/project/training-data-analyst/quests/dataflow/2\_Branching\_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java $BASE\_DIR/src/main/java/com/mypackage/pipeline/

## Task 2. Create a custom Dataflow Flex Template container image

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `690dd11ed29973ee` | Provenance: `extracted_page`

1. To complete this task, first add the following [plugin](https://maven.apache.org/plugins/maven-shade-plugin/) in your `pom.xml` file to enable building an Uber JAR. First add this in the properties tag:

<maven-shade-plugin.version>3.2.3</maven-shade-plugin.version>

2. Then add this in the build plugins tag:

<plugin>
<groupId>org.apache.maven.plugins</groupId>
<artifactId>maven-shade-plugin</artifactId>
<version>${maven-shade-plugin.version}</version>
<executions>
<execution>
<phase>package</phase>
<goals>
<goal>shade</goal>
</goals>
<configuration>
<transformers>
<transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
</transformers>
<filters>
<filter>
<artifact>\*:\*</artifact>
<excludes>
<exclude>META-INF/\*.SF</exclude>
<exclude>META-INF/\*.DSA</exclude>
<exclude>META-INF/\*.RSA</exclude>
</excludes>
</filter>
</filters>
</configuration>
</execution>
</executions>
</plugin>

3. Now you can build an Uber JAR file using this command:

cd $BASE\_DIR
mvn clean package

Note the size. This Uber JAR file has all the dependencies embedded in it.

4. You can run this file as a standalone application with no external dependencies on other libraries:

ls -lh target/\*.jar

5. In the same directory as your `pom.xml` file, create a file named `Dockerfile` with the following text. Be sure to set `FLEX_TEMPLATE_JAVA_MAIN_CLASS` to your full class name and `YOUR_JAR_HERE` to the Uber JAR that you've created.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `053028950920616f` | Provenance: `extracted_page`

FROM gcr.io/dataflow-templates-base/java11-template-launcher-base:latest
# Define the Java command options required by Dataflow Flex Templates.
ENV FLEX\_TEMPLATE\_JAVA\_MAIN\_CLASS="YOUR-CLASS-HERE"
ENV FLEX\_TEMPLATE\_JAVA\_CLASSPATH="/template/pipeline.jar"
# Make sure to package as an uber-jar including all dependencies.
COPY target/YOUR-JAR-HERE.jar ${FLEX\_TEMPLATE\_JAVA\_CLASSPATH}

6. You will then use [Cloud Build](https://cloud.google.com/cloud-build/docs/quickstart-build) to offload the building of this container for you, rather than building it locally. First, turn the caching on to speed up future builds:

gcloud config set builds/use\_kaniko True

7. Then execute the actual build. This will `tar` up the entire directory including the `Dockerfile` with instructions on what to actually build, upload it to the service, build a container, and push that container to Artifact Registry in your project for future use.

export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/my-pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

You can also monitor the build status from the [Cloud Build UI](https://console.cloud.google.com/cloud-build/builds). You can also see that the resulting container has been uploaded to [Artifact Registry](https://console.cloud.google.com/artifacts).

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the Flex Template

To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

1. To complete this task, create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `93573ab8a1001ad5` | Provenance: `extracted_page`

Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputSubscription",
"label": "Pub/Sub input subscription.",
"helpText": "Pub/Sub subscription to read from.",
"regexes": [
"[-\_.a-zA-Z0-9]+"
]
},
{
"name": "outputTable",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "JAVA" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `27a7151e79daacf6` | Provenance: `extracted_page`

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **Create job from template**.
3. Enter a valid job name in the **Job name** field.
4. Select **Custom template** from the **Dataflow template** drop-down menu.
5. Enter the Cloud Storage path to your template file in the template Cloud Storage path field.
6. Input the appropriate items under **Required parameters**.
7. Click **Run job**.

**Note:** You don't need to specify a staging bucket; DataFlow will create a private one in your project using your project number, similar to `gs://dataflow-staging--/staging`.

8. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `318778e09b33c8db` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.default\_region | Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `d23eb840a069dbd3` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

Prerequisites:

- Basic familiarity with Python.

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `7392a3aae629eaa7` | Provenance: `extracted_page`

There are many Dataflow templates that have already been created as part of Google Cloud Platform, to learn more, explore the [Get started with Google-provided templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates) guide. But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

Converting a pipeline into a custom Dataflow Flex Template requires the use of a Docker container to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

## Setup and requirements

### Lab setup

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `0c00d2b3ce149d99` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Launch Vertex AI Workbench instance

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `91fbed5dcd22e974` | Provenance: `extracted_page`

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `e29c20f560886467` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

- In the terminal in your jupyterlab environment, run the following commands:

cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Go back to the terminal you previously opened in your IDE environment, then create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

- Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

### Update your pipeline code

- Update the `my_pipeline.py` file in your IDE by using the solution file, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/solution/`:

cp /home/jupyter/training-data-analyst/quests/dataflow\_python/2\_Branching\_Pipelines/solution/my\_pipeline.py $BASE\_DIR

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `3f6612ba5c8b9b3c` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Create a custom Dataflow Flex Template container image

1. First, enable Kaniko cache use by default. Kaniko caches container build artifacts, so using this option speeds up subsequent builds. We will also use `pip3 freeze` to record the packages and their versions being used in our environment.

gcloud config set builds/use\_kaniko True

2. Next, we will create our **Dockerfile**. This will specify the code and the dependencies we need to use.

a. To complete this task, create a New File in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create New File, click on **File >> New >> Text File**.

c. Rename the file name as `Dockerfile`, to rename the file name right click on it.

d. Open `Dockerfile` file in the editor panel, click on the file to open it.

e. Copy the below code to the `Dockerfile` file and save it:

FROM gcr.io/dataflow-templates-base/python3-template-launcher-base
ARG WORKDIR=/dataflow/template
RUN mkdir -p ${WORKDIR}
WORKDIR ${WORKDIR}
RUN apt-get update && apt-get install -y libffi-dev && rm -rf /var/lib/apt/lists/\*
COPY my\_pipeline.py .
ENV FLEX\_TEMPLATE\_PYTHON\_PY\_FILE="${WORKDIR}/my\_pipeline.py"
RUN python3 -m pip install apache-beam[gcp]==2.60.0

3. Finally, use Cloud Build to build the container image:

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/dataflow/my\_pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

This will take a few minutes to build and push the container.

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the flex template

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `72148c74ecede44a` | Provenance: `extracted_page`

1. To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

a. Create a **New File** in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create **New File**, click on **File >> New >> Text File**.

c. Rename the file name as `metadata.json`, to rename the file name right click on it.

d. Open `metadata.json` file in the editor panel. To open the file right click on the `metadata.json` file then select **open With >> Editor**.

e. To complete this task, we need to create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects. Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputPath",
"label": "Input file path.",
"helpText": "Path to events.json file.",
"regexes": [
".\*\\.json"
]
},
{
"name": "outputPath",
"label": "Output file location",
"helpText": "GCS Coldline Bucket location for raw data",
"regexes": [
"gs:\\/\\/[a-zA-z0-9\\-\\\_\\/]+"
]
},
{
"name": "tableName",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `bfc9da5a588ec7ce` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "PYTHON" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a valid job name in the **Job name** field.
4. Set the **Regional endpoint** to .
5. Select **Custom template** from the **Dataflow template** drop-down menu.
6. Enter the Cloud Storage path to your **template file** in the template Cloud Storage path field.
7. Input the appropriate items under **Required parameter**

a. For **Input file path**, enter

b. For **Output file location**, enter

c. For **BigQuery output table**, enter
8. Scroll down to the **Worker region** field and set it to the lab specified region.
9. Uncheck the **Use default machine type** checkbox.
10. Under the machine configurations that appear, update the following:

- **Series**: Select **E2**.
    - **Machine type**: Select **e2-standard-2**.
11. Click **Run job**.

**Note:** You don't need to specify a staging bucket; Dataflow will create a private one in your project using your project number, similar to

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `38cc507b83969e6a` | Provenance: `extracted_page`

12. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/template\_output/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--worker-machine-type e2-standard-2 \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `23ca0c74cd11def0` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

