# Explore Data with Gemini in BigQuery

- Module: Boost Productivity with Gemini in BigQuery (`course_templates_1169`)
- Submodule: `lab_608709` (kind: `lab`, order: 3)
- Chunks: 12 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/1169/labs/608709

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `63c75175307bd84c` | Provenance: `extracted_page`

# GSP1257

Origen: https://www.skills.google/paths/16/course_templates/1169/labs/608709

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `e91dd6658ff41af8` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `63b39afc350ee47f` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `330c47b9f871e7a3` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `8c0ba6e0e31a736b` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `12e90ac87b0e8019` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `9f5fdadf4e9f9eea` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `84ea356e800e166a` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `b84fb76d59be51bf` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `33f30b3cecf75d1b` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `6ef989a4aa71d900` | Provenance: `extracted_page`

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

## [page] GSP1257
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608709
ID: `b7d95469a6b0e057` | Provenance: `extracted_page`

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

