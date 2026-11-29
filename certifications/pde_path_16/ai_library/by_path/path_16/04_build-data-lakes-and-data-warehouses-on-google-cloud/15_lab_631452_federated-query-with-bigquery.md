# Federated query with BigQuery

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `lab_631452` (kind: `lab`, order: 15)
- Chunks: 7 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/54/labs/631452

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `feb0e14cf2594bab` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/54/labs/631452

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `121b18187f163b6a` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `96c348031a58b3cc` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `365ebcb16406a4b8` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `1112654b89b602b0` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `2c33ceb8efec699a` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631452
ID: `2f98577f4bef061d` | Provenance: `extracted_page`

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

