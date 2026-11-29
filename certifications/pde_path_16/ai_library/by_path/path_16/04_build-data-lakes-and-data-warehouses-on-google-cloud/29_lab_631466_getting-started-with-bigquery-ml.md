# Getting Started with BigQuery ML

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `lab_631466` (kind: `lab`, order: 29)
- Chunks: 8 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/54/labs/631466

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `2227403ea6f1f8ed` | Provenance: `extracted_page`

# GSP247

Origen: https://www.skills.google/paths/16/course_templates/54/labs/631466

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `9765dd168e05d908` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `cec16bb96c8a094e` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `cecb6913cd8f173d` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `747ad54f7947d6d7` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `5522fd42864a2e5f` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `8d0424aed03f4f3c` | Provenance: `extracted_page`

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

## [page] GSP247
Source: https://www.skills.google/paths/16/course_templates/54/labs/631466
ID: `9a2be2b2433d3a57` | Provenance: `extracted_page`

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

