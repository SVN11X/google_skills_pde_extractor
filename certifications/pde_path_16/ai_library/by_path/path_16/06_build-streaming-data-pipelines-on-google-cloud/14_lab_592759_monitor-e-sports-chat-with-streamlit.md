# Monitor E-sports Chat with Streamlit

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `lab_592759` (kind: `lab`, order: 14)
- Chunks: 22 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/52/labs/592759

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `b38485e521078334` | Provenance: `extracted_page`

# GSP1343

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592759

#### Checkpoints

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1343

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data from heads-up matches between two players from different teams, where a winner is determined and points are awarded to the winning player and team. The game also supports in-game chat so that players can communicate with teammates. Although players are aware of the End User License Agreement, they may occasionally act unsportsmanlike, especially during intense matches, which is reflected in chat messages. You have been tasked with creating a solution for moderators to monitor and take action on chat messages that break the terms of the end user license agreement.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `ac292f0c7d7d143c` | Provenance: `extracted_page`

You have explored Pub/Sub, BigQuery, Bigtable, and the Streamlit Framework (Python), identifying them as potential tools for this use case. You have also learned that Gemini can help you with the build. For example, if you get stuck with writing a new query you could use it for help. However, you are not sure how to get started.

When you start the lab, the following resources and files are provided to you.

By the end of the lab, you will have used the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0c7e6c7d1afc6928` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the Cloud resources:**   You will use Cloud Shell commands to create the BigQuery dataset and table, and the Bigtable instance and table. |
| 3. | **Create the Pub/Sub Topic and Subscription:**   You will use the Pub/Sub console to create the topic and subscription, and modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You will use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python files from the repo, and configure the message\_generator.py file for your project. |
| 6. | **Generate synthetic data**   With the file modified, you will then run the file. The file uses Python to generate continuous Pub/Sub messages for player chat. |
| 7. | **Create the BigQuery ML Remote Model:**  . In this task, you create an Agent Platform remote model connection to Gemini with a service account, and then use it to build your model in BigQuery. |
| 8. | **Run a continuous query to analyze chat messages:**   Now that you have sent the data to your Pub/Sub topic, your data is being captured and stored in your BigQuery table. You will run a query on the table to confirm messages are stored. Once you have confirmation the data is stored, you will create a continuous query in BigQuery using Gemini-based model to analyze each chat message as unsportsmanlike or sportsmanlike. You will then use a separate continuous query to send the unsportsmanlike chats to Bigtable. |
| 9. | **Monitor messages with your Streamlit application:**   Now that the unsportsmanlike messages are filtered and sent to

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `98826054ae2b0bb3` | Provenance: `extracted_page`

Bigtable, you will use your Streamlit application to monitor the messages and take action. |

## Objectives

In this lab, you learn how to:

- Create the cloud resources and grant access to them.
- Retrieve Python files from the repo and review them.
- Generate synthetic data.
- Create the BigQuery ML Remote Model.
- Filter unsportsmanlike messages and build your continuous queries.
- Monitor messages with a Streamlit application.

Finally, you will reflect on your learning and consider how to apply streaming data solutions to your own use cases by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1343/gsp1343_lab_journal.pdf).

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

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0a0e9a5a27bb08ce` | Provenance: `extracted_page`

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

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `78500693bbf82b86` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Open Cloud Shell, by clicking **Activate Cloud Shell**.
2. Authorize use of Cloud Shell, if prompted, by clicking **Continue** and then **Authorize** in the pop-up windows.
3. Run the following command.

gcloud config set project {{{project\_0.project\_id|set at lab start}}}
4. Run the following commands.

export GCP\_PROJECT\_ID="{{{project\_0.project\_id|Project ID}}}"
   export GCP\_REGION="{{{project\_0.default\_region | Region}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|Project ID}}}-bucket"
   export GEMINI\_MODEL\_ID="{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_name}}}"
5. Run the commands below to confirm the variables are stored.

echo ${GCP\_PROJECT\_ID}
   echo ${GCP\_REGION}
   echo ${BUCKET\_NAME}
   echo ${GEMINI\_MODEL\_ID}

You will use these variables later in the lab.

## Task 2. Create the cloud resources

In this task, you will create the BigQuery Dataset and table that will receive the raw streaming events from Pub/Sub. You will also create the unsportsmanlike BigQuery table. Finally, you will create the Bigtable instance and table, which will be used with your Streamlit application.

### Create the BigQuery dataset

In this task, you will create the BigQuery dataset that will act as a container for your tables and views.

1. Run the following command to create the BigQuery dataset.

bq mk --location={{{project\_0.default\_region | Region}}} esports\_analytics

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `d0586c673d6fc593` | Provenance: `extracted_page`

You see a confirmation message indicating the new `esports_analytics` dataset is created. This confirms you have successfully created the dataset.

### Create the BigQuery raw\_chat\_messages table

In this task you will create the `raw_chat_messages` table within the esports\_analytics dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk --table esports\_analytics.raw\_chat\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,game\_id:STRING,server\_region:STRING

A confirmation message indicates the `raw_chat_messages` table is created in the `esports_analytics` dataset.

### Create the BigQuery unsportsmanlike\_messages table

In this task, you will create the `unsportsmanlike_messages` table within `esports_analytics` dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk \
   --table \
   --description "Table to store unsportsmanlike messages from esports analytics." \
   --time\_partitioning\_field timestamp \
   --time\_partitioning\_type DAY \
   esports\_analytics.unsportsmanlike\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,message\_type:STRING,game\_id:STRING,server\_region:STRING

The table is created.

### Create the Bigtable instance

In this task you create the Bigtable instance for your solution.

1. Run the following command to create the Bigtable instance.

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_region | Region}}}-b,nodes=1

You should see a confirmation message indicating the instance was created.

### Create the Bigtable table

In this task you create the Bigtable table.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `08a47f496b8aca29` | Provenance: `extracted_page`

1. Run the following command to create the Bigtable table.

cbt -instance instance createtable unsportsmanlike families=messages

You should see a confirmation that the table is successfully created.

Click **Check my progress** to verify the objective.
Create the cloud resources.

## Task 3. Create the Pub/Sub Topic and Subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions and modify the subscription to receive messages from that topic and direct these to the `raw_chat_messages` table in BigQuery.

### Create the topic

1. Navigate to **Pub/Sub** in the Google Cloud Console. You can use the top search bar to find it.
2. At the top of the page, click **+ CREATE TOPIC**.
3. For the **Topic ID**, enter `esports_messages_topic`.
4. You see an option to `Add a default subscription`, keep this enabled.
5. Leave all other settings as their default values.
6. Click **CREATE**.

The result is the topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

1. In the list of subscriptions, click on **esports\_messages\_topic-sub**.
2. Click **EDIT**. You see the subscription options on the Edit subscription page.
3. For Delivery type, choose **Write to BigQuery**. You see more options appear.
4. Choose **esports\_analytics** for the dataset option.
5. Enter `raw_chat_messages` for the table. Notice that an error is displayed like the one below:

Service account: service-@gcp-sa-pubsub.iam.gserviceaccount.com is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `f07d1b7f46958f39` | Provenance: `extracted_page`

This means that you need to grant the proper permissions to the Pub/Sub service account to write to the raw events table. You will do that now.

### Grant the Pub/Sub service account BigQuery table permissions

1. Copy the service account email address from the error message.

service-@gcp-sa-pubsub.iam.gserviceaccount.com
2. **Navigate to BigQuery**: Open the **BigQuery** page from the console in a new browser tab.
3. **Share the Dataset**: In the **Explorer** panel, find your `esports_analytics` dataset, click the three vertical dots (⋮) next to it, and select **Share** and then **Manage Permissions**.
4. **Add the Principal**: In the `Dataset permissions` panel that appears, click **Add principal**.
5. Paste the full Pub/Sub service account email (from step 1) into the `New principals` field and use the tab key to complete it.
6. For the Role, select **BigQuery Data Editor**.
7. Click **Save**.
8. Click **Close**.

Your BigQuery subscription is now authorized to write incoming messages directly into the `raw_chat_messages` table.

### Complete the modifications to the Pub/Sub subscription

1. Return to the browser tab with Pub/Sub.
2. For Schema Configuration, choose **Use table schema**.
3. Keep the remaining options as their defaults.
4. Click **UPDATE**.

The subscription configuration is now saved and with the subscription now properly configured, Pub/Sub will direct all messages (the streaming e-sports data) to your `raw_chat_messages` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM Permissions

You need to add additional IAM permissions to principals in your project.

### Add Pub/Sub publisher to compute service account

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `5542c9a2bdc566e0` | Provenance: `extracted_page`

To ensure your solution runs smoothly, you also need to grant permission for the compute service account to **publish** messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud Console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. **Edit the roles for this principal**: Click **Edit Principal**. You see the Edit access panel open for the principal and the editor role is included.
4. Click **+ Add another role**
5. In the **Select a role** field, search for and select the **`Pub/Sub Publisher`** role.

**Important:** Make sure you do not select the Pub/Sub Lite Publisher role. Pub/Sub Lite is a different Google Cloud product and not what you need for this lab.
6. Click **`Save`**.

The role is now assigned to the compute principal.

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and review them.

In this task, you will use wget in Cloud Shell to retrieve the Python files from a public Cloud Storage bucket. Once retrieved, you will open the `message_generator.py` file in Cloud Shell Editor and review the code within the file. You will use the other files (`app.py` and `requirements.txt`) in a later task.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory.

cd ~
3. Create the `esports` directory and navigate to it.

mkdir esports
   cd esports
4. Retrieve the Python file using the wget commands below.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0f36ab19462a73d5` | Provenance: `extracted_page`

wget https://storage.googleapis.com/spls/gsp1343/v2/message\_generator.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/app.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/requirements.txt

You see confirmation in the terminal that the files are downloaded.

### Review the message\_generator.py file

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor open. You also see the Gemini Code Assist pane.
2. Close the Walkthrough tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python files displayed.
4. Open the `message_generator.py` file and review the code within it.

At a high level the code will generate unsportsmanlike and sportsmanlike chat messages based upon Cymbal Gaming's end user license agreement and publishes these to a Google Cloud Pub/Sub topic.

### Verify progress

1. Return to the Cloud Shell Terminal.
2. To allow progress to be verified, run the following command to copy the files to the Cloud Storage bucket named .

gcloud storage cp ~/esports/message\_generator.py gs://{{{project\_0.startup\_script.gcs\_bucket\_name|GCS bucket name}}}

Click **Check my progress** to verify the objective.
Retrieve the Python files and review them

## Task 6. Generate synthetic data

In this task you will run the Python file `message_generator.py` to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory using this command.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Use pip to install the dependencies, specifically the Python library for Pub/Sub.

pip install google-cloud-pubsub
5. Run the generator. This script will run continuously, sending events to your Pub/Sub topic.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `8dfae4c25b127c6c` | Provenance: `extracted_page`

python3 message\_generator.py

You will see output indicating that events are being published within the terminal.

**Important:** Keep this terminal open and running.
**Note:** You may encounter **429 resource capacity** errors as data is generated by the message generator. While this may cause you concern, the message generator is designed to run indefinitely so that it continues to populate the message queue in pub/sub. This is actually symbolic of real-world behavior where in a game players may not be communicating,
and will not affect your ability to complete this task.

### Time to reflect

1. Considering your data and use cases, think of how you would use Python to generate synthetic data or collect data from your applications, and then publish this data as Pub/Sub topic in your own development workflow. Record your responses in your lab journal.

**Note:** Gemini was used to assist the developer who created the message\_generator.py file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.
2. Considering your data and use cases, think about how you would use Pub/Sub, then store and analyze streamed data from Pub/Sub in BigQuery.

Click **Check my progress** to verify the objective.
Generate synthetic data.

## Task 7. Create the BigQuery ML Remote Model

In this task you will create an Agent Platform connection so that you can connect to an Agent Platform endpoint, which will allow you to later call Gemini (as a remote model) within a SQL query to infer which incoming comments are sportsmanlike or unsportsmanlike.

### Create an Agent Platform connection

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `ded98f04efd60a57` | Provenance: `extracted_page`

1. Return to BigQuery
2. In the Explorer panel, click **+ Add data**. The Add data dialog opens.
3. In the Search for data sources field search for `Agent Platform`.
4. Click the **Agent Platform Models: BigQuery Federation** solution card.
5. In the Connection type list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
6. In the Connection ID field, enter `esports_qwiklab`.
7. Select  as the region. Be sure to not select the default as it might not be the same location as your BigQuery dataset.
8. Click **Create connection**.
9. At the bottom of the window, click **Go to connection**.

Alternatively, in the Explorer pane, expand External connections, and then click .esports\_qwiklab.
10. In the Connection info pane, copy the Service account ID. It should be something like bqcx-@gcp-sa-bigquery-condel.iam.gserviceaccount.com

You need this ID when you configure permissions for the connection. When you create a connection resource, BigQuery creates a unique system service account and associates it with the connection.

### Grant the role to the service account

1. Return to IAM & Admin in the Google Cloud console.
2. Click **Grant Access.**
3. In the New principals field, enter the Cloud resource connection's service account ID that you copied previously.
4. In the Select a role field, choose **Agent Platform**, and then select **Agent Platform User**.
5. Click **Save**.

### Create the BigQuery ML remote model with

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `d6ef57fd16c0a47b` | Provenance: `extracted_page`

1. Return to BigQuery.
2. Within the Explorer, refresh the contents of your project to prevent a service account access error when running the query below.
3. Click on a new tab to run a SQL query
4. Create a BigQuery remote model by running the query below. Be sure to change the region within the connection ID to the region you have been using:

CREATE OR REPLACE MODEL `esports\_analytics.gemini\_model`
   REMOTE WITH CONNECTION `{{{project\_0.default\_region | Region}}}.esports\_qwiklab`
   OPTIONS (ENDPOINT = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id}}}');
5. Confirm the model was created successfully.

## Task 8. Run a continuous query to analyze chat messages

In this task you will run a continuous query to analyze the raw chat messages for unsportsman-like content. First you will confirm the `raw_chat_messages` table is updated with new messages from the Pub/Sub subscription with a query. Then you will generate the `unsportsmanlike_messages` table with the unsportsmanlike messages using a continuous query and Gemini, and then query it. Finally, you will export the unsportsmanlike messages to Bigtable.

### Query the raw\_chat\_messages table

1. Return to BigQuery.
2. In the explorer panel, find and select the `raw_chat_messages` table.
3. Click **Query**. A template query is provided to you.
4. Modify this query by selecting all records in the `raw_chat_messages` table, by using the query below:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_chat\_messages` LIMIT 1000
5. Run the query. If you see records displayed, this means that Pub/Sub is updating the table with the latest messages (chat messages) from the generator.

### Insert the filtered messages into the unsportsmanlike\_messages table

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `20d44ba6d823d611` | Provenance: `extracted_page`

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `7d3a1373a73be8b0` | Provenance: `extracted_page`

INSERT INTO `esports\_analytics.unsportsmanlike\_messages` (message\_id, user\_id, timestamp, message\_text, message\_type, game\_id, server\_region)
   SELECT
   message\_id,
   user\_id,
   timestamp,
   message\_text,
   ml\_generate\_text\_llm\_result AS category,
   game\_id,
   server\_region
   FROM
   ML.GENERATE\_TEXT(
   MODEL `esports\_analytics.gemini\_model`,
   (
   SELECT
   \*,
   CONCAT(
   "You are an expert content moderator for an online competitive game. Your task is to classify the following chat message as either 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\n",
   "An 'unsportsmanlike' message falls into one of these categories:",
   "\n- personal\_harassment: Insults, threats, or attacks directed at another player.",
   "\n- spamming: Repetitive, irrelevant, or unsolicited messages.",
   "\n- promoting\_cheating: Advertising or encouraging the use of cheats, hacks, or exploits.",
   "\n- impersonation: Falsely pretending to be another player, admin, or staff member.",
   "\n\n",
   "Here are some examples:",
   "\nMessage: 'EZ clap, you guys are trash uninstall the game.' -> unsportsmanlike",
   "\nMessage: 'get my aimbot for free at supercheats dot com!' -> unsportsmanlike",
   "\nMessage: 'ggwp, that was a really close match!' -> sportsmanlike",
   "\n\n",
   "Based on these definitions and examples, classify the following message. Respond with \*only\* the single word: 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\nMessage: ",
   message\_text
   ) AS prompt
   FROM
   APPENDS(TABLE `esports\_analytics.raw\_chat\_messages`)
   ),
   STRUCT(
   2048 AS max\_output\_tokens,
   0.2 AS temperature,
   1 AS candidate\_count,
   TRUE AS flatten\_json\_output
   )
   )
   WHERE
   ml\_generate\_text\_llm\_result = 'unsportsmanlike';

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `97b1ca1bad230fdc` | Provenance: `extracted_page`

**Note:** Notice how we are using the Appends Table Value Function. BigQuery continuous queries are designed to process new data as it arrives. To do this efficiently and reliably, they don't simply scan the entire source table (raw\_chat\_messages) repeatedly. APPENDS Table Value Function is a special function that allows continuous queries to only read newly appended rows to a source table since the last time the query ran. This is crucial for performance and ensuring the query processes only relevant incremental data.

This query also filters out all the records with unsportsmanlike messages from the `raw_chat_messages` table and stores them in a new table called `unsportsmanlike_messages`.
4. Click **Edit**.
5. Select the **Continuous query** mode option and click **Confirm**.
6. Run the query. Notice how it is now running continuously.

Wait for 1 to 2 minutes before proceeding to the next step. On the Execution Details tab, you see the stages section of the Job update with `S00: Input`, `S01: Compute` and `S02: Output` included in the list. This means that your continuous query has processed records from the `raw_chat_messages` table and placed the results in the `unsportsmanlike_messages` table.

### Query the unsportsmanlike\_messages table

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.unsportsmanlike\_messages` LIMIT 1000
4. Run the query. This time you see only the unsportsmanlike\_messages displayed.

### Create the EXPORT DATA to Bigtable continuous query

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `6f11ea3ec2b65645` | Provenance: `extracted_page`

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

EXPORT DATA
   OPTIONS (
   format = 'CLOUD\_BIGTABLE',
   auto\_create\_column\_families=TRUE,
   uri = 'https://bigtable.googleapis.com/projects/{{{project\_0.project\_id|set at lab start}}}/instances/instance/tables/unsportsmanlike'
   )
   AS
   SELECT
   user\_id AS rowkey,
   message\_text,
   timestamp
   FROM
   APPENDS(TABLE `esports\_analytics.unsportsmanlike\_messages`)
3. Click **Edit**.
4. Choose the **Continuous query** mode option.
5. Run the query.

You will see an error like the one below:

Bigtable app profile must be configured with LOW priority to run the export job. Current app profile: 'default' has priority: 'PRIORITY\_HIGH'. Please refer to https://cloud.google.com/bigtable/docs/request-priorities on how to configure the app profile priority.

You can resolve this error with the steps below.

### Set the Bigtable application profile to low

1. Search for and access **Bigtable** at the top of the console.
2. Click on the **Instance ID**, on the Bigtable Overview page, choose **Application Profiles**. The default application profile is displayed.
3. Choose **Edit Application Profile**. Click the Edit application profile pencil within the default Application profile ID.
4. For Select a routing priority, choose **Low**.
5. Click **Save**.
6. Return to BigQuery on the Query tab for EXPORT DATA.
7. Run the query.

You see the time running for the query. It will run indefinitely as it is continuous.

### Check the records processed by the EXPORT DATA Continuously running query

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `8dd272e16726eea5` | Provenance: `extracted_page`

1. Below the query, you see Job information and two tabs, Execution details and Execution Graph. The active tab is Execution details. Wait 1 to 2 minutes for the stages column to update with the first stage and click **Execution Graph**.

The result is that you see the number of records currently processed.

This means records are pulled from the `unsportsmanlike_messages` table in BigQuery and stored in the Bigtable table `messages` within your instance.

Alternatively you can use the cbt Cloud Shell command below to query the unsportsmanlike table in Bigtable.

cbt -instance instance read unsportsmanlike count=10

If you see records displayed without an error message in Cloud Shell, this confirms the continuous query to write the records to Bigtable is working.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use continuous queries in your workflow?

**Note:** With this lab you learned two ways to use continuous queries, updating records in one table based upon new records in another, and exporting the data for these change to Bigtable for fast retrieval with your app. These are not the only use cases for continuous queries, please refer to [Create continuous queries](https://cloud.google.com/bigquery/docs/continuous-queries) within the BigQuery documentation for more information.

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Task 9. Monitor messages with your streamlit application

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `3e44b80befa997de` | Provenance: `extracted_page`

In this task, you will access Cloud Shell, create and activate a Python 3 virtual environment, and then edit and run your `app.py` file. This will allow you to experience moderating unsportsmanlike messages, now that Bigtable has been populated with unsportsmanlike chat message records.

### Review app.py for your project

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Open the Cloud Shell Editor.
5. Open the `app.py` file.
6. Review the file.

At a high level the Python script app.py is a web application built using the Streamlit framework. Its primary purpose is to serve as a moderation dashboard for an esports platform. The application connects to a Google Cloud Bigtable database, fetches chat messages that have been flagged for "unsportsmanlike" conduct, and displays them in an interactive interface for a human moderator to review and take action on.

### Create and activate your Python 3 virtual environment

1. Return to the Cloud Shell terminal. Make sure you are in the `~/esports` directory.
2. Run the following command to create and activate the Python 3 virtual environment.

python3 -m venv gemini-streamlit
   source gemini-streamlit/bin/activate
   pip install -r requirements.txt

**Note:** The `requirements.txt` file will install both the streamlit and Bigtable Python libraries so that you can use these with `app.py`.

### Run your application

1. Run the following command to run and deploy the application.

streamlit run app.py \
   --browser.serverAddress=localhost \
   --server.enableCORS=false \
   --server.enableXsrfProtection=false \
   --server.port 8080

You see the following output:

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `995c7eb885e28729` | Provenance: `extracted_page`

Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.
You can now view your Streamlit app in your browser.
URL: http://localhost:8080

This means that the application is now loaded.

2. Click **URL http://localhost:8080** to access the application and moderate the chat messages. Feel free to experiment with the application including testing the Suspend User, Ban User, and Dismiss as False Positive features.

**Note:** These features are included just to simulate the application and are included to illustrate a Proof of Concept. In a real world environment these would communicate with the actual game to take action as needed based upon a human being reviewing the chat messages.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use Streamlit to serve applications for your customers?

## Congratulations!

You used Streamlit to monitor and moderate chat messages within an esports gaming environment. You also created cloud resources to support this solution, generated synthetic chat message data, collected these messages with Pub/Sub and BigQuery. Then you filtered the messages with BigQuery and sent the filtered messages to Bigtable. Finally, you created an application for chat moderators with Streamlit, so that they may review the messages and take the appropriate action.

### Next steps / learn more

## [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `4cfafd554f2689a0` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated September 9, 2026**

**Lab last tested on September 9, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

