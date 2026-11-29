# Lakehouse: Qwik Start

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `lab_650794` (kind: `lab`, order: 26)
- Chunks: 13 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650794

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `bbef4faf6fa3b79b` | Provenance: `extracted_page`

# GSP1040

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650794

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `fe9cde01fa2f87a0` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `4afb418083b7859d` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `02641ad8e5431c93` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `85048f72a01a5ae0` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `f0a7ef445a854b0a` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `9e80153f3ba8b979` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `66755c926abb4055` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `4b16c200f9308aa2` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `3b1ba909afc9a93b` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `3109d1d7f0ba4b6e` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `1a804f2839b36049` | Provenance: `extracted_page`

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

## [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `0713c06f5aaa7ce0` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

