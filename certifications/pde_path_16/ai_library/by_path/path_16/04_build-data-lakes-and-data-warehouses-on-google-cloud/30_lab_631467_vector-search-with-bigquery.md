# Vector search with BigQuery

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `lab_631467` (kind: `lab`, order: 30)
- Chunks: 7 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/54/labs/631467

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `cb1f8c8412d19f1e` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/54/labs/631467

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `fb29b56d3846e94a` | Provenance: `extracted_page`

Have you ever been shopping online and been impressed by how a website can recommend products that are incredibly similar to what you're searching for, even if you can't quite describe them with words? This is often powered by vector search, a technique that goes beyond simple keyword matching. Instead of just searching for text, vector search analyzes the underlying features and characteristics of an item, allowing it to find things that are conceptually or visually similar. In this lab, you'll get hands-on experience using the powerful and scalable vector search capabilities built directly into BigQuery.

For a global retailer like Cymbal E-commerce, this technology is a game-changer for customer experience. Imagine a customer searching for a "lightweight jacket for hiking." A traditional keyword search might miss the perfect product if its description uses "windbreaker" instead of "jacket." With vector search, Cymbal can analyze embeddings—numerical representations of product images and descriptions—to return a list of all relevant outerwear, regardless of the exact terminology. This helps customers discover the products they want faster, making them happier and boosting sales. Let's dive in and build this for Cymbal!

In this lab, you learn how to use BigQuery to perform vector searches.

**Note:** In this lab, you'll use a public database of patents instead of Cymbal's proprietary product listings and detailed descriptions for privacy reasons. The process is the same; you only need to change the dataset, table, and column names to match your source data.

### What you'll do

- Use an ML model to generate embeddings
- Create a vector index
- Use the `VECTOR_SEARCH` function against the embeddings you created

## Setup and requirements

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `5f01a385a8e33a10` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `bacdcaf2f08da160` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `ad245b97efdbe6ff` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `2a9ccb897c4a8f57` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/54/labs/631467
ID: `0d7d5ef5dde3daf4` | Provenance: `extracted_page`

You created an AI model, embeddings for your data, a vector index, and queried using the index to find the items most closely related to your search term.

Previous

Next

