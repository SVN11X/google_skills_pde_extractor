# Use Data Canvas to Visualize and Design Queries

- Module: Boost Productivity with Gemini in BigQuery (`course_templates_1169`)
- Submodule: `lab_608713` (kind: `lab`, order: 7)
- Chunks: 14 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/1169/labs/608713

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `7a94ed85cab0ea86` | Provenance: `extracted_page`

# GSP1259

Origen: https://www.skills.google/paths/16/course_templates/1169/labs/608713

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `f4a5c14e4041bbfb` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `cb58841f15b2c809` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `abcfd0d38a039487` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `d043d54ab5040280` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `bbad1a28efad75ed` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `15dcded7c7071b11` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `5e9fc13fa7ec813c` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `56148a66411e9750` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `000b6d60ff3126b2` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `acc704ffcfb805aa` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `5211f60d0a12f9ef` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `46512885a8285272` | Provenance: `extracted_page`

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

## [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `c00c1cbd91c04781` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on August 27, 2026**

**Lab last tested on August 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

