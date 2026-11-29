# Datastream: PostgreSQL Replication to BigQuery

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `lab_650786` (kind: `lab`, order: 18)
- Chunks: 9 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650786

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `48794ba61215e2c1` | Provenance: `extracted_page`

# GSP1052

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650786

#### Checkpoints

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1052

## Overview

In today's competitive environment, organizations need to quickly and easily make decisions based on real-time data. [Datastream for BigQuery](https://cloud.google.com/datastream-for-bigquery) features seamless replication from operational database sources such as AlloyDB, MySQL, PostgreSQL, and Oracle, directly into BigQuery, Google Cloud's serverless data warehouse. With a serverless, auto-scaling architecture, Datastream allows you to easily set up an ELT (Extract, Load, Transform) pipeline for low-latency data replication enabling real-time insights.

In this hands-on lab you'll deploy Cloud SQL for PostgreSQL database and import a sample data set using the `gcloud` command line. In the UI you will create and start a Datastream stream and replicate data into BigQuery.

Although you can easily copy and paste commands from the lab to the appropriate place, students should type the commands themselves to reinforce their understanding of the core concepts

#### What you'll do

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `20c0a6ba17969f69` | Provenance: `extracted_page`

- Prepare a Cloud SQL for PostgreSQL instance using the Google Cloud Console
- Import data into the Cloud SQL instance
- Create a Datastream connection profile for the PostgreSQL database
- Create a Datastream connection profile for the BigQuery destination
- Create a Datastream stream and start replication
- Validate that the existing data and changes are replicated correctly into BigQuery

### Prerequisites

- Familiarity with standard Linux environments
- Familiarity with change data capture (CDC) concepts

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

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `0a8b6413a283bc72` | Provenance: `extracted_page`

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

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `7320ccfe3b6ac239` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources.

1. Click **Activate Cloud Shell** at the top of the Google Cloud console.
2. Click through the following windows:

- Continue through the Cloud Shell information window.
   - Authorize Cloud Shell to use your credentials to make Google Cloud API calls.

When you are connected, you are already authenticated, and the project is set to your **Project\_ID**, . The output contains a line that declares the **Project\_ID** for this session:

Your Cloud Platform project in this session is set to {{{project\_0.project\_id | "PROJECT\_ID"}}}

`gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

3. (Optional) You can list the active account name with this command:

gcloud auth list

4. Click **Authorize**.

**Output:**

ACTIVE: \*
ACCOUNT: {{{user\_0.username | "ACCOUNT"}}}
To set the active account, run:
$ gcloud config set account `ACCOUNT`

5. (Optional) You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project = {{{project\_0.project\_id | "PROJECT\_ID"}}}

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a database for replication

In this section you will prepare a Cloud SQL for PostgreSQL database for Datastream replication.

### Create the Cloud SQL database

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `689d163f5d9722eb` | Provenance: `extracted_page`

1. Run the following command to enable the Cloud SQL API:

gcloud services enable sqladmin.googleapis.com

2. Run the following command to create a Cloud SQL for PostgreSQL database instance:

POSTGRES\_INSTANCE=postgres-db
DATASTREAM\_IPS={{{project\_0.startup\_script.ip\_Address | IP\_ADDRESS}}}
gcloud sql instances create ${POSTGRES\_INSTANCE} \
--database-version={{{project\_0.startup\_script.postgres\_id\_long | POSTGRES\_14}}} \
--cpu=2 --memory=10GB \
--authorized-networks=${DATASTREAM\_IPS} \
--region={{{project\_0.default\_region|REGION}}} \
--root-password pwd \
--database-flags=cloudsql.logical\_decoding=on
**Note:** This command creates the database in . For other regions, be sure to replace the **`DATASTREAM_IPS`** with the right  [Datastream Public IPs](https://cloud.google.com/datastream/docs/ip-allowlists-and-regions) for your region.
**Note:** Once the database instance is created, make a note of the **instance's public IP** - you'll need this later when creating Datastream's connection profile.

Click **Check my progress** to verify the objective.

Create a database for replication

### Populate the database with sample data

Connect to the PostgreSQL database by running the following command in Cloud Shell.

gcloud sql connect postgres-db --user=postgres

When prompted for the password, enter `pwd`.

Once connected to the database, run the following SQL command to create a sample schema and table:

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `fe51002cb57e7a5c` | Provenance: `extracted_page`

CREATE SCHEMA IF NOT EXISTS test;
CREATE TABLE IF NOT EXISTS test.example\_table (
id SERIAL PRIMARY KEY,
text\_col VARCHAR(50),
int\_col INT,
date\_col TIMESTAMP
);
ALTER TABLE test.example\_table REPLICA IDENTITY DEFAULT;
INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('hello', 0, '2020-01-01 00:00:00'),
('goodbye', 1, NULL),
('name', -987, NOW()),
('other', 2786, '2021-01-01 00:00:00');

### Configure the database for replication

- Run the following SQL command to create a publication and a replication slot:

CREATE PUBLICATION test\_publication FOR ALL TABLES;
ALTER USER POSTGRES WITH REPLICATION;
SELECT PG\_CREATE\_LOGICAL\_REPLICATION\_SLOT('test\_replication', 'pgoutput');

## Task 2. Create the Datastream resources and start replication

Now that the database is ready, create the Datastream connection profiles and stream to begin replication.

1. From the **Navigation menu**, click on **View All Products** under **Analytics** select **Datastream**
2. Click **Enable** to enable the Datastream API.

### **Create connection profiles**

Create two connection profiles, one for the PostgreSQL source, and another for the BigQuery destination.

#### PostgreSQL connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.
2. Select the **PostgreSQL** connection profile type.

3. For connection profile name type `postgres-cp`.
4. Enter the database connection details:

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `89a97fd890d07656` | Provenance: `extracted_page`

- Region:
   - The IP and port of the Cloud SQL instance created earlier (Task 1)
     - To find the IP address of your Cloud SQL instance:
       - From the Navigation menu, click on Cloud SQL.
       - On the Cloud SQL page, locate your PostgreSQL instance named postgres-db.
       - Copy the public IP address of the instance.
   - Username: `postgres`
   - For password select **Enter password manually** and type `pwd`
   - Database: `postgres`
5. Click **Continue**.
6. For **Encryption type**, select **None**.
7. Select the **IP allowlisting** connectivity method, and click **Continue**.
8. Click **RUN TEST** to make sure that Datastream can reach the database.
9. Click **Create**.

#### BigQuery connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.

2. Select the **BigQuery** connection profile type.

3. For connection profile name type `bigquery-cp`.
4. Region
5. Click **Create**.

### **Create stream**

Create the stream which connects the connection profiles created above and defines the configuration for the data to stream from source to destination.

- In the Cloud console, navigate to the **Streams** tab and click **Create stream**.

#### Define the stream details

1. For connection stream name type `test-stream`.
2. Region
3. Select **PostgreSQL** as the source type
4. Select **BigQuery** as destination type
5. Click **Continue**.

#### Define and test the source

1. Select the **postgres-cp** connection profile created in the previous step.
2. [Optional] Test connectivity by clicking **Run Test**
3. Click **Continue**.

#### Configure the source

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `8bce214159f50bf5` | Provenance: `extracted_page`

1. Specify the replication slot name as `test_replication`.
2. Specify the publication name as `test_publication`.
3. Select the **test** schema for replication.
4. Click **Continue**.

#### Define the destination

- Select the **bigquery-cp** connection profile created in the previous step, then click **Continue**.

#### Configure the destination

1. Choose Region and select  as the BigQuery dataset location.
2. Set the staleness limit to **0 seconds**.
3. Click **Continue**.

#### Review and create the stream

- Finally, validate the stream details by clicking **Run Validation**. Once validation completes successfully, click **Create & Start** then confirm **Create & Start**.

Wait approximately 1-2 minutes until the stream status is shown as running.

Click **Check my progress** to verify the objective.

Create the Datastream resources

## Task 3. View the data in BigQuery

Now that the stream is running, see the data replicating into the BigQuery dataset.

1. In the Google Cloud console, from the **Navigation menu** go to **BigQuery**.

For the pop-up click **Done**.

2. In the BigQuery Studio explorer, expand the project node to see the list of datasets.
3. Expand the **test** dataset node.
4. Click on the **example\_table** table.
5. Click on the **Preview** tab to see the data in BigQuery.

**Note**: The data might take few minutes to appear in **Preview** section.

6. If you see the message "There is no data to display" on the preview tab, you can verify the data using the following command.

SELECT \* FROM test.example\_table ORDER BY id;

## Task 4. Check that changes in the source are replicated to BigQuery

1. Run the following command in Cloud Shell to connect to the Cloud SQL database (the password is `pwd`):

gcloud sql connect postgres-db --user=postgres

## [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `c3104f9ce19b5eba` | Provenance: `extracted_page`

2. Run the following SQL commands to make some changes to the data:

INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('abc', 0, '2022-10-01 00:00:00'),
('def', 1, NULL),
('ghi', -987, NOW());
UPDATE test.example\_table SET int\_col=int\_col\*2;
DELETE FROM test.example\_table WHERE text\_col = 'abc';

3. Open the BigQuery SQL workspace and run the following query to see the changes in BigQuery:

SELECT \* FROM test.example\_table ORDER BY id;

## Congratulations!

Datastream is an important tool in your data integration and analytics toolkit! You have learned the basics of replication from PostgreSQL to BigQuery with Datastream.

**Manual Last Updated August 3, 2026**

**Lab Last Tested August 3, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

