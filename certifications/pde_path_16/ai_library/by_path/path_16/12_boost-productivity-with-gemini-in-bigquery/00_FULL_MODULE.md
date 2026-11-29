# 12. Boost Productivity with Gemini in BigQuery

- Path: `16` | Module ID: `course_templates_1169`
- Submodules: 11 | Total chunks: 64

## Tabla de contenidos

- 00. Boost Productivity with Gemini in BigQuery (`overview`, 1 chunks)
- 01. Use Case (`video`, 3 chunks)
- 02. Explore and Prepare Data (`video`, 5 chunks)
- 03. Explore Data with Gemini in BigQuery (`lab`, 12 chunks)
- 04. Assist Code Development (`video`, 5 chunks)
- 05. Develop Code with Gemini in BigQuery (`lab`, 14 chunks)
- 06. Discover and Visualize Workflow (`video`, 4 chunks)
- 07. Use Data Canvas to Visualize and Design Queries (`lab`, 14 chunks)
- 08. Summary (`video`, 3 chunks)
- 09. Quiz (`quiz`, 1 chunks)
- 10. Reading (`document`, 2 chunks)

## 00. Boost Productivity with Gemini in BigQuery (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/1169

### [page] Boost Productivity with Gemini in BigQuery
Source: https://www.skills.google/paths/16/course_templates/1169
ID: `0847ec80e96a2cef` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery

Origen: https://www.skills.google/paths/16/course_templates/1169

Course

# Boost Productivity with Gemini in BigQuery

4 hours

Introductory

Updated 11 months ago

Start

32

This course explores Gemini in BigQuery, a suite of AI-driven features to assist data-to-AI workflow. These features include data exploration and preparation, code generation and troubleshooting, and workflow discovery and visualization. Through conceptual explanations, a practical use case, and hands-on labs, the course empowers data practitioners to boost their productivity and expedite the development pipeline.

Earn a badge today!

## 01. Use Case (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1169/video/608707, https://www.youtube.com/watch?v=ULJ_sMbFd1g

### [page] Boost Productivity with Gemini in BigQuery - Use Case | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608707
ID: `f72e83c16d2a14bf` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Use Case | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608707

Previous

Mark as completed
Next

### [video_transcript] Video ULJ_sMbFd1g
Source: https://www.youtube.com/watch?v=ULJ_sMbFd1g
Time: 0.0-106.76s | https://www.youtube.com/watch?v=ULJ_sMbFd1g&t=0s
ID: `4fb8650327246631` | Provenance: `whisper_hq`

Data enthusiasts, have you ever wished to have an intelligent AI assistant by your side available 24-7? This smart companion can generate queries based on natural language, review and debug SQL, and visualize insights. If this sounds like your dream too, great news! Gemini and BigQuery can turn these dreams into reality. Hi everyone, my name's Diane and this is Tate. Hi there, happy to be here. We work for a digital native company called DataBeans, where we solve business challenges for our clients with data and AI. Our newest client is Coffee on Wheels, a company that sells coffee from food trucks across cities globally. We hope to help them transform operations by using data and AI. We recently met with Bea, the manager at Coffee on Wheels, to understand the business requirements. Bea envisions a captivating dashboard for the future of food trucks, which achieves three main goals. Enhance sales by identifying top and underperforming menu items and suggesting innovative replacements. Manage customer relationships by analyzing customer reviews and generating proper feedback. And optimize truck logistics by determining real-time truck locations based on weather, events, traffic, and customer preferences. Just like equipping every truck with an intelligent GPS. Wow, cool. I'm excited too, but we should probably discuss some challenges first. Good call. I often struggle with a cold start of unfamiliar data, like those in Coffee on Wheels. It's like being a detective with overwhelming clues, but not knowing where to begin. Totally get it. I'm in the same boat when it comes to data preparation. I normally spend a significant amount of time, typically over 60%, cleaning data and designing pipelines. Time I'd rather spend on analysis. Another challenge is code development.

### [video_transcript] Video ULJ_sMbFd1g
Source: https://www.youtube.com/watch?v=ULJ_sMbFd1g
Time: 106.76-196.74s | https://www.youtube.com/watch?v=ULJ_sMbFd1g&t=106s
ID: `1313f1249808f598` | Provenance: `whisper_hq`

To stay current with data and AI technologies, I'd constantly need to learn new syntax and libraries. I wish I had a 24-7 code assistant to help me generate code and explain them without judgment. Troubleshooting is also crucial after coding. I wish I had a go-to person to help with code review, optimization, debugging, and suggestions. Couldn't agree more. As a visual thinker, I dream of starting a data project by sketching the workflow from data discovery, query formulation, to insights creation. These challenges are common among data practitioners. Let's explore how Gemini and BigQuery addresses these issues and boosts productivity by using AI. Join us in this course to discover the three major goals that Gemini and BigQuery helps you achieve. Explore and prepare data, assist code development, and discover and visualize workflow. Each lesson comes with a hands-on lab, providing you ample opportunities to practice and reinforce your learning. Can't wait. Let's start. Thank you.

## 02. Explore and Prepare Data (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1169/video/608708, https://www.youtube.com/watch?v=fkmbLcz6Svg

### [page] Boost Productivity with Gemini in BigQuery - Explore and Prepare Data | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608708
ID: `4adc9b8994c019ff` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Explore and Prepare Data | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608708

Previous

Mark as completed
Next

### [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 0.21-123.19s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=0s
ID: `81604b8c0970c747` | Provenance: `whisper_hq`

Let's begin with data exploration and preparation. Starting a new project is exciting, but data exploration can be challenging. I often feel like a detective with a mountain of clues, but no clear direction. Let's see how Gemini and BigQuery can help. Gemini-powered tools like Insights and Table Explorer unlock valuable discoveries from data, even for non-technical users with no coding experience. Insights automatically create queries from table metadata, making data exploration a breeze. Here's how it works. Analyze metadata. Insights first scans your table's metadata, like column names and descriptions, to grasp the data's essence. Generate queries. Inspired by this metadata, Insights then creates a list of helpful queries tailored to your tables. These ready-to-use queries hold the key to unveil the hidden patterns. Explore and refine. You dive into these queries and modify them as needed. Run and analyze. You run the query, analyze the results, and uncover the insights. Cool. How about Table Explorer? Table Explorer is your visual tool to explore individual tables. Here's the process. Select fields. You can choose up to 10 fields in a table to focus on. Generate interactive cards. Table Explorer then generates interactive cards, which show the most common values to give you a quick overview. Explore and Filter. You can click on values to drill down for more specific results. Create Queries. Table Explorer automatically creates a query based on your actions. Apply. You can apply the query directly or copy it to the Query Editor for further customization and execution. Think of both Insights and Table Explorer as tour guides of your data to help you with a cold start, navigate through mountains of information, and discover hidden patterns and paths.

### [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 124.71-241.2s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=124s
ID: `5b136f28a11625a8` | Provenance: `whisper_hq`

Amazing. This also opens a door for non-technical users like Bea and her team. Equipped with the tools, they often get deeper insights from the data than we do by leveraging their field expertise. Aside from the advantages, are there any precautions I should take when using these tools? Excellent question. Remember that both tools are limited to working with single tables at a time. This means, for now, they are not capable of performing complex operations, such as joining multiple tables together. Well, that's a great start. The next real challenge lies in data preparation. It's a time-consuming and often tedious task that eats up over 60% of my time, like many other data practitioners. Can't agree more. Big Query uses Gemini to build low-code, visual, AI-augmented data preparations. Let's check out how it can be used for data cleaning and pipeline development. For data cleaning and transformation, Gemini in Big Query provides two options. First, it automatically generates suggestions on the sidebar for tasks like filtering, standardizing, and fixing missing data. You can directly apply the code if desired. Second, you can direct Gemini to perform certain tasks by using natural language prompts. For example, ask Gemini to remove duplicate rows or convert data to a specific format. How about automating a data pipeline? Gemini and BigQuery dramatically enhances ETL, Extract, Transform, Load. It uses generative AI and ML to define transformations. It also ensures data quality with rule-based logic and anomaly detection. Plus, it visualizes the data pipeline as a graph, making it easy to understand the preparation process. This speeds up the ETL development workflow. In this demo, let's see how Insights and Table Explorer in BigQuery can help you explore data.

### [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 241.86-361.72s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=241s
ID: `1ee5b5e15d811c57` | Provenance: `whisper_hq`

Let's say you're curious about the order data. Start by clicking on the table, then select Insights and Generate Insights. It might take a few minutes for BigQuery to scan the metadata and create insights. Once it's done, you'll have a list of query questions tailored to this table. Want to find out most popular menu items by quantity sold? Check out this automatically generated query code. Feel free to give it a try by clicking copy to query and then run. Here are the results. Want to rank the top three items, however, don't know how to code? No worries. Just ask Gemini to do it for you. Type in the hashtag sign, followed by a simple prompt, find top three items. Accept the code, and run it. That's it. You can bring the tab over to the left pane for a better view. Feel free to go through all these auto-generated insights, explore them, run them, and modify them to your needs. Now let's check out the other tool, Table Explorer. This one helps you dive deeper into each table. Let's say you're interested in the location table. Click on the table, then select Table Explorer, and choose the fields you want. Once you save it, you'll get an interactive card for each field showing the most common values. If you're interested in certain values, choose them, and BigQuery will automatically generate the query code for you. Then you can run and modify the code as needed. This is just a quick overview of the major features of Insights and Table Explorer. Feel free to explore more on your own. Cool. Can I try it myself? Absolutely. Here's a hands-on lab for you to explore tools like Insights and Table Explorer. Hey, Diane, up for a quick quiz before the lab? Hit me with it. What does Insights do in BigQuery? A. Automatically generates queries to explore data.

### [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 362.02-387.1s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=362s
ID: `6a3e0abb6c48769a` | Provenance: `whisper_hq`

B. Visualizes the relationships between tables. C. Automatically transforms the data format. or D, generates interactive cards for each table. Hmm, I think it's A. You got it. How can I use the help of Gemini and BigQuery to write code and solve more complex tasks? Let's tackle that topic in the next lesson.

## 03. Explore Data with Gemini in BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1169/labs/608709

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

### [page] GSP1257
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

## 04. Assist Code Development (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1169/video/608710, https://www.youtube.com/watch?v=TRH5sAi0xWQ

### [page] Boost Productivity with Gemini in BigQuery - Assist Code Development | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608710
ID: `3cf88236894832c6` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Assist Code Development | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608710

Previous

Mark as completed
Next

### [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 0.02-116.24s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=0s
ID: `bc5260b7565e3e7d` | Provenance: `whisper_hq`

In the previous lesson, I learned how to explore and prepare data using Gemini and BigQuery. But how can it assist more complex code development, like joining multiple tables? Think of Gemini and BigQuery as a coding partner. It aids in every step of code development and troubleshooting. I've found it particularly helpful recently. Want to hear more? Absolutely! In terms of code development, you can prompt with natural language to generate and complete code. There are multiple ways to access code assistance. The first option is to use the SQL Generation Tool button. Click the SQL Generation Tool button and type in your natural language prompt in the pop-up window. You can also use natural language prompts. Start a line with a hashtag sign, type natural language prompts directly into the query editor and press enter. You may need to wait a few seconds. code will then be automatically generated. Press tab to accept the generated query. Note that once the query is generated, you can further modify the code. You know what else Gemini can do? Explain code. I asked it about group by and SQL, and it gave me a breakdown of its purpose, how it works in my query, the summary, the result, and even more examples. It was like having a personal SQL tutor. This would be extremely helpful. I'm often hesitant to ask my colleagues for help because they're usually preoccupied, and I don't want them to question my competence. Totally. By the way, how does Gemini handle troubleshooting? Similar to the code development, you can prompt Gemini to review code, optimize for better performance, identify errors, and debug code. Can Gemini help with both SQL and Python in BigQuery? Yes, it can. However, please be patient with Python assistance, as Gemini is still learning.

### [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 117.26-241.98s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=117s
ID: `33a3f17a96bdd241` | Provenance: `whisper_hq`

Awesome. Feels like I can use natural language to get anything. Any tips on how to prompt effectively? Absolutely, Diane. Here are a few best practices for prompting Gemini in BigQuery. First, clarity is key. Choose precision over ambiguity. State your request clearly. For example, instead of prompting, tell me about sales, a more clear prompt is show me a breakdown of total sales by product category for the last quarter. Context matters. Provide any relevant background information to help Gemini understand your request. Instead of using what's the trend, use what's the trend of monthly active users for our mobile app over the past year. Second, ask direct questions. Ask one question at a time. be concise. Avoid overloading Gemini with too much information. Third, give explicit instructions. Explain key terms and algorithms. For example, sales equals the column unit price times the column quantity. Lay out steps and the order. Fourth, refine and iterate. You may need to experiment a lot. Learn from feedback. Got it. All in all, practice makes perfect prompts. True. In this demo, let's see how Gemini can be used in BigQuery to develop, transform, explain, debug, and troubleshoot code. Let's say you are interested in finding orders. Specifically, you want to find the total number of orders for each menu item. Start by creating a new query using the SQL generation tool with this prompt. Find the total number of orders for each menu item. The results include menu item name, price, and size. Click Generate. Review the generated SQL and click Insert. Cool! Your query is added to the query workspace and ready to run. Run the query. Fantastic! You get the results. These results are helpful, but notice the results aren't in any alphabetical order.

### [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 241.98-365.14s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=241s
ID: `69ef0efb6a925077` | Provenance: `whisper_hq`

You can fix that using the Transform feature. Select the query. Click the Gemini button. Select Transform. In the pop-up, enter order the results as menu item ascending click generate review the transformed query and click insert and then run the query awesome your transformed query now alphabetizes the results you can also use gemini to explain queries or parts of a larger query imagine a teammate provides you with a custom query they wrote but you don't fully understand it you then select the query and click the Gemini button. Then you select the explain this query option. Super! Gemini provides a detailed explanation in the chat window and you get a summary at the bottom. You can also use Gemini to debug and troubleshoot your code by selecting the code and using prompts in the chat window. Let's say you're interested in locations and you want to know the total number of locations in each city and then find the top five cities with the highest number of locations. You created this SQL code, but you get an error when you run it. Let's troubleshoot it. Access the Gemini chat panel. Enter the first part of the prompt. Why am I getting this error? Table location must be qualified with a dataset. Use shift enter or shift return on Mac to create a new line for the prompt. Copy and paste the query you want to troubleshoot into this new line and then click send prompt. Excellent. Gemini generates an explanation of the error, suggests a fix, and provides a key takeaway. You use these to troubleshoot and resolve the error. This is just a quick overview of the major features. Feel free to explore more on your own. Impressive. I can't wait to try it out myself. Great. Here's a hands-on lab where you can practice using Gemini and BigQuery for code development. Up for another

### [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 365.14-440.73s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=365s
ID: `9874217fc8801431` | Provenance: `whisper_hq`

challenge? I'm ready. Which prompt would you use to identify best products in Coffee on Wheels? A. Find popular products on the market. B. Find top three products. C. Find top three products by profit, sales minus costs. Or D. Find top three products, worst three trucks, and top three locations? C for sure. A is too broad and against rule number one. B does not explain the meaning of top products, which can be different criteria, such as sales, profits, and customer likes. This is against rule number three, giving explicit instructions. D asks multiple questions in one prompt, which is against rule number two. It also doesn't explain the exact meaning, which is also against rule number three. So C is perfect, accurate, and concise. To ensure, I guess I'll try all of them in the lab to see how Gemini interacts. Good idea. I learned a lot. Thanks, Tate, for sharing. One more question. I'm a visual thinker, so is it possible to sketch the workflow visually? That's precisely what data canvas is for. Let's check it out in the next lesson.

## 05. Develop Code with Gemini in BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1169/labs/608711

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `a5f228ab217bf69f` | Provenance: `extracted_page`

# GSP1258

Origen: https://www.skills.google/paths/16/course_templates/1169/labs/608711

#### Checkpoints

Retrieve Top 3 Highest and Lowest Revenue Menu IDs

Check my progress

/ 25

Join Tables to Retrieve Menu Item Names

Check my progress

/ 25

Format the total revenue column to two decimal places

Check my progress

/ 25

Fix the error and retrieve the top 10 small menu items

Check my progress

/ 25

Retrieve Top 3 Highest and Lowest Revenue Menu IDs

Check my progress

/ 25

Join Tables to Retrieve Menu Item Names

Check my progress

/ 25

Format the total revenue column to two decimal places

Check my progress

/ 25

Fix the error and retrieve the top 10 small menu items

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1258

## Overview

Imagine you are a data analyst and have been with Data Beans for a few months. You have worked on a few successful projects with your teammates and have been assigned your first solo project. You are starting to create more complex queries with little help, but you have been asked to write more complex queries to retrieve deeper insights. Everyone on the team is helpful, but you need to start showing that you are more self-sufficient in your work.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `ddcc629e12587f42` | Provenance: `extracted_page`

You have read that BigQuery SQL code generation, explanation, and transformation may help you to write more complex queries using natural language. And, if you get stuck with writing a new query, you have also learned you could use Gemini to help review and debug your code. It could even help you with suggestions to resolve issues. Using these features will help you to be more independent in your work and, perhaps, even more efficient. However, you are not sure how to get started.

## Objectives

In this lab, you learn how to:

- Generate a SQL query using a natural language prompt.
- Use the code explanation feature of BigQuery.
- Modify SQL code with the transform feature of BigQuery.
- Prompt Gemini to review and debug SQL code in BigQuery.
- Ask Gemini for suggestions to fix a SQL code issue.

Finally, you will have time to reflect on what you have learned in this lab and consider how you could apply the code generation, explanation, transformation, and suggestions with your data, use cases, and workflows by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1258/gsp1258_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `77987a378bd84fbb` | Provenance: `extracted_page`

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

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `06997d7bd5b53496` | Provenance: `extracted_page`

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Review menu and order\_item tables

In this task, you review the menu and order\_item table schemas.

**Important:** If you don't review the schema for these tables, you will not be able to successfully complete other tasks in this lab.

### Review the menu table schema

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
2. Click **DONE** on the Welcome dialog.
3. In the **Classic explorer** panel, expand the  project. You see the `coffee_on_wheels` dataset at the bottom of the list.
4. Expand the **coffee\_on\_wheels** dataset. You see the `menu` table.
5. Click the **menu** table. You see the `menu` schema displayed.
6. Review the details of the schema.
7. Answer this question:

Which fields use FLOAT as datatype?

### Review the order\_item table schema

1. Click the **order\_item** table. You see the `order_item` schema displayed.
2. Review the details of the schema.
3. Answer this question:

Which fields use INTEGER as the data type?

## Task 2. Generate a SQL query using a natural language prompt

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `058384bd7eec4c88` | Provenance: `extracted_page`

In this task, you generate a SQL query using a natural language prompt to find menu IDs and total revenue for the top three and bottom three items in the menu by total revenue.

1. Click to create a new SQL Query. A new tab is displayed in BigQuery Studio.
2. Click to access the SQL generation tool. You see the Generate SQL with Gemini dialog appear. You can enter a natural language prompt in this window to generate a new SQL statement.
3. Enter the prompt below.

Show the menu IDs and total revenue from the order\_item table with the top three highest and top three lowest by total revenue.
4. Click **Generate**. You see Gemini create a SQL statement like the one below.

(
   SELECT
   menu\_id,
   SUM(item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY 1
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   menu\_id,
   SUM(item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item`
   GROUP BY 1
   ORDER BY
   total\_revenue
   LIMIT 3
   );

**Note:** If the generated query results in the error message **Syntax error: Expected end of input but got keyword UNION at [12:1]**, consider adjusting the query syntax or replacing the entire query to match the example provided above.

5. Click **INSERT**. The query you generated is added to the Untitled query tab.

### Explain the query

1. Select the query.
2. Click immediately to the left of the query.
3. Click **Explain this query**.
4. You see the dialog for Gemini open to the right of BigQuery Studio.
5. Click **Start chatting**. You can see an explanation for the query like the one below in the chat window.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `a4c5e4e04efe2e55` | Provenance: `extracted_page`

**Note:** If no explanation appears in the chat window, please click **Explain this query** again after selecting the entire query.

6. Review the explanation. Gemini provides a summary of the response like the following:

In summary, this query helps you identify the most and least popular menu items based on their revenue, providing valuable insights for business decisions.
7. Click **RUN**. The result is six menu items, the top three highest-selling items and the bottom three lowest-selling items.

### Time to reflect

1. Considering your data and use cases for BigQuery, how would you use the code generation feature?
2. Also, how would you use the code explanation feature?

Click **Check my progress** to verify the objective.
Retrieve top three highest and lowest revenue menu IDs.

## Task 3. Transform a query

The query you created in the previous task is helpful, but it is missing some critical information. For example, you don't know the menu item name, and there are extraneous decimal places in the total\_revenue column.

To get the menu item name, you will have to join the menu and order item tables. You can also format the total\_revenue field so that only two decimal places are displayed.

In this task, you use the transform feature of Gemini to write prompts to address these gaps.

### Join the menu and order item tables to get the menu item name

1. Click the to create a new SQL query. A new tab is displayed in BigQuery Studio.
2. Click to access the SQL generation tool. You see the Generate SQL with Gemini dialog. You can enter a natural language prompt in this window to generate a new SQL statement.
3. Enter the prompt below.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `7df9743f18331b75` | Provenance: `extracted_page`

Join the menu table with the order item table, return the menu\_id, the item\_name, and show the top three highest items and bottom three lowest items by total\_revenue.
4. Click **Generate**. You see Gemini create a SQL statement like the one below.

(
   SELECT
   t1.menu\_id,
   t1.item\_name,
   SUM(t2.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   t1.menu\_id,
   t1.item\_name,
   SUM(t2.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue
   LIMIT 3
   );
5. Click **INSERT**. The query you generated is added to the Untitled query tab.

**Note:** Since Gemini responses may vary, If you encounter a syntax error or your query doesn’t match the example, consider adjusting the query syntax or replacing the entire query to match the example provided above.

### Explain the query

1. Select the query.
2. Click immediately to the left of the query.
3. Click **Explain this query**. You see the explanation displayed in the Gemini chat window with a summary like the one below:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `80a0129d5070b18d` | Provenance: `extracted_page`

This query provides a quick and easy way to identify the most popular and least popular items on the coffee shop's menu, which can be valuable for making decisions about inventory, pricing, and menu changes.
4. Review the details of the explanation.
5. Click **RUN**. The result is six menu items, the top three highest-selling items and the bottom three lowest-selling items. However, this time, you not only see the menu\_id and total\_revenue fields, you also see the item name field included between them.
6. Answer these questions:

- Which item has the most revenue?
   - Which item has the least revenue?

Click **Check my progress** to verify the objective.
Join menu and order item tables to retrieve menu item names.

### Transform the query to remove extraneous decimal places

1. Select the query.
2. Click to access the SQL generation tool.
3. Click **Transform**. You see the Transform SQL with Gemini pop-up appear.
4. Enter the following prompt.

Format the total revenue column so that there are only two decimal places. Use the ROUND function to do so.
5. Click **GENERATE**. You see the new query generated.

**Note:** Notice how BigQuery shows the differences in the code: replaced lines are in red-background text and the new line that modifies it based upon your prompt is in green-background text.
6. Click **INSERT**. You see the new query in the Untitled query tab.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `856c07bd779b6f2f` | Provenance: `extracted_page`

(
   SELECT
   t1.menu\_id,
   t1.item\_name,
   ROUND(SUM(t2.item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 3
   )
   UNION ALL
   (
   SELECT
   t1.menu\_id,
   t1.item\_name,
   ROUND(SUM(t2.item\_total), 2) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS t1
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS t2 ON t1.menu\_id = t2.menu\_id
   GROUP BY 1, 2
   ORDER BY
   total\_revenue
   LIMIT 3
   );
7. Click **RUN**. Notice how the result is very similar. However, now the total revenue field only has two decimal places.

**Note:** Since Gemini responses may vary, If you encounter an error or your query doesn’t match the example, consider adjusting the query syntax or replacing the entire query to match the example provided above.

### Time to reflect

1. What is the total revenue generated by Clouds of Coffee Delight?
2. Considering your data and use cases for BigQuery, how would you use the code generation feature?

Click **Check my progress** to verify the objective.
Format the total revenue column to two decimal places.

## Task 4. Code review, debugging, and suggestions

When you use Gemini with BigQuery you also have the ability to review and debug code. When you may have an error, you can use Gemini to suggest changes to improve your code, so there aren't errors.

### Scenario

Your teammate created the following SQL code:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `e649f0a297da2ba8` | Provenance: `extracted_page`

SELECT
oi.menu\_id,
m.item\_name,
SUM(oi.item\_total) AS total\_revenue
FROM
`{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.menu` AS m ON oi.menu\_id = m.menu\_id
WHERE m.item\_size = 'Small'
GROUP BY 1, 2
ORDER BY
total\_revenue DESC
LIMIT 10;

Their goal was to retrieve the top ten small-sized items by total revenue from the `coffee_on_wheels` dataset, including the `menu_id`, `item_name`, and `total_revenue` fields.

However, with this SQL code, your teammate states they get this error:

Not found: Dataset : was not found in location US

And they are unable to resolve the issue.

Your task is to use Gemini and the `coffee_on_wheels` dataset to resolve issues with this SQL code that was generated by your team member.

### Code review

1. Click the to create a new SQL query.
2. Enter the query below.

SELECT
   oi.menu\_id,
   m.item\_name,
   SUM(oi.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;
3. Click **RUN**. You confirm the query fails to run and you get the following error:

Not found: Dataset : was not found in location US

### Debug the code with Gemini and the error

1. Access the Gemini Chat window in BigQuery.
2. In the chat window, enter the following question.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `8a0113ab256ad3ff` | Provenance: `extracted_page`

Why am I getting "Not found: : was not found in location US" when I run this query?
3. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
4. Select the query and copy it.
5. Paste it immediately after the question you asked.
6. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
7. Enter the following sentence:

Please suggest new code to resolve any issues.
8. Click . You get a response from Gemini.
9. Review the suggestions in the response.

Based upon these suggestions, you determine the most likely cause of the issue is the correct dataset name `coffee_on_wheels` is not specified within the INNER JOIN statement for the menu table in the query.

Within the suggestions, a refined query with a potential solution similar to the one below is provided:

SELECT
   oi.menu\_id,
   m.item\_name,
   SUM(oi.item\_total) AS total\_revenue
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;
10. Copy the refined query.
11. Click to open a new untitled query tab.
12. Paste the refined query in the new untitled query tab.
13. Click **RUN**. The result is each of the top 10 small menu items with the item name and the total revenue.

This is very close to what your teammate wanted. However, there is one small missing piece to the refined query. Notice that the total\_revenue field is formatted with extraneous decimal places. You can ask gemini to correct this for you with the steps below.

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `db80342158ccd441` | Provenance: `extracted_page`

### Formatting the total\_revenue field with only two decimal places

1. In the chat window, ask Gemini the following prompt.

I need help refining this query.
2. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
3. Select the query and copy it.
4. Paste it immediately after this first part of the prompt.
5. Press **<SHIFT><ENTER>**, or **<SHIFT><return>** on Mac, to create a new line in the chat window.
6. Add the following text to the end of the prompt.

Can you refactor the code so that we round to only two decimal places displayed with the total\_revenue field in the results?
7. Confirm the prompt now looks something like this:

I need help refining this query. SELECT oi.menu\_id, m.item\_name, SUM(oi.item\_total) AS total\_revenue FROM `.coffee\_on\_wheels.order\_item` AS oi INNER JOIN `.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id WHERE m.item\_size = 'Small' GROUP BY 1, 2 ORDER BY total\_revenue DESC LIMIT 10; Can you refactor the code so that we round to only two decimal places displayed with the total\_revenue field in the results?
8. Click . You see Gemini's response below.

SELECT
   oi.menu\_id,
   m.item\_name,
   ROUND(SUM(oi.item\_total), 2) AS total\_revenue -- Round to 2 decimal places
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.order\_item` AS oi
   INNER JOIN `{{{project\_0.project\_id|set at lab start}}}.coffee\_on\_wheels.menu` AS m ON oi.menu\_id = m.menu\_id
   WHERE m.item\_size = 'Small'
   GROUP BY 1, 2
   ORDER BY
   total\_revenue DESC
   LIMIT 10;

With an explanation like the one below:

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `065139f2f6453e0f` | Provenance: `extracted_page`

To limit the total\_revenue field to two decimal places, you can use the ROUND() function in BigQuery.
ROUND(SUM(oi.item\_total), 2) : This part of the query uses the ROUND() function to round the sum of oi.item\_total to two decimal places. The 2 inside the ROUND() function specifies the number of decimal places to keep.

9. Copy the refactored code.
10. Click to open a new untitled query tab.
11. Paste the refactored query in the new untitled query tab.
12. Click **RUN**. The result is each of the top 10 small menu items with the item name and the total revenue.

You confirm the results are what is desired and send the query back to your teammate. They thank you for your help.

### Time to reflect

1. Answer this question: "What is the name of the item with the 5th most revenue? Also, how much revenue did it generate?
2. Considering your data and use cases, how would you use the code review and suggestion features to fix code you are struggling with?

Click **Check my progress** to verify the objective.
Fix the error and retrieve the top 10 small menu items.

## Congratulations!

You have generated a SQL query with a natural language prompt and used code explanation to understand queries you are unfamiliar with. You have also used Gemini to help you review and debug code. You asked Gemini to help you with suggestions to improve or even fix your code. You are becoming more experienced with using Gemini in BigQuery to author queries with and without code. Now you even have experience troubleshooting queries. You are becoming more confident with BigQuery each day and can use Gemini to supplement your knowledge and skills.

### Next steps / learn more

### [page] GSP1258
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608711
ID: `fea0eb628ed06b86` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated September 03, 2026**

**Lab last tested September 03, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 06. Discover and Visualize Workflow (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1169/video/608712, https://www.youtube.com/watch?v=zIEQeFzlXQo

### [page] Boost Productivity with Gemini in BigQuery - Discover and Visualize Workflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608712
ID: `145f57ce6bf54654` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Discover and Visualize Workflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608712

Previous

Mark as completed
Next

### [video_transcript] Video zIEQeFzlXQo
Source: https://www.youtube.com/watch?v=zIEQeFzlXQo
Time: 0.08-115.14s | https://www.youtube.com/watch?v=zIEQeFzlXQo&t=0s
ID: `abba80c8906019df` | Provenance: `whisper_hq`

Gemini in BigQuery seems powerful in code development and troubleshooting. While this may sound ambitious, as a visual thinker, is it possible to start a data project by sketching the workflow from end to end? That's Data Canvas, a new feature in BigQuery. With Data Canvas, an innovative tool driven by generative AI, users can visualize a workflow from data search to query formulation to insight generation with natural language. Let's walk through the five primary features offered by Data Canvas. Find data. When you have an abundance of data, identifying the most relevant information becomes the first step. With Data Canvas, you can search data with either natural language or keywords, examine tables, schemas, details, and previews, and add them to the canvas as necessary. Generate code. You can then join multiple tables, formulate query code by using natural language prompts, edit, and run the query. Create insights. With simple clicks, you can easily visualize your results with charts and generate comprehensive summaries. Visualize workflow. Each of the above steps can be visualized as part of the workflow on Data Canvas. You can further modify the canvas by adding new nodes, tables, and joins. Conveniently, the mini-map in the top right corner offers a bird's eye view of the entire canvas, aiding navigation when zoomed in. Share and collaborate. Most importantly, you can share the canvas and collaborate with others. You can also export it to a notebook. Furthermore, you can export data to CSV and Sheets, charts to PNG files, and Looker Studio. This is super powerful. In this demo, let's see how Data Canvas can be used to visualize and design queries. Let's say you want to know the total revenue generated by CitySips Roaming

### [video_transcript] Video zIEQeFzlXQo
Source: https://www.youtube.com/watch?v=zIEQeFzlXQo
Time: 115.14-245.77s | https://www.youtube.com/watch?v=zIEQeFzlXQo&t=115s
ID: `52f6bb540ca52a8e` | Provenance: `whisper_hq`

Cafe in 2024 and then want to compare this to other locations in a bar chart. Start by accessing Data Canvas from BigQuery Studio. Then, search for the Coffee on Wheels dataset. Select the location, orders, and order items tables. Click join. You see the tables are visually associated now with each other but not actually joined. You do, however, have a sample prompt to join these tables. Click Send Input. Awesome! A query is created. Review this query that joins these tables and run the query. The resulting table shows orders for all locations with each menu item, item price, and item total. This new table is helpful and you can use the data in the table to get total revenue for the location by using the Query These Results feature. With this feature, you can query the results using natural language prompts or write your own SQL. Enter the prompt, What is the total revenue generated for the CitySips Roaming Cafe location in 2024? Include the location name and the total revenue in the results. Round the total revenue field to two decimal places, and click Send Input. A query is generated, and then you run it. Note that this query is running on the last node's output, not all the raw tables themselves. Fantastic! The total revenue for CitySips in 2024 is displayed with two decimal places in the results. If you wanted to edit the query, you could change the natural language prompt or modify the SQL code itself. What if you want to compare the total revenue of this location to other locations? How can you visualize this? Start by returning to the node for the join tables. Hover over the branch another node option at the bottom of the node results. Click query these results. A new node appears. Good. Now enter the prompt what is the total revenue generated for

### [video_transcript] Video zIEQeFzlXQo
Source: https://www.youtube.com/watch?v=zIEQeFzlXQo
Time: 245.77-359.69s | https://www.youtube.com/watch?v=zIEQeFzlXQo&t=245s
ID: `fca64797108f11a1` | Provenance: `whisper_hq`

all locations in 2024. Include the location name and the total revenue in the results. Round the total revenue field to two decimal places. Click send input. The query is created and you click run. Notice this query is similar to the previous one, but with this one you are not limiting the location name field to CitySips Roaming Cafe, so all locations are included in the results with total revenue. Click visualize and select the create bar chart option. A simple bar chart with total revenue for each location appears. However, the chart has many locations included, so it's hard to do the comparison. You can fix this by transforming the default query with this prompt. Create a vertical bar chart with the total revenue generated for all locations in 2024. Include the location name on the x-axis and the total revenue on the y-axis in the results, starting with the location with the highest revenue. Use a unique bar chart color for City Sips Roaming Cafe location and click send input. Excellent! The result is a comparison of the total revenue for this location with other locations. With this chart, we can clearly infer CitySips is the lowest performing location by total revenue. This is just a quick overview of the major features. Feel free to explore more on your own. Amazing! Can't wait to try it myself! Of course! Here's a hands-on lab where you can practice with the major features of Data Canvas. Perfect! Data Canvas is like a playground for data enthusiasts. It's got so much potential for boosting productivity and I can't wait to explore all the ways of using it. What do you think? Can you imagine any specific use cases where Data Canvas could be especially helpful? I'd love to hear your ideas.

## 07. Use Data Canvas to Visualize and Design Queries (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1169/labs/608713

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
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

### [page] GSP1259
Source: https://www.skills.google/paths/16/course_templates/1169/labs/608713
ID: `c00c1cbd91c04781` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on August 27, 2026**

**Lab last tested on August 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 08. Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1169/video/608714, https://www.youtube.com/watch?v=_o-iphsDx_E

### [page] Boost Productivity with Gemini in BigQuery - Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608714
ID: `a0fc5dc6807bb9e4` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608714

Previous

Mark as completed
Next

### [video_transcript] Video _o-iphsDx_E
Source: https://www.youtube.com/watch?v=_o-iphsDx_E
Time: 0.11-117.01s | https://www.youtube.com/watch?v=_o-iphsDx_E&t=0s
ID: `5e36e75cb22c6805` | Provenance: `whisper_hq`

Wow, quite an exciting journey. Thank you, Tate, for sharing your experience. Anytime. A quick recap of what I've learned. In this course, we focused on three main goals that Gemini and BigQuery enables. Exploring and preparing data, assisting code development, and discovering and visualizing workflow. Each goal can be further divided into tasks and the tools to support them. For example, Insights and Table Explorer are used for data exploration, Gemini for code development and troubleshooting, and Data Canvas for workflow discovery and visualization. As data practitioners, we can leverage natural language to instruct Gemini and BigQuery for various tasks. Thus, prompting Gemini and BigQuery with precise instructions becomes a crucial skill. In this course, we explored prompting principles in BigQuery, emphasizing clarity, directness, explicitness, and iteration. Note that this is only the beginning of using Gemini to enhance productivity in BigQuery. As we speak, new features are in development. For example, using AI to optimize operations. These include recommendations for partitioning and clustering, query performance enhancement, and data process optimization. And don't forget, while the course certainly teaches you the basics of using Gemini and BigQuery, it's only the tip of the iceberg. More AI potentials are waiting for you to discover. It's your turn to incorporate Gemini into your daily work and explore its multifaceted role. Discover its capabilities as an AI assistant, a coding buddy, and a subject matter expert. True. The course is intended to spark your curiosity and inspire you to think creatively about how to leverage this powerful AI assistant in your daily work. Expect to walk away with more questions than answers, in the best possible way.

### [video_transcript] Video _o-iphsDx_E
Source: https://www.youtube.com/watch?v=_o-iphsDx_E
Time: 117.77-138.69s | https://www.youtube.com/watch?v=_o-iphsDx_E&t=117s
ID: `14571d703f7fba7c` | Provenance: `whisper_hq`

We hope you enjoyed this course as much as we do. If you are interested in learning how to incorporate Gemini models to achieve your own Gen AI tasks, please check out our next course on the learning path, Work with Gemini Models in BigQuery. Links are included in the reading list. Thank you. Be sure to check out our other Google Cloud courses for continued learning.

## 09. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1169/quizzes/608715

### [page] Boost Productivity with Gemini in BigQuery - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/quizzes/608715
ID: `92273f0911d78222` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/quizzes/608715

### Quiz

Previous

Next

## 10. Reading (`document`)
Sources: https://www.skills.google/paths/16/course_templates/1169/documents/608716

### [page] Boost Productivity with Gemini in BigQuery - Reading | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/documents/608716
ID: `5f9b9609404e99d3` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Reading | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/documents/608716

Download document

Previous

Next

### [recovered_document] document: 608716
Source: https://www.skills.google/paths/16/course_templates/1169/documents/608716
ID: `d0664d35a030400a` | Provenance: `recovered_local_resource`

## Page 1

Course

reading

list

T-BPGBQ-B

|

Boost

Productivity

with

Gemini

in

BigQuery

v.1.0

●

Gemini

in

BigQuery

overview

●

Set

up

Gemini

in

BigQuery

●

Work

with

Gemini

modes

in

BigQuery

course

on

Google

Skills

and

Coursera

