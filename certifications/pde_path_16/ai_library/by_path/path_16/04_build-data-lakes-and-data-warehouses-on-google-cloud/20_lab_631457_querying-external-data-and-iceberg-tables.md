# Querying external data and Iceberg tables

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `lab_631457` (kind: `lab`, order: 20)
- Chunks: 8 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/54/labs/631457

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `f8da96001a83b954` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/54/labs/631457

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `3c6293938dff9432` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `97b5674fb97c8312` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `91202b61b29b3307` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `15fe8e1f3e25ca28` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `2b17a6405a2e3e25` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `48b2d4393b00e55a` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631457
ID: `6d53afbb1c93817d` | Provenance: `extracted_page`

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

