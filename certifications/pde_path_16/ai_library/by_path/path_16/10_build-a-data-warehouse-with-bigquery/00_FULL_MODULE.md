# 10. Build a Data Warehouse with BigQuery

- Path: `16` | Module ID: `course_templates_624`
- Submodules: 6 | Total chunks: 63

## Tabla de contenidos

- 00. Build a Data Warehouse with BigQuery (`overview`, 1 chunks)
- 01. Creating a Data Warehouse Through Joins and Unions (`lab`, 9 chunks)
- 02. Creating Date-Partitioned Tables in BigQuery (`lab`, 10 chunks)
- 03. Troubleshooting and Solving Data Join Pitfalls (`lab`, 20 chunks)
- 04. Working with JSON, Arrays, and Structs in BigQuery (`lab`, 17 chunks)
- 05. Build a Data Warehouse with BigQuery: Challenge Lab (`lab`, 6 chunks)

## 00. Build a Data Warehouse with BigQuery (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/624

### [page] Build a Data Warehouse with BigQuery
Source: https://www.skills.google/paths/16/course_templates/624
ID: `b97e488190e83e60` | Provenance: `extracted_page`

# Build a Data Warehouse with BigQuery

Origen: https://www.skills.google/paths/16/course_templates/624

Course

# Build a Data Warehouse with BigQuery

1 hour 15 minutes

Intermediate

Updated about 1 year ago

Start

29

Complete the intermediate **Build a Data Warehouse with BigQuery** skill badge course to demonstrate skills in the following: joining data to create new tables, troubleshooting joins, appending data with unions, creating date-partitioned tables, and working with JSON, arrays, and structs in BigQuery.

Skill badges validate your practical knowledge on specific products through hands-on labs and challenge assessments. Earn a badge by completing a course or jump straight into the challenge lab to get your badge today. Badges prove your proficiency, enhance your professional profile, and ultimately lead to increased career opportunities. Visit your [profile](/profile/badges) to track badges you’ve earned.

Ready for a challenge?

Fast-track your way to a new badge

Learn more

Start challenge

## 01. Creating a Data Warehouse Through Joins and Unions (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/624/labs/597934

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `96cfc0d5a396863e` | Provenance: `extracted_page`

# GSP413

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597934

#### Checkpoints

Create a new dataset to store the tables

Check my progress

/ 25

Explore the product sentiment dataset

Check my progress

/ 25

Join datasets to find insights

Check my progress

/ 25

Append additional records

Check my progress

/ 25

Create a new dataset to store the tables

Check my progress

/ 25

Explore the product sentiment dataset

Check my progress

/ 25

Join datasets to find insights

Check my progress

/ 25

Append additional records

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP413

## Overview

[BigQuery](https://console.cloud.google.com/bigquery) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

The dataset you'll use is an ecommerce dataset that has millions of Google Analytics records from the [Google Merchandise Store](https://shop.googlemerchandisestore.com/). You will explore the available fields and row for insights.

This lab focuses on how to create new reporting tables using SQL JOINS and UNIONs.

**Scenario**: Your marketing team provided you and your data science team all of the product reviews for your ecommerce website. You are partnering with them to create a data warehouse in BigQuery which joins together data from three sources:

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `bf86e531b8aea623` | Provenance: `extracted_page`

- Website ecommerce data
- Product inventory stock levels and lead times
- Product review sentiment analysis

### What you'll do

In this lab, you learn how to perform these tasks:

- Explore new ecommerce data on sentiment analysis.
- Join datasets and create new tables.
- Append historical data with unions and table wildcards.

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

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `e02a4643aa5883b8` | Provenance: `extracted_page`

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

### Open the BigQuery console

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `c4c467a93e40fe9a` | Provenance: `extracted_page`

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

The BigQuery console opens.

## Task 1. Create a new dataset to store your tables

To get started, create a new dataset titled **ecommerce** in BigQuery to store your tables.

1. In the left pane, click on the name of your BigQuery project (`qwiklabs-gcp-xxxx`).
2. Click on the three dots next to your project name, then select **Create dataset**.

The **Create dataset** dialog opens.

3. Set the **Dataset ID** to **ecommerce** and **Data Location** to **us (multiple regions in United States)**. Leave all other options at their default values.
4. Click **Create dataset**.

Click **Check my progress** to verify the objective.
Create a new dataset to store the tables

## Task 2. Explore the product sentiment dataset

Your data science team has run all of your product reviews through the API and provided you with the average sentiment score and magnitude for each of your products.

The project with your marketing team's dataset is **data-to-insights**. BigQuery public datasets are not displayed by default in BigQuery. The queries in this lab will use the `data-to-insights` dataset even though you cannot see it.

1. First, create a copy of the table that the data science team made so you can read it:

create or replace TABLE ecommerce.products AS
SELECT
\*
FROM
`data-to-insights.ecommerce.products`
**Note:** This is only for you to review, the queries in this lab will be using the `data-to-insights` project.

2. Click on the **ecommerce** dataset to display the `products` table.

### Examine the data using Preview and Schema tabs

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `cd31d6cd67524341` | Provenance: `extracted_page`

1. Navigate to the **ecommerce** > **products** dataset and click the **Preview** tab to see the data.

2. Click the **Schema** tab.

### Create a query that shows the top 5 products with the most positive sentiment

1. In the **Query Editor**, write your SQL query.

Possible solution:

SELECT
SKU,
name,
sentimentScore,
sentimentMagnitude
FROM
`data-to-insights.ecommerce.products`
ORDER BY
sentimentScore DESC
LIMIT 5

2. Revise your query to show the top 5 products with the most negative sentiment and filter out NULL values.

Possible solution:

SELECT
SKU,
name,
sentimentScore,
sentimentMagnitude
FROM
`data-to-insights.ecommerce.products`
WHERE sentimentScore IS NOT NULL
ORDER BY
sentimentScore
LIMIT 5

What is the product with the lowest sentiment?

Click **Check my progress** to verify the objective.
Explore the product sentiment dataset

## Task 3. Join datasets to find insights

**Scenario:** It's the first of the month and your inventory team has informed you that the `orderedQuantity` field in the product inventory dataset is out of date. They need your help to query the total sales by product for 08/01/2017 and reference that against the current stock levels in inventory to see which products need to be resupplied first.

### Calculate daily sales volume by productSKU

1. Create a new table in your **ecommerce** dataset with the below requirements:

- Title it `sales_by_sku_20170801`
- Source the data from `data-to-insights.ecommerce.all_sessions_raw`
- Include only distinct results
- Return `productSKU`
- Return the total quantity ordered (`productQuantity`). Hint: Use a `SUM() with a IFNULL` condition
- Filter for only sales on `20170801`
- `ORDER BY` the SKUs with the most orders first

Possible solution:

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `d13ef26e2662db77` | Provenance: `extracted_page`

# pull what sold on 08/01/2017
CREATE OR REPLACE TABLE ecommerce.sales\_by\_sku\_20170801 AS
SELECT
productSKU,
SUM(IFNULL(productQuantity,0)) AS total\_ordered
FROM
`data-to-insights.ecommerce.all\_sessions\_raw`
WHERE date = '20170801'
GROUP BY productSKU
ORDER BY total\_ordered DESC #462 skus sold

2. Click on the `sales_by_sku` table, then click the **Preview** tab.

How many distinct product SKUs were sold?

Answer: 462

Next, enrich your sales data with product inventory information by joining the two datasets.

#### Join sales data and inventory data

1. Using a JOIN, enrich the website ecommerce data with the following fields from the product inventory dataset:

- `name`
- `stockLevel`
- `restockingLeadTime`
- `sentimentScore`
- `sentimentMagnitude`

2. Complete the partially written query:

# join against product inventory to get name
SELECT DISTINCT
website.productSKU,
website.total\_ordered,
inventory.name,
inventory.stockLevel,
inventory.restockingLeadTime,
inventory.sentimentScore,
inventory.sentimentMagnitude
FROM
ecommerce.sales\_by\_sku\_20170801 AS website
LEFT JOIN `data-to-insights.ecommerce.products` AS inventory
ORDER BY total\_ordered DESC

Possible solution:

# join against product inventory to get name
SELECT DISTINCT
website.productSKU,
website.total\_ordered,
inventory.name,
inventory.stockLevel,
inventory.restockingLeadTime,
inventory.sentimentScore,
inventory.sentimentMagnitude
FROM
ecommerce.sales\_by\_sku\_20170801 AS website
LEFT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
ORDER BY total\_ordered DESC

3. Modify the query you wrote to now include:

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `a653c6bcea5f844c` | Provenance: `extracted_page`

- A calculated field of (`total_ordered / stockLevel`) and alias it "`ratio`". **Hint:** Use `SAFE_DIVIDE(field1,field2)` to avoid dividing by 0 errors when the stock level is 0.
- Filter the results to only include products that have gone through 50% or more of their inventory already at the beginning of the month

Possible solution:

# calculate ratio and filter
SELECT DISTINCT
website.productSKU,
website.total\_ordered,
inventory.name,
inventory.stockLevel,
inventory.restockingLeadTime,
inventory.sentimentScore,
inventory.sentimentMagnitude,
SAFE\_DIVIDE(website.total\_ordered, inventory.stockLevel) AS ratio
FROM
ecommerce.sales\_by\_sku\_20170801 AS website
LEFT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
# gone through more than 50% of inventory for the month
WHERE SAFE\_DIVIDE(website.total\_ordered,inventory.stockLevel) >= .50
ORDER BY total\_ordered DESC

Click **Check my progress** to verify the objective.
Join datasets to find insights

## Task 4. Append additional records

Your international team has already made in-store sales on 08/02/2017 which you want to record in your daily sales tables.

### Create a new empty table to store sales by productSKU for 08/02/2017

1. For the schema, specify the following fields:

- table name is `ecommerce.sales_by_sku_20170802`
- `productSKU STRING`
- `total_ordered` as an `INT64` field

Possible solution:

CREATE OR REPLACE TABLE ecommerce.sales\_by\_sku\_20170802
(
productSKU STRING,
total\_ordered INT64
);

2. Confirm you now have two date-shared sales tables - use the dropdown menu next to the **Sales\_by\_sku** table name in the table results, or refresh your browser to see it listed in the left menu:

3. Insert the sales record provided to you by your sales team:

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `d0ecc7d8cf8554cf` | Provenance: `extracted_page`

INSERT INTO ecommerce.sales\_by\_sku\_20170802
(productSKU, total\_ordered)
VALUES('GGOEGHPA002910', 101)

4. Confirm the record appears by previewing the table - click on the table name to see the results.

### Append together historical data

There are multiple ways to append together data that has the same schema. Two common ways are using UNIONs and table wildcards.

- **Union** is an SQL operator that appends together rows from different result sets.
- **Table wildcards** enable you to query multiple tables using concise SQL statements. Wildcard tables are available only in standard SQL.

1. Write a UNION query that will result in all records from the below two tables:

- `ecommerce.sales_by_sku_20170801`
- `ecommerce.sales_by_sku_20170802`

SELECT \* FROM ecommerce.sales\_by\_sku\_20170801
UNION ALL
SELECT \* FROM ecommerce.sales\_by\_sku\_20170802
**Note:** The difference between a `UNION` and `UNION ALL` is that a `UNION` will not include duplicate records.

What is a pitfall of having many daily sales tables? You will have to write many `UNION` statements chained together.

A better solution is to use the table wildcard filter and `_TABLE_SUFFIX` filter.

2. Write a query that uses the (\*) table wildcard to select all records from `ecommerce.sales_by_sku_` for the year 2017.

Possible solution:

SELECT \* FROM `ecommerce.sales\_by\_sku\_2017\*`

3. Modify the previous query to add a filter to limit the results to just 08/02/2017.

Possible solution:

SELECT \* FROM `ecommerce.sales\_by\_sku\_2017\*`
WHERE \_TABLE\_SUFFIX = '0802'
**Note:** Another option to consider is to create a Partitioned Table which automatically can ingest daily sales data into the correct partition.

Click **Check my progress** to verify the objective.
Append additional records

### [page] GSP413
Source: https://www.skills.google/paths/16/course_templates/624/labs/597934
ID: `1f096de3994ae845` | Provenance: `extracted_page`

## Congratulations!

You explored sample ecommerce data by creating reporting tables and then manipulating views using SQL JOINs and UNIONs.

### Next steps / Learn more

- Have a Google Analytics account and want to query your own datasets in BigQuery? Follow this [export guide](https://support.google.com/analytics/answer/3416092).
- If you want to review more about SQL syntax for JOINS, check out the [BigQuery JOIN documentation](https://cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax#join-types).
- Try [Google Dataset Search](https://toolbox.google.com/datasetsearch) as a resource!
- Check out these other labs:
  - [Exploring NCAA Data with BigQuery](https://google.qwiklabs.com/catalog_lab/815)
  - [Cloud Managed Service for Airflow: Copying BigQuery Tables Across Different Locations](https://google.qwiklabs.com/catalog_lab/1418)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated May 18, 2026**

**Lab Last Tested February 23, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 02. Creating Date-Partitioned Tables in BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/624/labs/597935

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `86f86058be10f4a9` | Provenance: `extracted_page`

# GSP414

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597935

#### Checkpoints

Create a dataset named 'ecommerce'

Check my progress

/ 30

Create a new partitioned table based on date.

Check my progress

/ 35

Your turn: Create a Partitioned Table

Check my progress

/ 35

Create a dataset named 'ecommerce'

Check my progress

/ 30

Create a new partitioned table based on date.

Check my progress

/ 35

Your turn: Create a Partitioned Table

Check my progress

/ 35

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP414

## Overview

[BigQuery](http://bigquery.cloud.google.com/) is Google's fully managed, NoOps, low cost analytics database.
With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator.
BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

In this lab, you learn how to query and create partitioned tables in BigQuery to improve query performance and reduce resource usage. The data for this lab is an [ecommerce dataset](https://www.en.advertisercommunity.com/t5/Articles/Introducing-the-Google-Analytics-Sample-Dataset-for-BigQuery/ba-p/1676331#) that has millions of Google Analytics records for the [Google Merchandise Store](https://shop.googlemerchandisestore.com/) loaded into BigQuery.

### What you'll do

In this lab, you learn how to:

- Query partitioned tables.
- Create your own partitioned tables.

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `305b55f347bc3f56` | Provenance: `extracted_page`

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

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `165f829e38dfc136` | Provenance: `extracted_page`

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

The BigQuery console opens.

## Task 1. Create a new dataset

1. First, you will create a dataset to store your tables.
2. Switch to the **Explorer pane**, near your project id, click **View actions**, then click **Create dataset**.

3. Set **Dataset ID** to **ecommerce**.

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `25e5fc28978c4ee8` | Provenance: `extracted_page`

Leave the other options at their default values (Data Location, Default table Expiration).

4. Click **Create dataset**.

Click **Check my progress** to verify the objective.

Create a dataset named ecommerce

## Task 2. Create tables with date partitions

A partitioned table is a table that is divided into segments, called partitions, that make it easier to manage and query your data.
By dividing a large table into smaller partitions, you can improve query performance, and control costs by reducing the number of bytes read by a query.

Now create a new table and bind a date or timestamp column as a partition.
Before we do that, let's explore the data in the non-partitioned table first.

### Query web page analytics for a sample of visitors in 2017

1. Click on **+ SQL query** and add the below query:

#standardSQL
SELECT DISTINCT
fullVisitorId,
date,
city,
pageTitle
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE date = '20170708'
LIMIT 5

Before running, note the total amount of data it will process as indicated next to the query validator icon: "This query will process 1.74 GB when run".

2. Click **Run**.

The query returns 5 results.

### Query web page analytics for a sample of visitors in 2018

Let's modify the query to look at visitors for 2018 now.

1. Click **+ SQL query** to clear the **Query Editor**, then add this new query. Note the `WHERE date` parameter is changed to `20180708`:

#standardSQL
SELECT DISTINCT
fullVisitorId,
date,
city,
pageTitle
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE date = '20180708'
LIMIT 5

The **Query Validator** tells you how much data this query will process.

2. Click **Run**.

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `fd5d2b94f0aec0ce` | Provenance: `extracted_page`

Notice that the query still processes 1.74 GB even though it returns 0 results. Why? The query engine needs to scan all records in the dataset to see if they satisfy the date matching condition in the WHERE clause. It must look at each record to compare the date against the condition of ‘20180708'.

Additionally, the LIMIT 5 does not reduce the total amount of data processed, which is a common misconception.

#### Common use-cases for date-partitioned tables

Scanning through the entire dataset every time to compare rows against a WHERE condition is wasteful. This is especially true if you only really care about records for a specific period of time like:

- All transactions for the last year
- All visitor interactions within the last 7 days
- All products sold in the last month

Instead of scanning the entire dataset and filtering on a date field like we did in the earlier queries, Now set up a date-partitioned table. This allows you to completely ignore scanning records in certain partitions if they are irrelevant to our query.

#### Create a new partitioned table based on date

1. Click **+ SQL query** , add the below query, then click **Run**:

#standardSQL
CREATE OR REPLACE TABLE ecommerce.partition\_by\_day
PARTITION BY date\_formatted
OPTIONS(
description="a table partitioned by date"
) AS
SELECT DISTINCT
PARSE\_DATE("%Y%m%d", date) AS date\_formatted,
fullvisitorId
FROM `data-to-insights.ecommerce.all\_sessions\_raw`

In this query, note the new option - PARTITION BY a field.
The two options available to partition are DATE and TIMESTAMP.
The PARSE\_DATE function is used on the date field (stored as a string) to get it into the proper DATE type for partitioning.

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `0263a8c3f93a1d81` | Provenance: `extracted_page`

2. Click **Datasets**, select the **ecommerce** dataset, and then select the new **partition\_by\_day** table.
3. Click on the **Details** tab.

Confirm that you see:

- Partitioned by: Day
- Partitioning on: date\_formatted

**Note**: Partitions within partitioned tables on your lab account will auto-expire after 90 days from the value in your date column.
Your personal Google Cloud account with billing-enabled will let you have partitioned tables that don't expire.
For the purposes of this lab, the remaining queries will be run against partitioned tables that have already been created.

Click **Check my progress** to verify the objective.

Create a new partitioned table based on date

## Task 3. Review results from queries on a partitioned table

1. Run the below query, and note the total bytes to be processed:

#standardSQL
SELECT \*
FROM `data-to-insights.ecommerce.partition\_by\_day`
WHERE date\_formatted = '2016-08-01'

This time 25 KB or 0.025MB is processed, which is a fraction of what you queried.

2. Now run the below query, and note the total bytes to be processed:

#standardSQL
SELECT \*
FROM `data-to-insights.ecommerce.partition\_by\_day`
WHERE date\_formatted = '2018-07-08'

You should see `This query will process 0 B when run.`

## Task 4. Create an auto-expiring partitioned table

Auto-expiring partitioned tables are used to comply with data privacy statutes, and can be used to avoid unnecessary storage (which you'll be charged for in a production environment).
If you want to create a rolling window of data, add an expiration date so the partition disappears after you're finished using it.

### Explore the available NOAA weather data tables

1. In the left menu, in Explorer, click on **+ Add data** and select **Public datasets**.

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `59a2a3cf35e7c0a8` | Provenance: `extracted_page`

2. Search for **GSOD NOAA** then select the dataset.
3. Click on **View Dataset**.
4. **Scroll through** the tables in the **noaa\_gsod** dataset (which are manually sharded and not partitioned):

Your goal is to create a table that:

- Queries on weather data from 2018 onward
- Filters to only include days that have had some precipitation (rain, snow, etc.)
- Only stores each partition of data for 730 days from that partition's date (rolling window)

1. First, **copy and paste** this below query:

#standardSQL
SELECT
DATE(CAST(year AS INT64), CAST(mo AS INT64), CAST(da AS INT64)) AS date,
(SELECT ANY\_VALUE(name) FROM `bigquery-public-data.noaa\_gsod.stations` AS stations
WHERE stations.usaf = stn) AS station\_name, -- Stations may have multiple names
prcp
FROM `bigquery-public-data.noaa\_gsod.gsod\*` AS weather
WHERE prcp < 99.9 -- Filter unknown values
AND prcp > 0 -- Filter stations/days with no precipitation
AND \_TABLE\_SUFFIX >= '2018'
ORDER BY date DESC -- Where has it rained/snowed recently
LIMIT 10
**Note:** The table wildcard \* used in the FROM clause to limit the amount of tables referred to in the *TABLE\_SUFFIX* filter.
**Note:** Although a LIMIT 10 was added, this still does not reduce the total amount of data scanned (about 1.83 GB) since there are no partitions yet.

2. Click **Run**.
3. Confirm the date is properly formatted and the precipitation field is showing non-zero values.

## Task 5. Your turn: create a partitioned table

- Modify the previous query to create a table with the below specifications:

- Table name: ecommerce.days\_with\_rain
  - Use the date field as your PARTITION BY
  - For OPTIONS, specify partition\_expiration\_days = 730
  - Add the table description = "weather stations with precipitation, partitioned by day"

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `88c46c2a23cb6c6a` | Provenance: `extracted_page`

Your query should look like this:

#standardSQL
CREATE OR REPLACE TABLE ecommerce.days\_with\_rain
PARTITION BY date
OPTIONS (
partition\_expiration\_days=730,
description="weather stations with precipitation, partitioned by day"
) AS
SELECT
DATE(CAST(year AS INT64), CAST(mo AS INT64), CAST(da AS INT64)) AS date,
(SELECT ANY\_VALUE(name) FROM `bigquery-public-data.noaa\_gsod.stations` AS stations
WHERE stations.usaf = stn) AS station\_name, -- Stations may have multiple names
prcp
FROM `bigquery-public-data.noaa\_gsod.gsod\*` AS weather
WHERE prcp < 99.9 -- Filter unknown values
AND prcp > 0 -- Filter
AND \_TABLE\_SUFFIX >= '2018'
**Note:** You are setting the partition expiration to 730 days (2 years). In a production environment, you would typically set this value to match your specific data retention or privacy requirements (e.g., 60 or 90 days). Because the public weather dataset used in this lab is historical and does not update daily, a shorter expiration window would result in an empty table.

Click **Check my progress** to verify the objective.

Your turn: Create a Partitioned Table

#### Confirm data partition expiration is working

To confirm you are only storing data from 730 days in the past up until today, run the DATE\_DIFF query to get the age of your partitions, which are set to expire after 730 days.

Below is a query which tracks the average rainfall for the NOAA weather station in [Wakayama, Japan](https://en.wikipedia.org/wiki/Wakayama,_Wakayama#Climate) which has significant precipitation.

- Add this query and run it:

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `9a6dae51bb90a0d3` | Provenance: `extracted_page`

#standardSQL
# avg monthly precipitation
SELECT
AVG(prcp) AS average,
station\_name,
date,
CURRENT\_DATE() AS today,
DATE\_DIFF(CURRENT\_DATE(), date, DAY) AS partition\_age,
EXTRACT(MONTH FROM date) AS month
FROM ecommerce.days\_with\_rain
WHERE station\_name = 'WAKAYAMA' #Japan
GROUP BY station\_name, date, today, month, partition\_age
ORDER BY date DESC; # most recent days first

## Task 6. Confirm the oldest partition\_age is at or below 730 days

Update the ORDER BY clause to show the oldest partitions first.

- Add this query and run it:

#standardSQL
# avg monthly precipitation
SELECT
AVG(prcp) AS average,
station\_name,
date,
CURRENT\_DATE() AS today,
DATE\_DIFF(CURRENT\_DATE(), date, DAY) AS partition\_age,
EXTRACT(MONTH FROM date) AS month
FROM ecommerce.days\_with\_rain
WHERE station\_name = 'WAKAYAMA' #Japan
GROUP BY station\_name, date, today, month, partition\_age
ORDER BY partition\_age DESC

**Note:** Your results will vary if you re-run the query in the future, as the weather data, and your partitions, are continuously updated.

## Congratulations!

You've successfully created and queried partitioned tables in BigQuery.

### Next steps / Learn more

### [page] GSP414
Source: https://www.skills.google/paths/16/course_templates/624/labs/597935
ID: `3c55eb0aa7319e63` | Provenance: `extracted_page`

- If you are curious about how to create ingestion-time partitioned tables that are not bound to a specific date or timestamp column, refer to the [BigQuery Partition documentation](https://cloud.google.com/bigquery/docs/partitioned-tables) and examples.
- Have a Google Analytics account and want to query your own datasets in BigQuery? Follow this [export guide](https://support.google.com/analytics/answer/3416092).
- Check out these other BigQuery labs:
  - [Troubleshooting and Solving Data Join Pitfalls](https://google.qwiklabs.com/catalog_lab/1465)
  - [Working with JSON, Arrays, and Structs in BigQuery](https://google.qwiklabs.com/catalog_lab/1483)
  - [Predict Taxi Fare with a BigQuery ML Forecasting Model](https://google.qwiklabs.com/catalog_lab/1102)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated: March 31, 2026**

**Lab Last Tested: March 31, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 03. Troubleshooting and Solving Data Join Pitfalls (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/624/labs/597936, https://www.youtube.com/watch?v=dOpNxH64JIU, https://www.youtube.com/watch?v=rwZsPjCTkhw

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `2ddefe47db87c29f` | Provenance: `extracted_page`

# GSP412

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597936

#### Checkpoints

Create a new dataset

Check my progress

/ 25

Identify a key field in your ecommerce dataset

Check my progress

/ 25

Pitfall: non-unique key

Check my progress

/ 25

Join pitfall solution

Check my progress

/ 25

Create a new dataset

Check my progress

/ 25

Identify a key field in your ecommerce dataset

Check my progress

/ 25

Pitfall: non-unique key

Check my progress

/ 25

Join pitfall solution

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP412

## Overview

[BigQuery](https://cloud.google.com/bigquery) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

Joining data tables can provide meaningful insight into your dataset. However, when you join your data there are common pitfalls that could corrupt your results. This lab focuses on avoiding those pitfalls.
Types of joins:

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `b39a0dd4ad8f234a` | Provenance: `extracted_page`

- *Cross join*: combines each row of the first dataset with each row of the second dataset, where every combination is represented in the output.
- *Inner join*: requires that key values exist in both tables for the records to appear in the results table. Records appear in the merge only if there are matches in both tables for the key values.
- *Left join*: Each row in the left table appears in the results, regardless of whether there are matches in the right table.
- *Right join*: the reverse of a left join. Each row in the right table appears in the results, regardless of whether there are matches in the left table.

For more information about joins, refer to the [Join Page](https://cloud.google.com/dataprep/docs/html/Join-Page_57344880).

The dataset you'll use is an [ecommerce dataset](https://www.en.advertisercommunity.com/t5/Articles/Introducing-the-Google-Analytics-Sample-Dataset-for-BigQuery/ba-p/1676331#) that has millions of Google Analytics records for the [Google Merchandise Store](https://shop.googlemerchandisestore.com/) loaded into BigQuery. You have a copy of that dataset for this lab and will explore the available fields and row for insights.

For syntax information to help you follow and update the queries, see [Standard SQL Query Syntax](https://cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax).

### What you'll do

In this lab, you learn how to:

- Use BigQuery to explore and troubleshoot duplicate rows in a dataset.
- Create joins between data tables.
- Choose between different join types.

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `f647fde47fe37122` | Provenance: `extracted_page`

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

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `147dfaa56342e01a` | Provenance: `extracted_page`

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

The BigQuery console opens.

## Task 1. Create a new dataset to store your tables

In your BigQuery project, create a new dataset titled `ecommerce`.

1. Click the three dots next to your Project ID and select **Create dataset**.

The **Create dataset** dialog opens.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `721e79840c395758` | Provenance: `extracted_page`

2. Set the *dataset ID* to `ecommerce`.
3. Leave the other options at their default values, and click **Create dataset**.

In the left pane, you see an `ecommerce` table listed under your project.

Click **Check my progress** to verify the objective.

Create a new dataset

## Task 2. Pin the lab project in BigQuery

Scenario: Your team provides you with a new dataset on the inventory stock levels for each of your products for sale on your ecommerce website. You want to become familiar with the products on the website and the fields you could use to potentially join on to other datasets.

The project with the new dataset is **data-to-insights**.

1. In the Google Cloud console, in the **Navigation menu** () click **BigQuery**.

The Welcome to BigQuery in the Cloud Console message box opens.

**Note:** The Welcome to BigQuery in the Cloud Console message box provides a link to the quickstart guide and UI updates.

2. Click **Done**.
3. BigQuery public datasets are not displayed by default. To open the public datasets project, copy **data-to-insights** (to paste in a dialog in the next step).
4. In the left pane, click **Explorer**, click **+ Add data > Star a project by name** then paste the data-to-insights name.
5. Click **Star**.

The `data-to-insights` project is listed in the **Explorer** section.

## Task 3. Examine the fields

Next, get familiar with the products and fields on the website you can use to create queries to analyze the dataset.

1. In the left pane in the Resources section, navigate to `data-to-insights` > `ecommerce` > `all_sessions_raw`.
2. On the right, under the Query editor, click the **Schema** tab to see the Fields and information about each field.

## Task 4. Identify a key field in your ecommerce dataset

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `69dfcca4b0080b47` | Provenance: `extracted_page`

Examine the products and fields further. You want to become familiar with the products on the website and the fields you could use to potentially join on to other datasets.

### Examine the records

In this section you find how many product names and product SKUs are on your website and whether either one of those fields is unique.

1. Find how many product names and product SKUs are on the website. **Copy and Paste** the below query in bigquery **EDITOR**:

#standardSQL
# how many products are on the website?
SELECT DISTINCT
productSKU,
v2ProductName
FROM `data-to-insights.ecommerce.all\_sessions\_raw`

2. Click **Run**.

Look at the pagination results in the console for the total number of records returned.

But...do the results mean that there are that many unique product SKUs? One of the first queries you will run as a data analyst is looking at the uniqueness of your data values.

3. Clear the previous query and run the below query to list the number of distinct SKUs are listed using `DISTINCT`:

#standardSQL
# find the count of unique SKUs
SELECT
DISTINCT
productSKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw`

#### Examine the relationship between SKU & Name

Now determine which products have more than one SKU and which SKUs have more than one Product Name.

1. Clear the previous query and run the below query to determine if some product names have more than one SKU. The use of the STRING\_AGG() function to aggregate all the product SKUs that are associated with one product name into comma separated values.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `d563f438d3e79c66` | Provenance: `extracted_page`

SELECT
v2ProductName,
COUNT(DISTINCT productSKU) AS SKU\_count,
STRING\_AGG(DISTINCT productSKU LIMIT 5) AS SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE productSKU IS NOT NULL
GROUP BY v2ProductName
HAVING SKU\_count > 1
ORDER BY SKU\_count DESC

2. Click **Run**.

Results:

The [ecommerce website catalog](https://shop.googlemerchandisestore.com/clearance/clearance-accessories/) shows that each product name may have multiple options (size, color) -- which are sold as separate SKUs.

So you have seen that 1 Product can have 12 SKUs. What about 1 SKU? Should it be allowed to belong to more than 1 product?

- Clear the previous query and run the below query to find out:

SELECT
productSKU,
COUNT(DISTINCT v2ProductName) AS product\_count,
STRING\_AGG(DISTINCT v2ProductName LIMIT 5) AS product\_name
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE v2ProductName IS NOT NULL
GROUP BY productSKU
HAVING product\_count > 1
ORDER BY product\_count DESC
**Note:** Try replacing STRING\_AGG() with ARRAY\_AGG() instead. Pretty cool, right? BigQuery natively supports nested array values. You can learn more from the [Work with arrays guide](https://cloud.google.com/bigquery/docs/arrays).

You will see why this many-to-many data relationship will be an issue in the next section.

Click **Check my progress** to verify the objective.

Identify a key field in your ecommerce dataset

## Task 5. Pitfall: non-unique key

In inventory tracking, a SKU is designed to uniquely identify one and only one product. For us, it will be the basis of your JOIN condition when you lookup information from other tables. Having a non-unique key can cause serious data issues as you will see.

1. **Write a query** to identify all the product names for the SKU `'GGOEGPJC019099'`.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `818d6737ed385daf` | Provenance: `extracted_page`

Possible solution:

SELECT DISTINCT
v2ProductName,
productSKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE productSKU = 'GGOEGPJC019099'

2. Click **Run**.

|  |  |
| --- | --- |
| **v2ProductName** | **productSKU** |
| 7&quot; Dog Frisbee | GGOEGPJC019099 |
| 7" Dog Frisbee | GGOEGPJC019099 |
| Google 7-inch Dog Flying Disc Blue | GGOEGPJC019099 |

From the query results, it looks like there are three different names for the same product. In this example, there is a special character in one name and a slightly different name for another:

### Joining website data against your product inventory list

Now see the impact of joining on a dataset with multiple products for a single SKU. First explore the product inventory dataset (the `products` table) to see if this SKU is unique there.

- Clear the previous query and run the below query:

SELECT
SKU,
name,
stockLevel
FROM `data-to-insights.ecommerce.products`
WHERE SKU = 'GGOEGPJC019099'

### Join pitfall: Unintentional many-to-one SKU relationship

You now have two datasets: one for inventory stock level and the other for our website analytics. JOIN the inventory dataset against your website product names and SKUs so you can have the inventory stock level associated with each product for sale on the website.

1. Clear the previous query and run the below query:

SELECT DISTINCT
website.v2ProductName,
website.productSKU,
inventory.stockLevel
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE productSKU = 'GGOEGPJC019099'

Next, expand our previous query to simply SUM the inventory available by product.

2. Clear the previous query and run the below query:

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `3058e634dcf05cbf` | Provenance: `extracted_page`

WITH inventory\_per\_sku AS (
SELECT DISTINCT
website.v2ProductName,
website.productSKU,
inventory.stockLevel
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE productSKU = 'GGOEGPJC019099'
)
SELECT
productSKU,
SUM(stockLevel) AS total\_inventory
FROM inventory\_per\_sku
GROUP BY productSKU

Oh no! It is 154 x 3 = 462 or triple counting the inventory! This is called an unintentional cross join (a topic that will be revisited later).

Click **Check my progress** to verify the objective.

Pitfall: non-unique key

## Task 6. Join pitfall solution: use distinct SKUs before joining

What are the options to solve your triple counting dilemma? First you need to only select distinct SKUs from the website before joining on other datasets.

You know that there can be more than one product name (like 7" Dog Frisbee) that can share a single SKU.

1. Gather all the possible names into an array:

SELECT
productSKU,
ARRAY\_AGG(DISTINCT v2ProductName) AS push\_all\_names\_into\_array
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE productSKU = 'GGOEGAAX0098'
GROUP BY productSKU

Now instead of having a row for every Product Name, you only have a row for each unique SKU.

2. If you wanted to deduplicate the product names, you could even LIMIT the array like so:

SELECT
productSKU,
ARRAY\_AGG(DISTINCT v2ProductName LIMIT 1) AS push\_all\_names\_into\_array
FROM `data-to-insights.ecommerce.all\_sessions\_raw`
WHERE productSKU = 'GGOEGAAX0098'
GROUP BY productSKU

### Join pitfall: losing data records after a join

Now you're ready to join against your product inventory dataset again.

1. Clear the previous query and run the below query:

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `708fa3262c364cb4` | Provenance: `extracted_page`

#standardSQL
SELECT DISTINCT
website.productSKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU

It seems 819 SKUs were lost after joining the datasets Investigate by adding more specificity in your fields (one SKU column from each dataset):

2. Clear the previous query and run the below query:

#standardSQL
# pull ID fields from both tables
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.SKU AS inventory\_SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
# IDs are present in both tables, how can you dig deeper?

It appears the SKUs are present in both of those datasets after the join for these 1,090 records. How can you find the missing records?

#### Join pitfall solution: selecting the correct join type and filtering for NULL

The default JOIN type is an INNER JOIN which returns records only if there is a SKU match on both the left and the right tables that are joined.

1. **Rewrite the previous query to use a different join type** to include all records from the website table, regardless of whether there is a match on a product inventory SKU record. Join type options: INNER JOIN, LEFT JOIN, RIGHT JOIN, FULL JOIN, CROSS JOIN.

Possible solution:

#standardSQL
# the secret is in the JOIN type
# pull ID fields from both tables
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.SKU AS inventory\_SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
LEFT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU

2. Click **Run**.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `e88ef6914010601c` | Provenance: `extracted_page`

You have successfully used a LEFT JOIN to return all of the original 1,909 website SKUs in your results.

How many SKUs are missing from your product inventory set?

1. **Write a query** to filter on NULL values from the inventory table.

Possible solution:

#standardSQL
# find product SKUs in website table but not in product inventory table
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.SKU AS inventory\_SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
LEFT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE inventory.SKU IS NULL

2. Click **Run**.

**Question:** How many products are missing?

**Answer:** 819 products are missing (SKU IS NULL) from your product inventory dataset.

- Clear the previous query and run the below query to confirm using one of the specific SKUs from the website dataset:

#standardSQL
# you can even pick one and confirm
SELECT \* FROM `data-to-insights.ecommerce.products`
WHERE SKU = 'GGOEGATJ060517'
# query returns zero results

Now, what about the reverse situation? Are there any products in the product inventory dataset but missing from the website?

1. Write a query using a different join type to investigate.

Possible solution:

#standardSQL
# reverse the join
# find records in website but not in inventory
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.SKU AS inventory\_SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
RIGHT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE website.productSKU IS NULL

2. Click **Run**.

**Answer:** Yes. There are two product SKUs missing from the website dataset

Next, add more fields from the product inventory dataset for more details.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `e84a719d5d94e993` | Provenance: `extracted_page`

- Clear the previous query and run the below query:

#standardSQL
# what are these products?
# add more fields in the SELECT STATEMENT
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.\*
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
RIGHT JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE website.productSKU IS NULL

Why would the below products be missing from the ecommerce website dataset?

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **website\_SKU** | **SKU** | **name** | **orderedQuantity** | **stockLevel** | **restockingLeadTime** | **sentimentScore** | **sentimentMagnitude** |
| null | GGOBJGOWUSG69402 | USB wired soundbar - in store only | 10 | 15 | 2 | 1.0 | 1.0 |
| null | GGADFBSBKS42347 | PC gaming speakers | 0 | 100 | 1 | null | null |

**Possible answers:**

- One new product (no orders, no sentimentScore) and one product that is "in store only"
- Another is a new product with 0 orders

Why would the new product not show up on your website dataset?

- The website dataset is past order transactions by customers brand new products which have never been sold won't show up in web analytics until they're viewed or purchased.

**Note:** You typically will not see RIGHT JOINs in production queries. You would simply just do a LEFT JOIN and switch the ordering of the tables.

What if you wanted one query that listed all products missing from either the website or inventory?

1. Write a query using a different join type.

Possible solution:

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `9489cc8b27946164` | Provenance: `extracted_page`

#standardSQL
SELECT DISTINCT
website.productSKU AS website\_SKU,
inventory.SKU AS inventory\_SKU
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
FULL JOIN `data-to-insights.ecommerce.products` AS inventory
ON website.productSKU = inventory.SKU
WHERE website.productSKU IS NULL OR inventory.SKU IS NULL

2. Click **Run**.

You have your 819 + 2 = 821 product SKUs.

LEFT JOIN + RIGHT JOIN = FULL JOIN which returns all records from both tables regardless of matching join keys. You then filter out where you have mismatches on either side

### Join pitfall: unintentional cross join

Not knowing the relationship between data table keys (1:1, 1:N, N:N) can return unexpected results and also significantly reduce query performance.

The last join type is the CROSS JOIN.

Create a new table with a site-wide discount percent that you want applied across products in the Clearance category.

1. Clear the previous query and run the below query:

#standardSQL
CREATE OR REPLACE TABLE ecommerce.site\_wide\_promotion AS
SELECT .05 AS discount;

In the left pane, `site_wide_promotion` is now listed in the Resource section under your project and dataset.

2. Clear the previous query and run the below query to find out how many products are in clearance:

SELECT DISTINCT
productSKU,
v2ProductCategory,
discount
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
CROSS JOIN ecommerce.site\_wide\_promotion
WHERE v2ProductCategory LIKE '%Clearance%'
**Note:** For a CROSS JOIN you will notice there is no join condition (e.g. ON or USING). The field is simply multiplied against the first dataset or .05 discount across all items.

See the impact of unintentionally adding more than one record in the discount table.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `6a771ffd60c4ceed` | Provenance: `extracted_page`

3. Clear the previous query and run the below query to insert two more records into the promotion table:

INSERT INTO ecommerce.site\_wide\_promotion (discount)
VALUES (.04),
(.03);

Next, view the data values in the promotion table.

4. Clear the previous query and run the below query:

SELECT discount FROM ecommerce.site\_wide\_promotion

How many records were returned?

**Answer:** 3

What happens when you apply the discount again across all 82 clearance products?

5. Clear the previous query and run the below query:

SELECT DISTINCT
productSKU,
v2ProductCategory,
discount
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
CROSS JOIN ecommerce.site\_wide\_promotion
WHERE v2ProductCategory LIKE '%Clearance%'

How many products are returned?

**Answer:** Instead of 82, you now have 246 returned which is more records than your original table started with.

Now investigate the underlying cause by examining one product SKU.

6. Clear the previous query and run the below query:

#standardSQL
SELECT DISTINCT
productSKU,
v2ProductCategory,
discount
FROM `data-to-insights.ecommerce.all\_sessions\_raw` AS website
CROSS JOIN ecommerce.site\_wide\_promotion
WHERE v2ProductCategory LIKE '%Clearance%'
AND productSKU = 'GGOEGOLC013299'

What was the impact of the CROSS JOIN?

**Answer:** Since there are 3 discount codes to cross join on, you are multiplying the original dataset by 3.

**Note:** This behavior isn't limited to cross joins, with a normal join you can unintentionally cross join when the data relationships are many-to-many this can easily result in returning millions or even billions of records unintentionally.

The solution is to know your data relationships before you join and don't assume keys are unique.

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `608c39affcdcbe4b` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.

Join pitfall solution

## Congratulations!

You've concluded this lab and worked through some serious SQL join pitfalls by identifying duplicate records and knowing when to use each type of JOIN. Nice work!

### Next steps / Learn more

- Have a Google Analytics account and want to query your own datasets in BigQuery? Follow this [export guide](https://support.google.com/analytics/answer/3416092).
- Learn more about best practices that provide guidance on [Optimizing Query Computation](https://cloud.google.com/bigquery/docs/best-practices-performance-compute).
- If you want to practice with more SQL syntax for JOINS, check out the [BigQuery JOIN documentation](https://cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax#join-types).
- Check out these labs:
  - [Working with JSON, Arrays, and Structs in BigQuery](https://google.qwiklabs.com/catalog_lab/1483)
  - [Introduction to SQL for BigQuery and Cloud SQL](https://google.qwiklabs.com/catalog_lab/1282)
  - [Predict Taxi Fare with a BigQuery ML Forecasting Model](https://google.qwiklabs.com/catalog_lab/1102)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated February 25, 2026**

**Lab Last Tested February 25, 2026**

### [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `7ea14d3d336b4692` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [video_transcript] Video dOpNxH64JIU
Source: https://www.youtube.com/watch?v=dOpNxH64JIU
Time: 4.85-72.89s | https://www.youtube.com/watch?v=dOpNxH64JIU&t=4s
ID: `9d8d587c9b1eec4e` | Provenance: `whisper_hq`

Storing and querying massive data sets can be time-consuming and expensive without the right hardware and infrastructure. Google BigQuery is an enterprise data warehouse that solves this problem by enabling super-fast SQL queries using the processing power of Google's infrastructure. In this episode, we'll go over BigQuery Quick Start, a quick 30-minute lab that introduces you to Google BigQuery. You'll notice on Qwiklabs that you can take this lab in one of two ways. You can use the web UI or the command line tool. Feel free to take the lab you feel most comfortable with, or take both if you want to see how it would work in either scenario. In the lab, you'll query a public data set, load custom data into a table, create a new data set, preview your table, and then query your custom data set. These labs are designed to give you a little taste of the many features available within Google Cloud. Even if you've never used GCP before, you can take this lab and get started. Next up on our quest is Bigtable Quickstart, a command line. A quest is a series of related labs that form a complete learning path on Qwiklabs. Completing this quest earns you this badge to recognize your achievement. You'll be using a student GCP account to work on these labs. But if you're ready to get your own GCP account, here's $300 to get you started.

### [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 8.62-122.66s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=8s
ID: `5cc864c5e5824b24` | Provenance: `whisper_hq`

PRIYANKA VERGADIA- Hi there, Heather again. Hi, I'm Priyanka. You've probably seen me on GCP Live YouTube series. I'm also a customer engineer here at Google. As a CE, I help companies understand their big data. Having access to big data adds no value unless there's a way to use it. PRIYANKA VERGADIA- That's right. Big data requires a way to perform big queries, which brings us to the topic of today's episode, Google BigQuery. Today's data is complex, and handling it requires a massive investment in system architecture and hardware. It doesn't end there, though. You need strategies for scalability. Then, it needs to be managed and maintained. The result? A system where queries can still take minutes to hours to run. PRIYANKA VERGADIA- But what's more important, developing the infrastructure or finding insights from your data? PRIYANKA VERGADIA- Well, this is where Google BigQuery comes in. It's a fully managed, massive scale, low cost, enterprise data warehouse running on top of Google's proven compute, storage, and networking infrastructure. So by replacing the typical hardware setup for a traditional data warehouse with the BigQuery service, there's no infrastructure to manage, no database administrator, and you can focus on analyzing data to find meaningful insights using familiar SQL. BigQuery can serve as a collective home for all analytical data in your organization. BigQuery is fantastic for running ad hoc queries and aggregating queries across extremely large data sets. And it's really fast. It can scan terabytes in seconds and petabytes in minutes. This makes interactive, self-service exploration of massive data sets viable, which means better analysis, more creativity, and you can drive more interesting insights from your data.

### [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 122.66-244.52s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=122s
ID: `33ef73ae485cecec` | Provenance: `whisper_hq`

BigQuery does not replace every enterprise data store, though. For instance, it's not an online transaction processing system. And it's not geared towards applying changes as they happen. Since BigQuery is a self-contained, cloud-based solution, it's also not an on-premise solution. BigQuery and storage resources are allocated dynamically based on your usage patterns. Got a really BigQuery? BigQuery scales for you using the processing power of Google's infrastructure. Sharing and collaboration are easy. You can control access to both the project and your data based on your business needs, such as giving others the ability to view or query your data. And because you can use standard SQL queries, anyone can get involved. SPEAKER 2- Replicating data across multiple geographies ensures a 99.9% SLA. You're always going to be able to access your data, and you won't lose your data. BigQuery also encrypts all data at rest and in transit by default. SPEAKER 1- In terms of pricing, BigQuery separates the concepts of storage and compute. This allows you to scale and pay for each independently. You can either choose a pay-as-you-go model or a flat rate monthly price. Now the fun part, Qwiklabs. You can check out the links to start the Qwiklabs yourself here. These labs provide an introductory walkthrough of how to load and query data using both BigQuery web UI and the command line tool. Keep in mind that these labs will take about 30 minutes each to complete. At this point in the lab, we've loaded a custom data set into the new table. We're going to preview the table and query the custom data set. Locate the table in BigQuery. Open the table and click Preview to view the data. Click Compose Query. Query the baby name's data set.

### [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 244.52-279.18s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=244s
ID: `34c9e330df599e7d` | Provenance: `whisper_hq`

In this demo, the query displays the top five boy names for 2014. Well, that's all the time we have for today. We hope you enjoyed this episode on BigQuery. That's right, don't forget to keep visiting our on-air webinar series, Qwiklabs, and our blogs. All the links are below. You can learn more about BigQuery through our Google Cloud on-demand courses on Coursera. Thanks for watching, and we'll see you soon. In case you missed it, be sure to check out last week's episode, where we discussed Google Cloud Storage. You get to walk through a Qwiklab on creating and managing storage buckets. Give it a shot.

## 04. Working with JSON, Arrays, and Structs in BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/624/labs/597937

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `c1d1313a14dfbc9f` | Provenance: `extracted_page`

# GSP416

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597937

#### Checkpoints

Create a new dataset and table to store the data

Check my progress

/ 20

Execute the query to see how many unique products were viewed

Check my progress

/ 15

Execute the query to use the UNNEST() on array field

Check my progress

/ 15

Create a dataset and a table to ingest JSON data

Check my progress

/ 20

Execute the query to COUNT how many racers were there in total

Check my progress

/ 10

Execute the query that will list the total race time for racers whose names begin with R

Check my progress

/ 10

Execute the query to see which runner ran fastest lap time

Check my progress

/ 10

Create a new dataset and table to store the data

Check my progress

/ 20

Execute the query to see how many unique products were viewed

Check my progress

/ 15

Execute the query to use the UNNEST() on array field

Check my progress

/ 15

Create a dataset and a table to ingest JSON data

Check my progress

/ 20

Execute the query to COUNT how many racers were there in total

Check my progress

/ 10

Execute the query that will list the total race time for racers whose names begin with R

Check my progress

/ 10

Execute the query to see which runner ran fastest lap time

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP416

## Overview

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `e7e8bf039a008ee4` | Provenance: `extracted_page`

[BigQuery](https://cloud.google.com/bigquery) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

In this lab, you work in-depth with semi-structured data (ingesting JSON, Array data types) inside of BigQuery. Denormalizing your schema into a single table with nested and repeated fields can yield performance improvements, but the SQL syntax for working with array data can be tricky. You will practice loading, querying, troubleshooting, and unnesting various semi-structured datasets.

### What you'll do

In this lab, you learn how to:

- Load and query semi-structured data including unnesting.
- Troubleshoot queries on semi-structured data.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `85448bf1bb60f90f` | Provenance: `extracted_page`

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

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `cb04787045ea159f` | Provenance: `extracted_page`

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Open the BigQuery console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

The BigQuery console opens.

## Task 1. Create a new dataset to store the tables

1. In your BigQuery, click the three dots next to your Project ID and select **Create dataset**:

2. Set the **Dataset ID** to `fruit_store`. Leave the other options at their default values (Data Location, Default Expiration).
3. Click **Create dataset**.

## Task 2. Practice working with arrays in SQL

Normally in SQL you will have a single value for each row like this list of fruits below:

|  |  |
| --- | --- |
| **Row** | **Fruit** |
| 1 | raspberry |
| 2 | blackberry |
| 3 | strawberry |
| 4 | cherry |

What if you wanted a list of fruit items for each person at the store? It could look something like this:

|  |  |  |
| --- | --- | --- |
| **Row** | **Fruit** | **Person** |
| 1 | raspberry | sally |
| 2 | blackberry | sally |
| 3 | strawberry | sally |
| 4 | cherry | sally |
| 5 | orange | frederick |
| 6 | apple | frederick |

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `c0fdce8a6681385f` | Provenance: `extracted_page`

In traditional relational database SQL, you would look at the repetition of names and immediately think of splitting the above table into two separate tables: Fruit Items and People. That process is called [normalization](https://en.wikipedia.org/wiki/Database_normalization) (going from one table to many). This is a common approach for transactional databases like mySQL.

For data warehousing, data analysts often go the reverse direction (denormalization) and bring many separate tables into one large reporting table.

Now, you're going to learn a different approach that stores data at different levels of granularity all in one table using repeated fields:

|  |  |  |
| --- | --- | --- |
| **Row** | **Fruit (array)** | **Person** |
| 1 | raspberry | sally |
| blackberry |
| strawberry |
| cherry |
| 2 | orange | frederick |
| apple |

What looks strange about the previous table?

- It's only two rows.
- There are multiple field values for Fruit in a single row.
- The people are associated with all of the field values.

What the key insight? The `array` data type!

An easier way to interpret the Fruit array:

|  |  |  |
| --- | --- | --- |
| **Row** | **Fruit (array)** | **Person** |
| 1 | [raspberry, blackberry, strawberry, cherry] | sally |
| 2 | [orange, apple] | frederick |

Both of these tables are exactly the same. There are two key learnings here:

- An array is simply a list of items in brackets [ ]
- BigQuery visually displays arrays as *flattened*. It simply lists the value in the array vertically (note that all of those values still belong to a single row)

Try it yourself.

1. Enter the following in the BigQuery Query Editor:

#standardSQL
SELECT
['raspberry', 'blackberry', 'strawberry', 'cherry'] AS fruit\_array

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `1e5265f47ca86c53` | Provenance: `extracted_page`

2. Click **Run**.
3. Now try executing this one:

#standardSQL
SELECT
['raspberry', 'blackberry', 'strawberry', 'cherry', 1234567] AS fruit\_array

You should get an error that looks like the following:

**Error:** `Array elements of types {INT64, STRING} do not have a common supertype at [3:1]`

Arrays can only share one data type (all strings, all numbers).

4. Here's the final table to query against:

#standardSQL
SELECT person, fruit\_array, total\_cost FROM `data-to-insights.advanced.fruit\_store`;

5. Click **Run**.
6. After viewing the results, click the **JSON** tab to view the nested structure of the results.

### Loading semi-structured JSON into BigQuery

What if you had a JSON file that you needed to ingest into BigQuery?

Create a new table `fruit_details` in the dataset.

1. Click on `fruit_store` dataset.

Now you will see the **Create Table** option.

**Note:** You may have to widen your browser window to see the Create table option.

2. Add the following details for the table:

- **Source**: Choose **Google Cloud Storage** in the **Create table from** dropdown.
- **Select file from Cloud Storage bucket**: `spls/gsp416/data-insights-course/labs/optimizing-for-performance/shopping_cart.json`
- **File format**: JSONL (Newline delimited JSON)

3. Call the new table `fruit_details`.
4. Check the checkbox of **Schema (Auto detect)**.
5. Click **Create table**.

In the schema, note that `fruit_array` is marked as REPEATED which means it's an array.

**Recap**

- BigQuery natively supports arrays
- Array values must share a data type
- Arrays are called REPEATED fields in BigQuery

Click *Check my progress* to verify the objective.
Create a new dataset and table to store our data

## Task 3. Create your own arrays with ARRAY\_AGG()

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `1f022572f135df50` | Provenance: `extracted_page`

Don't have arrays in your tables already? You can create them!

1. **Copy and paste** the below query to explore this public dataset:

SELECT
fullVisitorId,
date,
v2ProductName,
pageTitle
FROM `data-to-insights.ecommerce.all\_sessions`
WHERE visitId = 1501570398
ORDER BY date

2. Click **Run** and view the results.

Now, use the `ARRAY_AGG()` function to aggregate our string values into an array.

3. **Copy and paste** the below query to explore this public dataset:

SELECT
fullVisitorId,
date,
ARRAY\_AGG(v2ProductName) AS products\_viewed,
ARRAY\_AGG(pageTitle) AS pages\_viewed
FROM `data-to-insights.ecommerce.all\_sessions`
WHERE visitId = 1501570398
GROUP BY fullVisitorId, date
ORDER BY date

4. Click **Run** and view the results

5. Next, use the `ARRAY_LENGTH()` function to count the number of pages and products that were viewed:

SELECT
fullVisitorId,
date,
ARRAY\_AGG(v2ProductName) AS products\_viewed,
ARRAY\_LENGTH(ARRAY\_AGG(v2ProductName)) AS num\_products\_viewed,
ARRAY\_AGG(pageTitle) AS pages\_viewed,
ARRAY\_LENGTH(ARRAY\_AGG(pageTitle)) AS num\_pages\_viewed
FROM `data-to-insights.ecommerce.all\_sessions`
WHERE visitId = 1501570398
GROUP BY fullVisitorId, date
ORDER BY date

6. Next, deduplicate the pages and products so you can see how many unique products were viewed by adding `DISTINCT` to `ARRAY_AGG()`:

SELECT
fullVisitorId,
date,
ARRAY\_AGG(DISTINCT v2ProductName) AS products\_viewed,
ARRAY\_LENGTH(ARRAY\_AGG(DISTINCT v2ProductName)) AS distinct\_products\_viewed,
ARRAY\_AGG(DISTINCT pageTitle) AS pages\_viewed,
ARRAY\_LENGTH(ARRAY\_AGG(DISTINCT pageTitle)) AS distinct\_pages\_viewed
FROM `data-to-insights.ecommerce.all\_sessions`
WHERE visitId = 1501570398
GROUP BY fullVisitorId, date
ORDER BY date

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `6a1d9afcde790890` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Execute the query to see how many unique products were viewed

**Recap**

You can do some pretty useful things with arrays like:

- finding the number of elements with `ARRAY_LENGTH(<array>)`
- deduplicating elements with `ARRAY_AGG(DISTINCT <field>)`
- ordering elements with `ARRAY_AGG(<field> ORDER BY <field>)`
- limiting `ARRAY_AGG(<field> LIMIT 5)`

## Task 4. Query tables containing arrays

The BigQuery Public Dataset for Google Analytics `bigquery-public-data.google_analytics_sample` has many more fields and rows than our course dataset `data-to-insights.ecommerce.all_sessions`. More importantly, it already stores field values like products, pages, and transactions natively as ARRAYs.

1. **Copy and paste** the below query to explore the available data and see if you can find fields with repeated values (arrays):

SELECT
\*
FROM `bigquery-public-data.google\_analytics\_sample.ga\_sessions\_20170801`
WHERE visitId = 1501570398

2. **Run** the query.
3. **Scroll right** in the results until you see the `hits.product.v2ProductName` field (multiple field aliases are discussed shortly).

The amount of fields available in the Google Analytics schema can be overwhelming for analysis.

4. Try to query just the visit and page name fields like before:

SELECT
visitId,
hits.page.pageTitle
FROM `bigquery-public-data.google\_analytics\_sample.ga\_sessions\_20170801`
WHERE visitId = 1501570398

You will get an error:
**Error:**`Cannot access field page on a value with type ARRAY<STRUCT<hitNumber INT64, time INT64, hour INT64, ...>> at [3:8]`

Before you can query REPEATED fields (arrays) normally, you must first break the arrays back into rows.

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `33e5c1959eb12abb` | Provenance: `extracted_page`

For example, the array for `hits.page.pageTitle` is stored currently as a single row like:

['homepage','product page','checkout']

and it needs to be:

['homepage',
'product page',
'checkout']

How do you do that with SQL?

**Answer:** Use the UNNEST() function on your array field:

SELECT DISTINCT
visitId,
h.page.pageTitle
FROM `bigquery-public-data.google\_analytics\_sample.ga\_sessions\_20170801`,
UNNEST(hits) AS h
WHERE visitId = 1501570398
LIMIT 10

We'll cover UNNEST() more in detail later but for now just know that:

- You need to UNNEST() arrays to bring the array elements back into rows
- UNNEST() always follows the table name in your FROM clause (think of it conceptually like a pre-joined table)

Click *Check my progress* to verify the objective.
Execute the query to use the UNNEST() on array field

## Task 5. Introduction to STRUCTs

You may have wondered why the field alias `hit.page.pageTitle` looks like three fields in one separated by periods. Just as ARRAY values give you the flexibility to *go deep* into the granularity of your fields, another data type allows you to *go wide* in your schema by grouping related fields together. That SQL data type is the [STRUCT](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types#struct-type) data type.

The easiest way to think about a STRUCT is to consider it conceptually like a separate table that is already pre-joined into your main table.

A STRUCT can have:

- One or many fields in it
- The same or different data types for each field
- It's own alias

Sounds just like a table right?

### Explore a dataset with STRUCTs

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `bcd474123f04e701` | Provenance: `extracted_page`

1. To open the **bigquery-public-data** dataset, in the **Classic explorer** pane switch to **Explorer** tab, click **+Add Data**.In the left pane, click **Star a project by name** and enter the name `bigquery-public-data`
2. Click **Star**.

The `bigquery-public-data` project is listed in the Explorer section.

3. Open **bigquery-public-data**.
4. Click **Datasets**.
5. Find and open **google\_analytics\_sample** dataset.
6. Click the **ga\_sessions\_20170801** table.
7. Start scrolling through the schema and answer the following question by using the find feature of your browser.

As you can imagine, there is an incredible amount of website session data stored for a modern ecommerce website.

The main advantage of having 32 STRUCTs in a single table is it allows you to run queries like this one without having to do any JOINs:

SELECT
visitId,
totals.\*,
device.\*
FROM `bigquery-public-data.google\_analytics\_sample.ga\_sessions\_20170801`
WHERE visitId = 1501570398
LIMIT 10
**Note:** The `.*` syntax tells BigQuery to return all fields for that STRUCT (much like it would if `totals.*` was a separate table we joined against).

Storing your large reporting tables as STRUCTs (pre-joined "tables") and ARRAYs (deep granularity) allows you to:

- Gain significant performance advantages by avoiding 32 table JOINs
- Get granular data from ARRAYs when you need it but not be punished if you don't (BigQuery stores each column individually on disk)
- Have all the business context in one table as opposed to worrying about JOIN keys and which tables have the data you need

## Task 6. Practice with STRUCTs and arrays

The next dataset will be lap times of runners around the track. Each lap will be called a "split".

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `89e29d1c89fca599` | Provenance: `extracted_page`

1. With this query, try out the STRUCT syntax and note the different field types within the struct container:

#standardSQL
SELECT STRUCT("Rudisha" as name, 23.4 as split) as runner

|  |  |  |
| --- | --- | --- |
| **Row** | **runner.name** | **runner.split** |
| 1 | Rudisha | 23.4 |

What do you notice about the field aliases? Since there are fields nested within the struct (name and split are a subset of runner) you end up with a dot notation.

What if the runner has multiple split times for a single race (like time per lap)?

With an array of course!

2. Run the below query to confirm:

#standardSQL
SELECT STRUCT("Rudisha" as name, [23.4, 26.3, 26.4, 26.1] as splits) AS runner

|  |  |  |
| --- | --- | --- |
| **Row** | **runner.name** | **runner.splits** |
| 1 | Rudisha | 23.4 |
| 26.3 |
| 26.4 |
| 26.1 |

To recap:

- Structs are containers that can have multiple field names and data types nested inside.
- Arrays can be one of the field types inside of a Struct (as shown above with the splits field).

### Practice ingesting JSON data

1. Create a new dataset titled `racing`.
2. Click on `racing` dataset and click **Create Table**.

**Note**: You may have to widen your browser window to see the Create table option.

- **Source**: select **Google Cloud Storage** under **Create table from** dropdown.
- **Select file from Cloud Storage bucket**: `spls/gsp416/data-insights-course/labs/optimizing-for-performance/race_results.json`
- **File format**: JSONL (Newline delimited JSON)
- In **Schema**, click on **Edit as text** slider and add the following:

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `94be1da0d0a8aa2e` | Provenance: `extracted_page`

[
{
"name": "race",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "participants",
"type": "RECORD",
"mode": "REPEATED",
"fields": [
{
"name": "name",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "splits",
"type": "FLOAT",
"mode": "REPEATED"
}
]
}
]

3. Call the new table `race_results`.
4. Click **Create table**.
5. After the load job is successful, preview the schema for the newly created table:

Which field is the STRUCT? How do you know?

The **participants** field is the STRUCT because it is of type RECORD.

Which field is the ARRAY?

The `participants.splits` field is an array of floats inside of the parent `participants` struct. It has a REPEATED Mode which indicates an array. Values of that array are called nested values since they are multiple values inside of a single field.

Click *Check my progress* to verify the objective.
Create a dataset and a table to ingest JSON data

### Practice querying nested and repeated fields

1. Let's see all of our racers for the 800 Meter race:

#standardSQL
SELECT \* FROM racing.race\_results

How many rows were returned?

**Answer:** 1

What if you wanted to list the name of each runner and the type of race?

2. Run the below schema and see what happens:

#standardSQL
SELECT race, participants.name
FROM racing.race\_results

**Error:** `Cannot access field name on a value with type ARRAY<STRUCT<name STRING, splits ARRAY<FLOAT64>>>> at [2:27]`

Much like forgetting to GROUP BY when you use aggregation functions, here there are two different levels of granularity. One row for the race and three rows for the participants names. So how do you change this...

|  |  |  |
| --- | --- | --- |
| **Row** | **race** | **participants.name** |
| 1 | 800M | Rudisha |
| 2 | ??? | Makhloufi |
| 3 | ??? | Murphy |

...to this:

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `0a8799388670cc69` | Provenance: `extracted_page`

|  |  |  |
| --- | --- | --- |
| **Row** | **race** | **participants.name** |
| 1 | 800M | Rudisha |
| 2 | 800M | Makhloufi |
| 3 | 800M | Murphy |

In traditional relational SQL, if you had a races table and a participants table what would you do to get information from both tables? You would JOIN them together. Here the participant STRUCT (which is conceptually very similar to a table) is already part of your races table but is not yet correlated correctly with your non-STRUCT field "race".

Can you think of what two word SQL command you would use to correlate the 800M race with each of the racers in the first table?

**Answer:** CROSS JOIN

Great!

3. Now try running this:

#standardSQL
SELECT race, participants.name
FROM racing.race\_results
CROSS JOIN
participants # this is the STRUCT (it is like a table within a table)

`Table name "participants" missing dataset while no default dataset is set in the request`.

Even though the participants STRUCT is like a table, it is still technically a field in the `racing.race_results` table.

4. Add the dataset name to the query:

#standardSQL
SELECT race, participants.name
FROM racing.race\_results
CROSS JOIN
race\_results.participants # full STRUCT name

5. And click **Run**.

Wow! You've successfully listed all of the racers for each race!

|  |  |  |
| --- | --- | --- |
| **Row** | **race** | **name** |
| 1 | 800M | Rudisha |
| 2 | 800M | Makhloufi |
| 3 | 800M | Murphy |
| 4 | 800M | Bosse |
| 5 | 800M | Rotich |
| 6 | 800M | Lewandowski |
| 7 | 800M | Kipketer |
| 8 | 800M | Berian |

6. You can simplify the last query by:

- Adding an alias for the original table
- Replacing the words "CROSS JOIN" with a comma (a comma implicitly cross joins)

This will give you the same query result:

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `5593c4991e3a14fa` | Provenance: `extracted_page`

#standardSQL
SELECT race, participants.name
FROM racing.race\_results AS r, r.participants

If you have more than one race type (800M, 100M, 200M), wouldn't a CROSS JOIN just associate every racer name with every possible race like a cartesian product?

**Answer**: No. This is a *correlated* cross join which only unpacks the elements associated with a single row. For a greater discussion, see [working with ARRAYs and STRUCTs](https://cloud.google.com/bigquery/docs/reference/standard-sql/arrays#flattening-arrays)

Recap of STRUCTs:

- A SQL [STRUCT](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types#struct-type) is simply a container of other data fields which can be of different data types. The word struct means data structure. Recall the example from earlier:
  ``` STRUCT(``"Rudisha" as name, [23.4, 26.3, 26.4, 26.1] as splits``)`` AS runner ```
- STRUCTs are given an alias (like runner above) and can conceptually be thought of as a table inside of your main table.
- STRUCTs (and ARRAYs) must be unpacked before you can operate over their elements. Wrap an UNNEST() around the name of the struct itself or the struct field that is an array in order to unpack and flatten it.

## Task 7. Lab question: STRUCT()

Answer the below questions using the `racing.race_results` table you created previously.

**Task:** Write a query to COUNT how many racers were there in total.

- To start, use the below partially written query:

#standardSQL
SELECT COUNT(participants.name) AS racer\_count
FROM racing.race\_results
**Note:** Remember you will need to cross join in your struct name as an additional data source after the `FROM`.

Possible solution:

#standardSQL
SELECT COUNT(p.name) AS racer\_count
FROM racing.race\_results AS r, UNNEST(r.participants) AS p

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `e73baf2539f4d684` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Row** | **racer\_count** |
| 1 | 8 |

**Answer:** There were 8 racers who ran the race.

Click *Check my progress* to verify the objective.
Execute the query to COUNT how many racers were there in total

## Task 8. Lab question: Unpacking arrays with UNNEST( )

Write a query that will list the total race time for racers whose names begin with R. Order the results with the fastest total time first. Use the UNNEST() operator and start with the partially written query below.

- Complete the query:

#standardSQL
SELECT
p.name,
SUM(split\_times) as total\_race\_time
FROM racing.race\_results AS r
, r.participants AS p
, p.splits AS split\_times
WHERE
GROUP BY
ORDER BY
;
**Note:**

- You will need to unpack both the struct and the array within the struct as data sources after your FROM clause.
- Be sure to use aliases where appropriate.

Possible solution:

#standardSQL
SELECT
p.name,
SUM(split\_times) as total\_race\_time
FROM racing.race\_results AS r
, UNNEST(r.participants) AS p
, UNNEST(p.splits) AS split\_times
WHERE p.name LIKE 'R%'
GROUP BY p.name
ORDER BY total\_race\_time ASC;

|  |  |  |
| --- | --- | --- |
| **Row** | **name** | **total\_race\_time** |
| 1 | Rudisha | 102.19999999999999 |
| 2 | Rotich | 103.6 |

Click *Check my progress* to verify the objective.
Execute the query that will list the total race time for racers whose names begin with R

## Task 9. Filter within array values

You happened to see that the fastest lap time recorded for the 800 M race was 23.2 seconds, but you did not see which runner ran that particular lap. Create a query that returns that result.

- Complete the partially written query:

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `0158d66ca3b1f5db` | Provenance: `extracted_page`

#standardSQL
SELECT
p.name,
split\_time
FROM racing.race\_results AS r
, r.participants AS p
, p.splits AS split\_time
WHERE split\_time = ;

Possible solution:

#standardSQL
SELECT
p.name,
split\_time
FROM racing.race\_results AS r
, UNNEST(r.participants) AS p
, UNNEST(p.splits) AS split\_time
WHERE split\_time = 23.2;

|  |  |  |
| --- | --- | --- |
| **Row** | **name** | **split\_time** |
| 1 | Kipketer | 23.2 |

Click *Check my progress* to verify the objective.
Execute the query to see which runner ran fastest lap time

## Congratulations!

You've successfully ingested JSON datasets, created ARRAYs and STRUCTs, and unnested semi-structured data for insights.

### Next steps / Learn more

- For additional reading, refer to [Working with Arrays](https://cloud.google.com/bigquery/docs/reference/standard-sql/arrays).
- Check out these labs:
  - [Creating Date-Partitioned Tables in BigQuery](https://google.qwiklabs.com/catalog_lab/1482)
  - [Predict Taxi Fare with a BigQuery ML Forecasting Model](https://google.qwiklabs.com/catalog_lab/1102)
  - [Ingesting New datasets into BigQuery](https://google.qwiklabs.com/catalog_lab/1480)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated December 16, 2025**

**Lab Last Tested December 16, 2025**

### [page] GSP416
Source: https://www.skills.google/paths/16/course_templates/624/labs/597937
ID: `38a0b01aebd74165` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 05. Build a Data Warehouse with BigQuery: Challenge Lab (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/624/labs/597938

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `c8117ad4ffe85986` | Provenance: `extracted_page`

# GSP340

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597938

#### Checkpoints

task1

Check my progress

/ 10

task2

Check my progress

/ 10

task3

Check my progress

/ 10

task4

Check my progress

/ 10

task1

Check my progress

/ 10

task2

Check my progress

/ 10

task3

Check my progress

/ 10

task4

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP340

## Overview

In a challenge lab you’re given a scenario and a set of tasks. Instead of following step-by-step instructions, you will use the skills learned from the labs in the course to figure out how to complete the tasks on your own! An automated scoring system (shown on this page) will provide feedback on whether you have completed your tasks correctly.

When you take a challenge lab, you will not be taught new Google Cloud concepts. You are expected to extend your learned skills, like changing default values and reading and researching error messages to fix your own mistakes.

To score 100% you must successfully complete all tasks within the time period!

This lab is recommended for students enrolled in the [Build a Data Warehouse with BigQuery](https://www.skills.google/course_templates/624) skill badge.

### Setup

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `f476b3035cd2b2be` | Provenance: `extracted_page`

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

**Note:**  Once the lab environment has been fully provisioned, the tasks will become visible. The tasks that are assigned to you are independent, so you are free to perform the tasks in any order you want.

## Challenge scenario

You are part of an international public health organization which is tasked with developing a machine learning model to predict the daily case count for countries during the Covid-19 pandemic. As a junior member of the Data Science team you've been assigned to use your data warehousing skills to develop a table containing the features for the machine learning model.

You are expected to have the skills and knowledge for this task, so don't expect step-by-step guides to be provided.

## Task 1

Click **Check my progress** to verify the objective.

Verify Task

## Task 2

Click **Check my progress** to verify the objective.

Verify Task

## Task 3

Click **Check my progress** to verify the objective.

Verify Task

## Task 4

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `300f8c27d21c302f` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.

Verify Task

## Tips and tricks

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `2977fe9d10f181c6` | Provenance: `extracted_page`

- **Tip 1**. Remember that if you are instructed to create table you must exclude the United Kingdom (`GBR`), Brazil (`BRA`), Canada (`CAN`) and the United States (`USA`) data.
- **Tip 2**. If you are updating the schema for a BigQuery table you can use the console to add the columns and record elements or you can use the command line `bq`utility to update the schema by providing a JSON file with all of field definitions as explained [in the BigQuery Standard SQL reference documentation.](https://cloud.google.com/bigquery/docs/managing-table-schemas#manually_adding_an_empty_column)
- **Tip 3**. The `covid19_ecdc` table in the [European Center for Disease Control COVID 19 public dataset](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=covid19_ecdc&page=dataset) contains a `population` column that you can use if you are populating the `population`column based on your task description.
- **Tip 4**. The `country_names_area` table from the [Census Bureau International public dataset](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=census_bureau_international&page=dataset) does not contain a three letter country code column, but you can join it to table provided in task description using the full text `country_name` column that exists in both tables.
- **Tip 5**. If you are updating the mobility record remember that you must select (and average) a number of records for each country and date combination so that you get a single average of each child column in the mobility record. You must join the resulting data to your working table using the same combination of country name and date that you used to group the source mobility records to ensure there is a unique mapping between the averaged source mobility table results and the records in

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `705222b919e2fcd7` | Provenance: `extracted_page`

your table that have a single entry for each country and date combination.
- **TIP 6**. The UNION option followed by the ALL keyword combines the results of two queries where each query lists distinct results without combining duplicate results that arise from the union into a single row.

## Congratulations!

### Earn your next skill badge

This self-paced lab is part of the [Build a Data Warehouse with BigQuery](https://www.skills.google/course_templates/624) skill badge. Completing this skill badge earns you the badge above, to recognize your achievement. Share your badge on your resume and social platforms, and announce your accomplishment using #GoogleCloudBadge.

This skill badge is part of Google Cloud’s [Data Engineer](https://cloud.google.com/learn/training/data-engineering-and-analytics#data-engineer-learning-path) learning path. If you have already completed the other skill badges in this learning path, search [the catalog](https://www.skills.google/catalog?keywords=skill%20badge) for other skill badges in which you can enroll.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated July 29, 2026**

**Lab Last Tested July 29, 2026**

### [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `9de10f5fbe981f01` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

