# Creating a Data Warehouse Through Joins and Unions

- Module: Build a Data Warehouse with BigQuery (`course_templates_624`)
- Submodule: `lab_597934` (kind: `lab`, order: 1)
- Chunks: 9 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/624/labs/597934

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

## [page] GSP413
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

