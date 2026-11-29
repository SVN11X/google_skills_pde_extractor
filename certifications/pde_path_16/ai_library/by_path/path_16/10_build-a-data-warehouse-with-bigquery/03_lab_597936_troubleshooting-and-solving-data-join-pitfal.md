# Troubleshooting and Solving Data Join Pitfalls

- Module: Build a Data Warehouse with BigQuery (`course_templates_624`)
- Submodule: `lab_597936` (kind: `lab`, order: 3)
- Chunks: 20 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/624/labs/597936, https://www.youtube.com/watch?v=dOpNxH64JIU, https://www.youtube.com/watch?v=rwZsPjCTkhw

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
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

## [page] GSP412
Source: https://www.skills.google/paths/16/course_templates/624/labs/597936
ID: `7ea14d3d336b4692` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [video_transcript] Video dOpNxH64JIU
Source: https://www.youtube.com/watch?v=dOpNxH64JIU
Time: 4.85-72.89s | https://www.youtube.com/watch?v=dOpNxH64JIU&t=4s
ID: `9d8d587c9b1eec4e` | Provenance: `whisper_hq`

Storing and querying massive data sets can be time-consuming and expensive without the right hardware and infrastructure. Google BigQuery is an enterprise data warehouse that solves this problem by enabling super-fast SQL queries using the processing power of Google's infrastructure. In this episode, we'll go over BigQuery Quick Start, a quick 30-minute lab that introduces you to Google BigQuery. You'll notice on Qwiklabs that you can take this lab in one of two ways. You can use the web UI or the command line tool. Feel free to take the lab you feel most comfortable with, or take both if you want to see how it would work in either scenario. In the lab, you'll query a public data set, load custom data into a table, create a new data set, preview your table, and then query your custom data set. These labs are designed to give you a little taste of the many features available within Google Cloud. Even if you've never used GCP before, you can take this lab and get started. Next up on our quest is Bigtable Quickstart, a command line. A quest is a series of related labs that form a complete learning path on Qwiklabs. Completing this quest earns you this badge to recognize your achievement. You'll be using a student GCP account to work on these labs. But if you're ready to get your own GCP account, here's $300 to get you started.

## [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 8.62-122.66s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=8s
ID: `5cc864c5e5824b24` | Provenance: `whisper_hq`

PRIYANKA VERGADIA- Hi there, Heather again. Hi, I'm Priyanka. You've probably seen me on GCP Live YouTube series. I'm also a customer engineer here at Google. As a CE, I help companies understand their big data. Having access to big data adds no value unless there's a way to use it. PRIYANKA VERGADIA- That's right. Big data requires a way to perform big queries, which brings us to the topic of today's episode, Google BigQuery. Today's data is complex, and handling it requires a massive investment in system architecture and hardware. It doesn't end there, though. You need strategies for scalability. Then, it needs to be managed and maintained. The result? A system where queries can still take minutes to hours to run. PRIYANKA VERGADIA- But what's more important, developing the infrastructure or finding insights from your data? PRIYANKA VERGADIA- Well, this is where Google BigQuery comes in. It's a fully managed, massive scale, low cost, enterprise data warehouse running on top of Google's proven compute, storage, and networking infrastructure. So by replacing the typical hardware setup for a traditional data warehouse with the BigQuery service, there's no infrastructure to manage, no database administrator, and you can focus on analyzing data to find meaningful insights using familiar SQL. BigQuery can serve as a collective home for all analytical data in your organization. BigQuery is fantastic for running ad hoc queries and aggregating queries across extremely large data sets. And it's really fast. It can scan terabytes in seconds and petabytes in minutes. This makes interactive, self-service exploration of massive data sets viable, which means better analysis, more creativity, and you can drive more interesting insights from your data.

## [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 122.66-244.52s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=122s
ID: `33ef73ae485cecec` | Provenance: `whisper_hq`

BigQuery does not replace every enterprise data store, though. For instance, it's not an online transaction processing system. And it's not geared towards applying changes as they happen. Since BigQuery is a self-contained, cloud-based solution, it's also not an on-premise solution. BigQuery and storage resources are allocated dynamically based on your usage patterns. Got a really BigQuery? BigQuery scales for you using the processing power of Google's infrastructure. Sharing and collaboration are easy. You can control access to both the project and your data based on your business needs, such as giving others the ability to view or query your data. And because you can use standard SQL queries, anyone can get involved. SPEAKER 2- Replicating data across multiple geographies ensures a 99.9% SLA. You're always going to be able to access your data, and you won't lose your data. BigQuery also encrypts all data at rest and in transit by default. SPEAKER 1- In terms of pricing, BigQuery separates the concepts of storage and compute. This allows you to scale and pay for each independently. You can either choose a pay-as-you-go model or a flat rate monthly price. Now the fun part, Qwiklabs. You can check out the links to start the Qwiklabs yourself here. These labs provide an introductory walkthrough of how to load and query data using both BigQuery web UI and the command line tool. Keep in mind that these labs will take about 30 minutes each to complete. At this point in the lab, we've loaded a custom data set into the new table. We're going to preview the table and query the custom data set. Locate the table in BigQuery. Open the table and click Preview to view the data. Click Compose Query. Query the baby name's data set.

## [video_transcript] Video rwZsPjCTkhw
Source: https://www.youtube.com/watch?v=rwZsPjCTkhw
Time: 244.52-279.18s | https://www.youtube.com/watch?v=rwZsPjCTkhw&t=244s
ID: `34c9e330df599e7d` | Provenance: `whisper_hq`

In this demo, the query displays the top five boy names for 2014. Well, that's all the time we have for today. We hope you enjoyed this episode on BigQuery. That's right, don't forget to keep visiting our on-air webinar series, Qwiklabs, and our blogs. All the links are below. You can learn more about BigQuery through our Google Cloud on-demand courses on Coursera. Thanks for watching, and we'll see you soon. In case you missed it, be sure to check out last week's episode, where we discussed Google Cloud Storage. You get to walk through a Qwiklab on creating and managing storage buckets. Give it a shot.

