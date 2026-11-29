# Stream E-sports Data with Pub/Sub and BigQuery

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `lab_592756` (kind: `lab`, order: 11)
- Chunks: 14 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/52/labs/592756

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `aca17ea59974f40c` | Provenance: `extracted_page`

# GSP1342

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592756

#### Checkpoints

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1342

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data based upon heads-up games between two players from different teams. For example, two players will compete in one event. A winner is determined, and then points are awarded to the winning player and team. You have been tasked with building a solution to handle this streamed data using Pub/Sub and then store the results in tables in BigQuery. From these tables, you have been tasked with creating the leaderboard views in BigQuery which serve as the backend data structure for the dashboards.

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `acda9cbed35c4c3d` | Provenance: `extracted_page`

You have read that BigQuery can directly connect to a Pub/Sub subscription and could be used for this type of use case. You have also learned that Gemini can help you along the way, for example, if you get stuck with writing a new query you could use it for help. It could even help you with suggestions to resolve issues. Using these features will help you to be more independent in your work and, perhaps, even more efficient. However, you are not sure how to get started.

When you start the lab, the environment doesn't have any resources prebuilt for you.

By the end of the lab, you use the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `a7e1186bc08fb622` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the BigQuery resources:**   You use Cloud Shell and the BigQuery console to create the BigQuery dataset and table. |
| 3. | **Create the Pub/Sub topic and subscription:**   You use the Pub/Sub console to create the topic and subscription, and then modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python file from the repository and configure it for your project. |
| 6. | **Generate synthetic data:**   With the Python file configured for your project, you run the `esports-simulation.py` file, which uses Python to generate continuous Pub/Sub messages for game events. |
| 7. | **Verify the results in BigQuery:**   Now that you have sent the data to your Pub/Sub topic, your data is captured and stored in your BigQuery table. You run queries on the table and use views to analyze the results of the games. |

## Objectives

In this lab, you learn how to perform the following tasks:

- Create the cloud resources and grant access to them.
- Retrieve the Python file from the repository and modify it for your project.
- Generate synthetic data.
- Verify the player and team results in BigQuery.

Finally, you reflect on what you have learned in this lab and consider how you can address your own use cases with streaming data by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1342/gsp1342_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `5cd86946fd4337be` | Provenance: `extracted_page`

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

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `9901f93f8e62638a` | Provenance: `extracted_page`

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

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Click **Activate Cloud Shell** to open Cloud Shell.
2. If prompted to authorize Cloud Shell, click **Continue**, and then click **Authorize**.
3. Run the following commands to set your project ID and bucket name environment variables:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
4. Run the following commands to confirm that the variables are stored:

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `cd769cf9ade90de0` | Provenance: `extracted_page`

echo ${PROJECT\_ID}
   echo ${BUCKET\_NAME}

You use these variables later in the lab.

## Task 2. Create the BigQuery resources

In this task, you create the dataset and BigQuery table that receive the raw streaming events from Pub/Sub.

### Create the BigQuery dataset

In this subtask, you create the BigQuery dataset that acts as a container for your tables and views.

1. At the top of the Google Cloud console, use the search bar to find and navigate to **BigQuery**. The Welcome dialog appears.
2. Click **Done**.
3. In the **Data Explorer** pane, find and click your project ID ().
4. Click **View actions** (⋮) next to your project ID to open the options menu, and then select **Create dataset**.
5. In the **Create dataset** pane, configure the following settings:

- For **Dataset ID**, enter **esports\_analytics**.
   - For **Data location**, select **US (multiple regions in United States)** from the drop-down menu.
6. Leave the remaining settings as their defaults, and then click **Create dataset**. You see the new `esports_analytics` dataset appear under your project ID in the **Data Explorer** pane, which confirms that you have created the dataset.

### Create the BigQuery table

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click **View actions** (⋮) next to the dataset name, and then select **Create table**.
3. Configure the table with the following settings:

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `bfc8e3f762261a37` | Provenance: `extracted_page`

- For **Table**, enter **raw\_events**.
   - Under **Schema**, click **Edit as text** and enter the following JSON array:
   [
   {"name": "event\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "match\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "game\_name", "type": "STRING", "mode": "NULLABLE"},
   {"name": "event\_type", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_player\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_team\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "timestamp", "type": "TIMESTAMP", "mode": "NULLABLE"}
   ]
4. Click **Create table**.

The `raw_events` table is created in your `esports_analytics` dataset.

Click **Check my progress** to verify the objective.
Create the BigQuery resources.

## Task 3. Create the Pub/Sub topic and subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions, and modify the subscription to direct messages from that topic to the `raw_events` table in BigQuery.

### Create the topic

1. In the Google Cloud console, use the top search bar to navigate to **Pub/Sub**.
2. Click **+ Create topic**.
3. For **Topic ID**, enter **esports\_events\_topic**.
4. Leave **Add a default subscription** selected.
5. Leave the remaining settings as their defaults.
6. Click **Create**.

The topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `1b735e79be6b0511` | Provenance: `extracted_page`

1. In the list of subscriptions, click **esports\_events\_topic-sub**.
2. Click **Edit**. You see the subscription options on the Edit subscription page.
3. For **Delivery type**, select **Write to BigQuery**.
4. For **Dataset**, select **esports\_analytics**.
5. For **Table**, enter **raw\_events**. Notice that an error message is displayed:

The Pub/Sub service agent is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.
6. To grant the required permissions to the Pub/Sub service agent to write to the `raw_events` table, click **Grant permissions**.
7. For **Schema configuration**, select **Use table schema**.
8. Leave the remaining settings as their defaults.
9. Click **Update**.

The subscription configuration is saved, and Pub/Sub directs all streaming e-sports messages to your `raw_events` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM permissions

To ensure that your solution runs smoothly, you also grant permission for the compute service account to publish messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. Click **Edit principal** for this service account. You see the Edit access pane open for the principal.
4. Click **+ Add another role**.
5. For **Select a role**, search for and select the **Pub/Sub Publisher** role.
6. Click **Save**.

The role is now assigned to the compute principal.

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `2edced5c42bc62af` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and configure them

In this task, you use `wget` in Cloud Shell to retrieve the Python file from a public Cloud Storage bucket. After retrieving the file, you open it in the Cloud Shell Editor and use the Code Assist feature of Gemini to explain how the file works. Finally, you use the Cloud Shell Editor to configure the file with details for your project.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory:

cd ~
3. Create the `esports` directory and navigate to it:

mkdir esports
   cd esports
4. Retrieve the Python file using the following `wget` command:

wget https://storage.googleapis.com/spls/gsp1342/esports-simulation.py

You see confirmation in the terminal that the file is downloaded.

### Use Code Assist to explain what the Python file does

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor and the Gemini Code Assist pane open.
2. Close the **Walkthrough** tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python file displayed.
4. Open the `esports-simulation.py` file.
5. In the **Gemini Code Assist** pane, in the **Ask Gemini** prompt field at the bottom, enter the following prompt:

Review the code in the file esports-simulation.py. Explain what this code does.

You see that Code Assist explains what the code does in detail. At a high level, the code simulates an e-sports match of events and publishes these events to a Google Cloud Pub/Sub topic.

You might see that Code Assist makes suggestions for improvement. **Do not accept the suggestions.**

### Time to reflect

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `ad3e24b5f08aab99` | Provenance: `extracted_page`

1. Considering your data and use cases, think of how you would use Python to generate
   synthetic data or collect data from your applications, and then publish this data to a
   Pub/Sub topic in your own development workflow.

**Note:** Gemini was used to assist the developer who created the `esports-simulation.py` file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.

2. Considering your data and use cases, think about how you would use Pub/Sub, and then store and analyze streamed data from Pub/Sub in BigQuery.

### Configure the file for your project

1. Around line 10, set the `PROJECT_ID` variable to your project ID by replacing the line with the following code:

PROJECT\_ID = "{{{project\_0.project\_id|set at lab start}}}"
   **Note:** If you do not modify the file for your project, you encounter errors at runtime in Cloud Shell when you run the script in the next task.
2. Save the file.

## Task 6. Generate synthetic data

In this task, you run the Python script to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to the Cloud Shell terminal.
2. Run the following command to confirm that you are in the home directory:

cd ~
3. Navigate to the `esports` directory:

cd esports
4. Use `pip` to install the Python library for Pub/Sub:

pip install google-cloud-pubsub
5. Run the simulator script, which runs continuously and sends events to your Pub/Sub topic:

python3 esports-simulation.py

You see output in the terminal indicating that events are being published.

**Important:** Keep this terminal open and running.

## Task 7. Verify the results in BigQuery

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `8bfa9d2a95318c0f` | Provenance: `extracted_page`

In this task, you confirm that the `raw_events` table is updated with new messages from the Pub/Sub subscription. First, you query the `raw_events` table. Next, you create two views and query them to display the player and team leaderboards. Finally, you reflect on how Looker can be used to enhance the leaderboard visualizations.

### Query the raw\_events table

1. Return to BigQuery.
2. In the **Data Explorer** pane, find and select the **raw\_events** table.
3. Click **Query**. A template query is provided to you.
4. Modify this query to select all records in the `raw_events` table by using the following query:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events` LIMIT 1000
5. Click **Run** to run the query. If you see records displayed, Pub/Sub is updating the table with the latest e-sports game data from the simulation.

### Create the views in BigQuery

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click the **+** icon to create a new SQL query.
3. In the query editor, enter and run the following query:

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `9993b9eafa823e07` | Provenance: `extracted_page`

-- Query 1: Create the Player Leaderboard View
   -- This view calculates player scores from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.player\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) DESC) as rank,
   winner\_player\_id AS player\_id,
   SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) AS total\_score,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_player\_id IS NOT NULL
   AND (event\_type = 'player\_elimination' OR event\_type = 'match\_end')
   GROUP BY
   winner\_player\_id;
   -- Query 2: Create the Team Leaderboard View
   -- This view calculates team wins from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.team\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY COUNT(\*) DESC) as rank,
   winner\_team\_id AS team\_id,
   COUNT(\*) AS total\_wins,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_team\_id IS NOT NULL
   AND event\_type = 'match\_end'
   GROUP BY
   winner\_team\_id;

**Note:** The preceding queries are already templated for your project. If you run this in your own project, replace  with your actual project ID.

This query creates two views: one for the player leaderboard and the other for the team leaderboard. It finds the most recent scores for each player and team, and ranks them accordingly.

### Run a query to display the player leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `097ee06d841163b7` | Provenance: `extracted_page`

SELECT \* FROM `esports\_analytics.player\_leaderboard\_live` ORDER BY rank;

The player leaderboard is displayed with the players ranked in order from first to twelfth place based on total wins.

### Run a query to display the team leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

SELECT \* FROM `esports\_analytics.team\_leaderboard\_live` ORDER BY rank;

The teams are ranked in order from first to fourth place based on total wins.

### Time to reflect

Consider the results you found in BigQuery. This lab only used leaderboards based
upon SQL queries in BigQuery. Think about how you could build a dashboard for these
leaderboards in Looker and answer the following questions using your lab journal:

1. What would the dashboard look like?
2. Which existing BigQuery queries would you leverage?
3. Who would need access to the dashboard?
4. Do you need to modify the queries in any way to keep the Looker dashboard up
   to date?

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Congratulations!

You used a Python script to simulate game data. You also used Cloud Assist to help you explain the code in these scripts. Finally, you have generated Google Cloud resources to support your esports streaming data, including a Pub/Sub topic and subscription, a BigQuery dataset, tables, and views, to stream this data and generate reports on which players and teams are in the lead. You are becoming more confident with Google Cloud each day and can use Gemini to supplement your knowledge and skills with data engineering workflows.

### Next steps / learn more

## [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `0ee361344c542f6c` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on November 03, 2026**

**Lab Last Tested on November 03, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

