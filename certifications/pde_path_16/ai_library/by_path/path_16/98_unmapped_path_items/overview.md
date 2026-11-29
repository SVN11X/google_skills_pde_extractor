# Overview

- Module: Unmapped Path Items (`unmapped_path_items`)
- Submodule: `overview` (kind: `page`, order: 99)
- Chunks: 323 | Kinds: page
- Sources: https://www.skills.google/course_sessions/46967410/labs/650821, https://www.skills.google/paths/16/course_sessions/46967410/labs/650778, https://www.skills.google/paths/16/course_sessions/46967410/labs/650801, https://www.skills.google/paths/16/course_sessions/46967410/labs/650808, https://www.skills.google/paths/16/course_sessions/46967410/labs/650812

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `8588aa22c7e42d3a` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/course_sessions/46967410/labs/650821

#### Checkpoints

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A Cloud Run function is a piece of code that runs in response to an event, such as an HTTP request, a message from a messaging service, or a file upload. Cloud events are *things* that happen in your cloud environment. These might be things like changes to data in a database, files added to a storage system, or a new virtual machine instance being created.

Since Cloud Run functions are event-driven, they only run when something happens. This makes them a good choice for tasks that need to be done quickly or that don't need to be running all the time.

This hands-on lab shows you how to create, deploy, and test a Cloud Run function which will load a BigQuery table using the Google Cloud SDK.

### What you'll do

- Create a Cloud Run function
- Deploy and test the Cloud Run function
- View data in BigQuery and Cloud Run function logs

## Setup and Requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `1a7a41c1750f6137` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `83ca36dbcb55ec86` | Provenance: `extracted_page`

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

**Note:** If you encounter a **"Regional Access Boundary HTTP request failed"** error message, you can safely ignore it and continue with the lab. This message is expected in this context and does not affect the successful completion of the lab.

## Task 1. Enable APIs

In this task, you enable the relevant APIs before you create the Cloud Run functions.

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `5c397990eb291914` | Provenance: `extracted_page`

1. In Cloud Shell, run the following command to set your Project ID variable:

export PROJECT\_ID=$(gcloud config get-value project)

2. Run the following commands to set the Region variable:

export REGION={{{project\_0.default\_region | "REGION"}}}
gcloud config set compute/region $REGION

3. Run the following commands to set the configuration variables:

gcloud config set run/region $REGION
gcloud config set run/platform managed
gcloud config set eventarc/location $REGION

4. Run the following commands to enable all necessary services:

gcloud services enable \
artifactregistry.googleapis.com \
cloudfunctions.googleapis.com \
cloudbuild.googleapis.com \
eventarc.googleapis.com \
run.googleapis.com \
logging.googleapis.com \
pubsub.googleapis.com
**Note:** For Eventarc, It may take a few minutes before all of the permissions are propagated to the service agent

## Task 2. Set required permissions

In this task, you grant the default Compute Engine service account the ability to receive Eventarc events, and the Cloud Storage service agent the permission to publish messages to Pub/Sub topics, enabling event-driven workflows and storage-triggered actions.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')

2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
--role="roles/eventarc.eventReceiver"

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `2d460cc9e6295c64` | Provenance: `extracted_page`

3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
--role='roles/pubsub.publisher'

## Task 3. Create the function

In this task, you create a simple function named **loadBigQueryFromAvro**. This function reads an Avro file that is uploaded to Cloud Storage and then creates and loads a table in BigQuery.

1. In Cloud Shell, run the following command to create and open a file named `index.js`:

nano index.js

2. Copy the following code for the Cloud Function into the `index.js` file:

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `21c6cda0377e351c` | Provenance: `extracted_page`

/\*\*
\* index.js Cloud Function - Avro on GCS to BQ
\*/
const {Storage} = require('@google-cloud/storage');
const {BigQuery} = require('@google-cloud/bigquery');
const storage = new Storage();
const bigquery = new BigQuery();
exports.loadBigQueryFromAvro = async (event, context) => {
try {
// Check for valid event data and extract bucket name
if (!event || !event.bucket) {
throw new Error('Invalid event data. Missing bucket information.');
}
const bucketName = event.bucket;
const fileName = event.name;
// BigQuery configuration
const datasetId = 'loadavro';
const tableId = fileName.replace('.avro', '');
const options = {
sourceFormat: 'AVRO',
autodetect: true,
createDisposition: 'CREATE\_IF\_NEEDED',
writeDisposition: 'WRITE\_TRUNCATE',
};
// Load job configuration
const loadJob = bigquery
.dataset(datasetId)
.table(tableId)
.load(storage.bucket(bucketName).file(fileName), options);
await loadJob;
console.log(`Job ${loadJob.id} completed. Created table ${tableId}.`);
} catch (error) {
console.error('Error loading data into BigQuery:', error);
throw error;
}
};

3. In nano press **(Ctrl+x)** , and then press **(Y)**, and then press **Enter** to save the file.

Create a function.

## Task 4. Create a Cloud Storage bucket and BigQuery dataset

In this task, you set up the background infrastructure to store assets used to invoke the Cloud Run function (a Cloud Storage bucket), and then store the output in BigQuery when it completes.

1. In Cloud Shell, run the following command to create a new Cloud Storage bucket as a staging location:

gcloud storage buckets create gs://$PROJECT\_ID --location=$REGION

2. Run the following command to create a BQ dataset to store the data:

bq mk -d loadavro

Create a Cloud Storage bucket and BigQuery dataset.

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `9bfcce853f22a627` | Provenance: `extracted_page`

## Task 5. Deploy your function

In this task, you deploy the new Cloud Run function and trigger it so that the data is loaded into BigQuery.

1. In Cloud Shell, run the following command to install the two javascript libraries to read from Cloud Storage and store the output in BigQuery:

npm install @google-cloud/storage @google-cloud/bigquery

2. Run the following command to deploy the function:

gcloud functions deploy loadBigQueryFromAvro \
--gen2 \
--runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
--source . \
--region $REGION \
--trigger-resource gs://$PROJECT\_ID \
--trigger-event google.storage.object.finalize \
--memory=512Mi \
--timeout=540s \
--service-account=$PROJECT\_NUMBER-compute@developer.gserviceaccount.com
**Note:** If you see an error message relating to eventarc service agent propagation, wait a few minutes and try the command again.

3. Run the following command to confirm that the trigger was successfully created. The output will be similar to the following:

gcloud eventarc triggers list --location=$REGION

NAME: loadbigqueryfromavro-177311
TYPE: google.cloud.storage.object.v1.finalized
DESTINATION: Cloud Functions: loadBigQueryFromAvro
ACTIVE: Yes
LOCATION: europe-west1

4. Run the following command to download the Avro file that will be processed by the Cloud Run function for storage in BigQuery:

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

5. Run the following command to move the Avro file to the staging Cloud Storage bucket you created earlier. This action will trigger the Cloud Run function:

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

Deploy a function.

## Task 6. Confirm that the data was loaded into BigQuery

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `b9e9409020b82814` | Provenance: `extracted_page`

In this task, you confirm that the data processed by the Cloud Run function has been successfully loaded into BigQuery by querying the `loadavro.campaigns` table using the `bq` command

1. In Cloud Shell, run the following command to view the data in the new table in BigQuery, using the **bq** command:

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'
**Note:** The Cloud Run function will typically process very quickly but it is possible the query run against BigQuery may not return results. If that is the case for you please wait a moment and run the query again.

The query should return results similar to the following:

Example output:

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

## Task 7. View logs

## [page] Overview
Source: https://www.skills.google/course_sessions/46967410/labs/650821
ID: `72e2a4284649fbf2` | Provenance: `extracted_page`

In this task, you retrieve all log entries that are associated with your service named loadBigQueryFromAvro.

1. In Cloud Shell, run the following command to examine the logs for your Cloud Run function:

gcloud logging read "resource.labels.service\_name=loadBigQueryFromAvro"

Messages in the log appear similar to the following:

resource:
labels:
configuration\_name: loadbigqueryfromavro
location: europe-west1
project\_id: qwiklabs-gcp-04-16fde64676e4
revision\_name: loadbigqueryfromavro-00001-wim
service\_name: loadbigqueryfromavro
type: cloud\_run\_revision
spanId: '5804952652695382607'
textPayload: |
Job undefined completed. Created table campaigns.
timestamp: '2025-03-10T17:24:43.560594Z'

## Congratulations!

You used the Google Cloud SDK to create, deploy, and test a Cloud Run function that created and loaded a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `d1adf41d3ea7c3a6` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778

#### Checkpoints

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery](http://bigquery.cloud.google.com/) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

In this lab you will ingest subsets of the NYC taxi trips data into tables inside of BigQuery.

### What you'll learn

- Loading data into BigQuery from various sources
- Loading data into BigQuery using the CLI and Console
- Using DDL to create tables

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `1a74809a864178dd` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Open BigQuery Console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and lists UI updates.

2. Click **Done**.

## Task 1. Create a new dataset to store tables

1. To create a dataset, click on the **View actions** icon (the three vertical dots) next to your project ID and select **Create dataset**.
2. Next, name your Dataset ID **nyctaxi** and leave all other options at their default values, and then click **Create dataset**.

You'll now see the nyctaxi dataset under your project name.

Click **Check my progress** to verify the objective.
Creating a dataset to store new tables

## Task 2. Ingest a new dataset from a CSV

In this section, you will load a local CSV into a BigQuery table.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `619ff036a263f11f` | Provenance: `extracted_page`

1. Download a subset of the NYC taxi 2018 trips data locally onto your computer from [this link](https://storage.googleapis.com/cloud-training/OCBL013/nyc_tlc_yellow_trips_2018_subset_1.csv).
2. In the BigQuery Console, Select the **nyctaxi** dataset then click **Create Table**

**Specify the below table options**:

**Source**:

- Create table from: **Upload**
- Choose File: **select the file you downloaded locally earlier**
- File format: **CSV**

**Destination**:

- Table name: **2018trips**
  Leave all other settings at default.

**Schema**:

- Check **Auto Detect** (**tip**: Not seeing the checkbox? Ensure the file format is CSV and not Avro)

**Advanced Options**

- Leave at default values

Click **Create Table**.

3. You should now see the **2018trips** table below the nyctaxi dataset.

Select the 2018trips table and view **details**:

4. Select **Preview** and confirm all columns have been loaded (sampled below):

You have successfully loaded a CSV file into a new BigQuery table.

### Running SQL Queries

Next, practice with a basic query on the 2018trips table.

1. In the Query Editor, write a query to list the top 5 most expensive trips of the year:

#standardSQL
SELECT
\*
FROM
nyctaxi.2018trips
ORDER BY
fare\_amount DESC
LIMIT 5

Click **Check my progress** to verify the objective.
Ingest a new Dataset from a CSV

## Task 3. Ingest a new dataset from Google Cloud Storage

Now, let's try to load another subset of the same 2018 trip data that is available on Cloud Storage. And this time, let's use the CLI tool to do it.

1. In your Cloud Shell, run the following command :

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `557e82f7749ec6fc` | Provenance: `extracted_page`

bq load \
--source\_format=CSV \
--autodetect \
--noreplace \
nyctaxi.2018trips \
gs://cloud-training/OCBL013/nyc\_tlc\_yellow\_trips\_2018\_subset\_2.csv
**Note:** With the above load job, you are specifying that this subset is to be appended to the existing 2018trips table that you created above.

2. When the load job is complete, you will get a confirmation on the screen.
3. Back on your BigQuery console, select the 2018trips table and view **details**. Confirm that the row count has now almost doubled.
4. You may want to run the same query like earlier to see if the top 5 most expensive trips have changed.

Click **Check my progress** to verify the objective.
Ingest a dataset from google cloud storage

## Task 4. Create tables from other tables with DDL

The 2018trips table now has trips from throughout the year. What if you were only interested in January trips? For the purpose of this lab, we will keep it simple and focus only on pickup date and time. Let's use DDL to extract this data and store it in another table

1. In the Query Editor, run the following CREATE TABLE command :

#standardSQL
CREATE TABLE
nyctaxi.january\_trips AS
SELECT
\*
FROM
nyctaxi.2018trips
WHERE
EXTRACT(Month
FROM
pickup\_datetime)=1;

2. Now run the below query in your Query Editor find the longest distance traveled in the month of January:

#standardSQL
SELECT
\*
FROM
nyctaxi.january\_trips
ORDER BY
trip\_distance DESC
LIMIT
1

Click **Check my progress** to verify the objective.
Create tables from other tables with DDL

## Congratulations!

You've successfully created a new dataset and ingested data into BigQuery from CSV, Google Cloud Storage, and other BigQuery tables.

## End your lab

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650778
ID: `5f65b97339563f46` | Provenance: `extracted_page`

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

**Manual Last Updated: July 27, 2022**

**Lab Last Tested: July 15, 2022**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `6fdff1ace0046961` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801

#### Checkpoints

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

This lab walks you through the process to create and execute a SQL workflow in Dataform to load data in BigQuery.

### Learning objectives

1. Create a Dataform repository.
2. Create and initialize a Dataform development workspace.
3. Create and execute a SQL workflow.
4. View execution logs in Dataform.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `e36fd8fb323b6c6b` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

## Task 1. Create a Dataform repository

1. In the Console, expand the Navigation menu, then select **BigQuery** > **Dataform**.
2. Click **CREATE REPOSITORY**.
3. On the **Create repository** page, do the following:

1. In the **Repository ID** field, enter `quickstart-repository`.
   2. In the **Region** list, select .
   3. Click **CREATE**.
   4. Once the repository is created, you will see the Dataform service account. **Copy and save the service account. You will need to use it later to assign necessary permissions.**
   5. Ignore the warning regarding the role needed to execure queries. You will grant the necessary permissions in a later step using the service account name you copied in the prior step.
   6. Click **Go to Repositories**.

**Note:** If you get permission denied error related to API request wait for few minutes and create the repository again.

### Test completed task

Click **Check my progress** to verify the objective.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `8d18f1216854a71b` | Provenance: `extracted_page`

Create a Dataform repository.

## Task 2. Create and initialize a Dataform development workspace

1. On the Dataform page, click on the **quickstart-repository** repository you just created.
2. Click **CREATE DEVELOPMENT WORKSPACE**.
3. In the **Create development workspace** window, do the following:

1. In the **Workspace ID** field, enter `quickstart-workspace`.
   2. Click **CREATE**.
4. Once created, click on the **quickstart-workspace** development workspace.
5. Click **INITIALIZE WORKSPACE**.

### Test completed task

Click **Check my progress** to verify the objective.

Create a Dataform workspace.

## Task 3. Create a SQLX file for defining a view

In this section, you define a view that you will later use as a data
source for a table.

1. In the **Files** pane, next to `definitions`, click the **More** menu (the 3 vertical dots that appear to the right of `definitions` when you hover over it).
2. Click **Create file**.
3. In the **Create new file** pane, do the following:

1. In the **Add a file path** field, enter
      `definitions/quickstart-source.sqlx`.
   2. Click **CREATE FILE**.

### Define a view

1. In the **Files** pane, expand the **definitions** folder.
2. Click `quickstart-source.sqlx`.
3. In the file, enter the following code snippet:

config {
   type: "view"
   }
   SELECT
   "apples" AS fruit,
   2 AS count
   UNION ALL
   SELECT
   "oranges" AS fruit,
   5 AS count
   UNION ALL
   SELECT
   "pears" AS fruit,
   1 AS count
   UNION ALL
   SELECT
   "bananas" AS fruit,
   0 AS count

## Task 4. Create a SQLX file for table definition

In the following sections, you define the table type in a SQLX file, and then
write a `SELECT` statement to define the table structure within the same file.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `493f39fa068bfcb4` | Provenance: `extracted_page`

1. In the **Files** pane, next to `definitions`, click the **More** menu, and then select **Create file**.
2. In the **Add a file path** field, enter `definitions/quickstart-table.sqlx`.
3. Click **CREATE FILE**.

### Define the table type, structure and dependencies

1. In the **Files** pane, expand the `definitions` directory.
2. Select `quickstart-table.sqlx`, and then enter the following table
   type and `SELECT` statement:

config {
   type: "table"
   }
   SELECT
   fruit,
   SUM(count) as count
   FROM ${ref("quickstart-source")}
   GROUP BY 1

**Note:** You might notice an error note in the compiled queries section. Ignore the message and proceed to further steps to execute the workflow.

## Task 5. Grant Dataform access to BigQuery

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Click **VIEW BY PRINCIPALS**. Next, click **GRANT ACCESS**
3. In the **New principals** field, enter the Dataform
   service account ID you copied in Task 1.
4. In the **Select a role** drop-down list, select the **BigQuery Job User** role.
5. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Editor** role.
6. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Viewer** role.
7. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Test completed task

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `57d81b30614496c0` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective. The new roles can take a couple of minutes to process, so if the check fails, wait a few minutes and try again.

Grant Dataform access to BigQuery.

## Task 6. Execute the workflow

1. In the Console, go to **Navigation Menu** > **BigQuery** > **Dataform**.
2. Click on **quickstart-repository** to open the repository.
3. Click on **quickstart-workspace** to open the development workspace.
4. On the **quickstart-workspace** page, click **START EXECUTION**.
5. In the **Authentication** section, select `Execute with user credentials of student-xx-xxxxxxxxxxxx@qwiklabs.net`.
6. Click the drop down labeled **Select actions to execute**.
7. Pick **Select all** from the drop down list. Now click **OK**
8. Leave all other items as the default values.
9. Click **START EXECUTION** at the bottom of the page.
10. Accept the sign in as your student account. On the next page of the sign in scroll to the bottom and click **Allow**.

Dataform uses the default repository settings to create the
    contents of your workflow in a BigQuery dataset called `dataform`.

### Test completed task

Click **Check my progress** to verify the objective.

Create and execute the SQL workflow.

### View execution logs

1. On the **quickstart-workspace** page, click **EXECUTIONS** to open the Executions pane.
2. To view details of your execution, click the latest execution.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650801
ID: `747120e276866f8f` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `b535df6124966131` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `2f3234f0ff585c0b` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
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

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `3e90cbbfcd19e84b` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `8f59889b4a774784` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `81b7b8d1f39bdba2` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `66cc64db60d7c189` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650808
ID: `690a543c9d2acfbe` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `cbbc4b0ad5697862` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you own a fleet of New York City taxi cabs and are looking to monitor how well your business is doing in real-time. You build a streaming data pipeline to capture taxi revenue, passenger count, ride status, and much more, and then visualize the results in a management dashboard.

## Objectives

In this lab you learn how to:

- Create a Dataflow job from a template
- Stream a Dataflow pipeline into BigQuery
- Monitor a Dataflow pipeline in BigQuery
- Analyze results with SQL
- Visualize key metrics in Data Studio

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `13030a0bcc4ba807` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `867671c7145a6ba8` | Provenance: `extracted_page`

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a BigQuery dataset

In this task, you create the `taxirides` dataset. You have two different options which you can use to create this, using the Google Cloud Shell or the Google Cloud Console.

In this lab you will be using an extract of the [NYC Taxi & Limousine Commission’s open dataset](https://data.cityofnewyork.us/). A small, comma-separated, datafile will be used to simulate periodic updates of taxi data.

[BigQuery](https://cloud.google.com/bigquery/) is a serverless data warehouse. Tables in BigQuery are organized into datasets. In this lab, taxi data will flow from the standalone file via Dataflow to be stored in BigQuery. With this configuration, any new datafile deposited into the source Cloud Storage bucket would automatically be processed for loading.

Use one of the following options to create a new BigQuery dataset:

### Option 1: The command-line tool

1. In **Cloud Shell** (), run the following command to create the `taxirides` dataset.

bq --location={{{project\_0.default\_region|Region}}} mk taxirides

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `ae20794e444190fb` | Provenance: `extracted_page`

2. Run this command to create the `taxirides.realtime` table (empty schema that you will stream into later).

bq --location={{{project\_0.default\_region|Region}}} mk \
--time\_partitioning\_field timestamp \
--schema ride\_id:string,point\_idx:integer,latitude:float,longitude:float,\
timestamp:timestamp,meter\_reading:float,meter\_increment:float,ride\_status:string,\
passenger\_count:integer -t taxirides.realtime

### Option 2: The BigQuery Console UI

**Note:** Skip these steps if you created the tables using the command line.

1. In the Google Cloud console, in the **Navigation menu**(), click **BigQuery**.
2. If you see the Welcome dialog, click **Done**.
3. Click on **View actions** () next to your Project ID, and then click **Create dataset**.
4. In Dataset ID, type **taxirides**.
5. In Data location, select:

{{{project\_0.default\_region|Region}}}

then click **Create Dataset**.

6. In the Explorer pane, click **expand node** () to reveal the new taxirides dataset.
7. Click on **View actions** () next to the **taxirides** dataset, and then click **Open**.
8. Click **Create Table**.
9. In Table, type **realtime**
10. For the schema, click **Edit as text** and paste in the following:

ride\_id:string,
point\_idx:integer,
latitude:float,
longitude:float,
timestamp:timestamp,
meter\_reading:float,
meter\_increment:float,
ride\_status:string,
passenger\_count:integer

11. In **Partition and cluster settings**, select **timestamp**.
12. Click **Create Table**.

## Task 2. Copy required lab artifacts

In this task, you move the required files to your Project.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `b807f49de9b217f0` | Provenance: `extracted_page`

[Cloud Storage](https://cloud.google.com/storage/) allows world-wide storage and retrieval of any amount of data at any time. You can use Cloud Storage for a range of scenarios including serving website content, storing data for archival and disaster recovery, or distributing large data objects to users via direct download.

A Cloud Storage bucket was created for you during lab start up.

1. In **Cloud Shell** (), run the following commands to move files needed for the Dataflow job.

gcloud storage cp gs://cloud-training/bdml/taxisrcdata/schema.json gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/transform.js gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/rt\_taxidata.csv gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

## Task 3. Set up a Dataflow Pipeline

In this task, you set up a streaming data pipeline to read files from your Cloud Storage bucket and write data to BigQuery.

[Dataflow](https://cloud.google.com/dataflow/) is a serverless way to carry out data analysis.

### Restart the connection to the Dataflow API.

1. In the Cloud Shell, run the following commands to ensure that the Dataflow API is enabled cleanly in your project.

gcloud services disable dataflow.googleapis.com
gcloud services enable dataflow.googleapis.com

### Create a new streaming pipeline:

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. In the top menu bar, click **Create Job From Template**.
3. Type **streaming-taxi-pipeline** as the Job name for your Dataflow job.
4. In **Regional endpoint**, select

{{{project\_0.default\_region|Region}}}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `bec02df45bb4d00c` | Provenance: `extracted_page`

5. In **Dataflow template**, select the **Cloud Storage Text to Bigquery (Stream)** template under **Process Data Continuously (stream)**.

**Note**: Make sure to select the template option which matches with the parameters listed below.

6. In **Cloud Storage Input File(s)**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

7. In **Cloud Storage location of your BigQuery schema file, described as a JSON**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json

8. In **BigQuery Output table**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}:taxirides.realtime

9. In **Temporary directory for BigQuery loading process**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

10. Click **Required Parameters**.
11. In **Temporary location**, used for writing temporary files, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

12. In **JavaScript UDF path in Cloud Storage**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js

13. In **JavaScript UDF name**, paste or type:

transform

14. In **Max workers**, type **2**
15. In **Number of workers**, type **1**
16. Uncheck **Use default machine type**.
17. Under **General purpose**, choose the following:

Series: **E2**   
Machine type: **e2-medium (2 vCPU, 4 GB memory)**

18. Click **Run Job**.

A new streaming job has started! You can now see a visual representation of the data pipeline. It will take 3 to 5 minutes for data to begin moving into BigQuery.

**Note**: If the dataflow job fails for the first time then re-create a new job template with new job name and run the job.

## Task 4. Analyze the taxi data using BigQuery

In this task, you analyze the data as it is streaming.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `01356541fca8b15c` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. If the Welcome dialog appears, click **Done**.
3. In the Query Editor, type the following, and then click **Run**:

SELECT \* FROM taxirides.realtime LIMIT 10
**Note:** If no records are returned, wait another minute and re-run the above query (Dataflow takes 3-5 minutes to setup the stream).

Your output will look similar to the following:

## Task 5. Perform aggregations on the stream for reporting

In this task, you calculate aggregations on the stream for reporting.

1. In the **Query Editor**, clear the current query.
2. Copy and paste the following query, and then click **Run**.

WITH streaming\_data AS (
SELECT
timestamp,
TIMESTAMP\_TRUNC(timestamp, HOUR, 'UTC') AS hour,
TIMESTAMP\_TRUNC(timestamp, MINUTE, 'UTC') AS minute,
TIMESTAMP\_TRUNC(timestamp, SECOND, 'UTC') AS second,
ride\_id,
latitude,
longitude,
meter\_reading,
ride\_status,
passenger\_count
FROM
taxirides.realtime
ORDER BY timestamp DESC
LIMIT 1000
)
# calculate aggregations on stream for reporting:
SELECT
ROW\_NUMBER() OVER() AS dashboard\_sort,
minute,
COUNT(DISTINCT ride\_id) AS total\_rides,
SUM(meter\_reading) AS total\_revenue,
SUM(passenger\_count) AS total\_passengers
FROM streaming\_data
GROUP BY minute, timestamp
**Note**: Ensure Dataflow is registering data in BigQuery before proceeding to the next task.

The result shows key metrics by the minute for every taxi drop-off.

3. Click **Save > Save query**.
4. In the Save query dialog, in the **Name** field, type **My Saved Query**.
5. In **Region**, ensure that the region matches the Google Skills Lab Region.
6. Click **Save**.

## Task 6. Stop the Dataflow Job

In this task, you stop the Dataflow job to free up resources for your project.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `069dd41e2952f05f` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. Click the **streaming-taxi-pipeline**, or the new job name.
3. Click **Stop**, and then select **Cancel > Stop Job**.

## Task 7. Create a real-time dashboard

In this task, you create a real-time dashboard to visualize the data.

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. In the Explorer Pane, expand your **Project ID**.
3. Expand **Queries**, and then click **My Saved Query**.

Your query is loaded in to the query editor.

4. Click **Run**.
5. In the Query results section, click **Open in > Data Studio**.

Data Studio Opens. Click **Get started**.
6. In the Data Studio window, click your bar chart.

(

The Chart pane appears.

7. Click **Add a chart**, and then select **Combo chart**.
8. In the Setup pane, in Data Range Dimension, hover over **minute (Date)** and click **X** to remove it.
9. In the Data pane, click **dashboard\_sort** and drag it to **Setup > Data Range Dimension > Add dimension**.
10. In **Setup > Dimension**, click **minute**, and then select **dashboard\_sort**.
11. In **Setup > Metric**, click **dashboard\_sort**, and then select **total\_rides**.
12. In **Setup > Metric**, click **Record Count**, and then select **total\_passengers**.
13. In **Setup > Metric**, click **Add metric**, and then select **total\_revenue**.
14. In **Setup > Sort**, click **total\_rides**, and then select **dashboard\_sort**.
15. In **Setup > Sort**, click **Ascending**.

Your chart should look similar to this:

**Note:** Visualizing data at a minute-level granularity is currently not supported in Data Studio as a timestamp. This is why we created our own dashboard\_sort dimension.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `0d673e4a417355cd` | Provenance: `extracted_page`

16. When you're happy with your dashboard, click **Save and share** to save this data source.
17. If prompted to complete your account setup, type your country and company details, agree to the terms and conditions, and then click **Continue**.
18. If prompted which updates you want to receive, answer **no** to all, then click **Continue**.
19. If prompted with the **Review data access before saving** window, click **Acknowledge and save**.
20. If prompted to choose an account select your **Student Account**.
21. Whenever anyone visits your dashboard, it will be up-to-date with the latest transactions. You can try it yourself by clicking **More options** (), and then **Refresh data**.

## Task 8. Create a time series dashboard

In this task, you create a time series chart.

1. Click this [Data Studio link](https://lookerstudio.google.com) to open Data Studio in a new browser tab.
2. On the **Reports** page, in the **Start with a Template** section, click the **[+] Blank Report** template.
3. A new, empty report opens with the **Add data to report** window.
4. From the list of **Google Connectors**, select the **BigQuery** tile.
5. Click **Custom Query**, and then select your ProjectID. This should appear in the following format, **qwiklabs-gcp-xxxxxxx**.
6. In Enter Custom Query, paste the following query:

SELECT
\*
FROM
taxirides.realtime
WHERE
ride\_status='enroute'

7. Click **Add > Add To Report**.

A new untitled report appears. It may take up to a minute for the screen to finish refreshing.

### Create a time series chart

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650812
ID: `6ffcae5be0b87b8a` | Provenance: `extracted_page`

1. In the **Data** pane, click **Add a Field** > **Add calculated field**.
2. Click **All Fields** on the left corner.
3. Change the **timestamp** field type to **Date & Time > Date Hour Minute (YYYYMMDDhhmm)**.
4. In the change timestamp dialog, click **Continue**, and then click **Done**.
5. In the top menu, click **Add a chart**.
6. Choose **Time series chart**.
7. Position the chart in the bottom left corner - in the blank space.
8. In **Setup > Dimension**, click **timestamp (Date)**, and then select
   **timestamp**.
9. In **Setup > Dimension**, click **timestamp**, and then select **calendar**.
10. In **Data Type**, select **Date & Time** > **Date Hour Minute**.
11. Click outside the dialog to close it. You do not need to add a name.
12. In **Setup > Metric**, click **Record Count**, and then select **meter reading**.

## Congratulations!

In this lab, you used Dataflow to stream data through a pipeline into BigQuery.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c8b9a9356fc9d0b7` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821

#### Checkpoints

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A Cloud Run function is a piece of code that runs in response to an event, such as an HTTP request, a message from a messaging service, or a file upload. Cloud events are *things* that happen in your cloud environment. These might be things like changes to data in a database, files added to a storage system, or a new virtual machine instance being created.

Since Cloud Run functions are event-driven, they only run when something happens. This makes them a good choice for tasks that need to be done quickly or that don't need to be running all the time.

This hands-on lab shows you how to create, deploy, and test a Cloud Run function which will load a BigQuery table using the Google Cloud SDK.

### What you'll do

- Create a Cloud Run function
- Deploy and test the Cloud Run function
- View data in BigQuery and Cloud Run function logs

## Setup and Requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `4328d8b3d802ddaa` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `87dbd9a15cbdd271` | Provenance: `extracted_page`

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

**Note:** If you encounter a **"Regional Access Boundary HTTP request failed"** error message, you can safely ignore it and continue with the lab. This message is expected in this context and does not affect the successful completion of the lab.

## Task 1. Enable APIs

In this task, you enable the relevant APIs before you create the Cloud Run functions.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `ccb5a7bd9511205d` | Provenance: `extracted_page`

1. In Cloud Shell, run the following command to set your Project ID variable:

export PROJECT\_ID=$(gcloud config get-value project)

2. Run the following commands to set the Region variable:

export REGION={{{project\_0.default\_region | "REGION"}}}
gcloud config set compute/region $REGION

3. Run the following commands to set the configuration variables:

gcloud config set run/region $REGION
gcloud config set run/platform managed
gcloud config set eventarc/location $REGION

4. Run the following commands to enable all necessary services:

gcloud services enable \
artifactregistry.googleapis.com \
cloudfunctions.googleapis.com \
cloudbuild.googleapis.com \
eventarc.googleapis.com \
run.googleapis.com \
logging.googleapis.com \
pubsub.googleapis.com
**Note:** For Eventarc, It may take a few minutes before all of the permissions are propagated to the service agent

## Task 2. Set required permissions

In this task, you grant the default Compute Engine service account the ability to receive Eventarc events, and the Cloud Storage service agent the permission to publish messages to Pub/Sub topics, enabling event-driven workflows and storage-triggered actions.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')

2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
--role="roles/eventarc.eventReceiver"

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c00d82c770035cfa` | Provenance: `extracted_page`

3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
--role='roles/pubsub.publisher'

## Task 3. Create the function

In this task, you create a simple function named **loadBigQueryFromAvro**. This function reads an Avro file that is uploaded to Cloud Storage and then creates and loads a table in BigQuery.

1. In Cloud Shell, run the following command to create and open a file named `index.js`:

nano index.js

2. Copy the following code for the Cloud Function into the `index.js` file:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `052728201fd50864` | Provenance: `extracted_page`

/\*\*
\* index.js Cloud Function - Avro on GCS to BQ
\*/
const {Storage} = require('@google-cloud/storage');
const {BigQuery} = require('@google-cloud/bigquery');
const storage = new Storage();
const bigquery = new BigQuery();
exports.loadBigQueryFromAvro = async (event, context) => {
try {
// Check for valid event data and extract bucket name
if (!event || !event.bucket) {
throw new Error('Invalid event data. Missing bucket information.');
}
const bucketName = event.bucket;
const fileName = event.name;
// BigQuery configuration
const datasetId = 'loadavro';
const tableId = fileName.replace('.avro', '');
const options = {
sourceFormat: 'AVRO',
autodetect: true,
createDisposition: 'CREATE\_IF\_NEEDED',
writeDisposition: 'WRITE\_TRUNCATE',
};
// Load job configuration
const loadJob = bigquery
.dataset(datasetId)
.table(tableId)
.load(storage.bucket(bucketName).file(fileName), options);
await loadJob;
console.log(`Job ${loadJob.id} completed. Created table ${tableId}.`);
} catch (error) {
console.error('Error loading data into BigQuery:', error);
throw error;
}
};

3. In nano press **(Ctrl+x)** , and then press **(Y)**, and then press **Enter** to save the file.

Create a function.

## Task 4. Create a Cloud Storage bucket and BigQuery dataset

In this task, you set up the background infrastructure to store assets used to invoke the Cloud Run function (a Cloud Storage bucket), and then store the output in BigQuery when it completes.

1. In Cloud Shell, run the following command to create a new Cloud Storage bucket as a staging location:

gcloud storage buckets create gs://$PROJECT\_ID --location=$REGION

2. Run the following command to create a BQ dataset to store the data:

bq mk -d loadavro

Create a Cloud Storage bucket and BigQuery dataset.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `c7adb991ad1dd234` | Provenance: `extracted_page`

## Task 5. Deploy your function

In this task, you deploy the new Cloud Run function and trigger it so that the data is loaded into BigQuery.

1. In Cloud Shell, run the following command to install the two javascript libraries to read from Cloud Storage and store the output in BigQuery:

npm install @google-cloud/storage @google-cloud/bigquery

2. Run the following command to deploy the function:

gcloud functions deploy loadBigQueryFromAvro \
--gen2 \
--runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
--source . \
--region $REGION \
--trigger-resource gs://$PROJECT\_ID \
--trigger-event google.storage.object.finalize \
--memory=512Mi \
--timeout=540s \
--service-account=$PROJECT\_NUMBER-compute@developer.gserviceaccount.com
**Note:** If you see an error message relating to eventarc service agent propagation, wait a few minutes and try the command again.

3. Run the following command to confirm that the trigger was successfully created. The output will be similar to the following:

gcloud eventarc triggers list --location=$REGION

NAME: loadbigqueryfromavro-177311
TYPE: google.cloud.storage.object.v1.finalized
DESTINATION: Cloud Functions: loadBigQueryFromAvro
ACTIVE: Yes
LOCATION: europe-west1

4. Run the following command to download the Avro file that will be processed by the Cloud Run function for storage in BigQuery:

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

5. Run the following command to move the Avro file to the staging Cloud Storage bucket you created earlier. This action will trigger the Cloud Run function:

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

Deploy a function.

## Task 6. Confirm that the data was loaded into BigQuery

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `46aae0a397d6a109` | Provenance: `extracted_page`

In this task, you confirm that the data processed by the Cloud Run function has been successfully loaded into BigQuery by querying the `loadavro.campaigns` table using the `bq` command

1. In Cloud Shell, run the following command to view the data in the new table in BigQuery, using the **bq** command:

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'
**Note:** The Cloud Run function will typically process very quickly but it is possible the query run against BigQuery may not return results. If that is the case for you please wait a moment and run the query again.

The query should return results similar to the following:

Example output:

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

## Task 7. View logs

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967410/labs/650821
ID: `544407992fee9e1c` | Provenance: `extracted_page`

In this task, you retrieve all log entries that are associated with your service named loadBigQueryFromAvro.

1. In Cloud Shell, run the following command to examine the logs for your Cloud Run function:

gcloud logging read "resource.labels.service\_name=loadBigQueryFromAvro"

Messages in the log appear similar to the following:

resource:
labels:
configuration\_name: loadbigqueryfromavro
location: europe-west1
project\_id: qwiklabs-gcp-04-16fde64676e4
revision\_name: loadbigqueryfromavro-00001-wim
service\_name: loadbigqueryfromavro
type: cloud\_run\_revision
spanId: '5804952652695382607'
textPayload: |
Job undefined completed. Created table campaigns.
timestamp: '2025-03-10T17:24:43.560594Z'

## Congratulations!

You used the Google Cloud SDK to create, deploy, and test a Cloud Run function that created and loaded a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `bd0b2b698d66c695` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452

#### Checkpoints

Create a connection to AlloyDB

Check my progress

/ 30

Set IAM permissions for the connection service account

Check my progress

/ 30

Running a federated query from BigQuery

Check my progress

/ 40

Create a connection to AlloyDB

Check my progress

/ 30

Set IAM permissions for the connection service account

Check my progress

/ 30

Running a federated query from BigQuery

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery federated queries](https://cloud.google.com/bigquery/docs/federated-queries-intro) In this lab, you will explore the power of federated queries to gain real-time insights by directly querying an operational database from within BigQuery. You will learn how to connect BigQuery to an AlloyDB for PostgreSQL database, enabling you to join historical analytical data with live transactional data without the need for complex and time-consuming ETL pipelines. This hands-on experience demonstrates a key capability of a modern data lakehouse: the ability to unify data across disparate systems for comprehensive analysis.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `402b82743260f90b` | Provenance: `extracted_page`

You will begin by configuring an external connection in BigQuery that securely links to a sample AlloyDB instance containing web log data. Next, you will grant the connection you just created permission to query AlloyDB. Finally, you will construct a SQL query using the `EXTERNAL_QUERY` function. This powerful function allows you to execute a query against the AlloyDB database and treat its results as a temporary table within your BigQuery environment.

The core task involves writing a single federated query that joins a customer dataset stored natively in BigQuery with live web log data in AlloyDB. By mastering this technique, you can unlock sophisticated, real-time use cases that combine deep historical context with immediate operational awareness. For example, Cymbal E-commerce could use this approach to answer the business question: "What have our historically highest-spending customers been viewing on our website?"

### What you'll do

- Create a connection to AlloyDB in BigQuery
- Give the connection service account permission to AlloyDB through an IAM role
- Write a query with the `EXTERNAL_QUERY SQL` function
- Run the query and examine the results

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

### What you need

To complete this lab, you need:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `b1a848f9bc4ffb6a` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `b5791c614c7bf508` | Provenance: `extracted_page`

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Verify or enable required APIs

1. In the Google Cloud Console, enter **BigQuery Connection API** in the top search bar.
2. Click on the result **BigQuery Connection API**.
3. If the API is not already enabled, click **Enable** to enable the API.

## Task 1. Create a connection to AlloyDB

In this task, you create a new connection to AlloyDB for BigQuery to use.

### Create the connection

1. In the Google Cloud Console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. Under **Explorer**, click **+ Add data**.
3. In the fly out on the left under **Data Source Type** select **Databases**.
4. On the right of the fly out under **Featured data sources** click the card for **Google Cloud AlloyDB**.
5. In the resulting selection of cards click on **BigQuery Federation**.
6. In the **External data source** entry screen use the following values:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `7a29951428304160` | Provenance: `extracted_page`

| Property | Value |
| --- | --- |
| Connection type | AlloyDB |
| Connection ID | AlloyDB-weblog |
| Location type | Region |
| Region | {{{project\_0.default\_region | Region}}} |
| Friendly name | leave blank |
| Description | leave blank |
| Encryption | Default |
| Username | postgres |
| Password | {{{user\_0.password | Password}}} |
| Database | postgres |
| AlloyDB Instance | //alloydb.googleapis.com/projects/{{{project\_0.project\_id | Project ID}}}/locations/{{{project\_0.default\_region | Region}}}/clusters/cymbal-cluster/instances/cymbal-instance |

7. Click **Create connection**

Click **Check my progress** to verify the objective.
Create a connection to AlloyDB

## Task 2. Set IAM permissions for the connection service account

To access data in AlloyDB the service account that was created automatically when you made the connection needs to be given permission to AlloyDB.

### Set IAM permissions

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `9db9ade2be80ae9e` | Provenance: `extracted_page`

1. In BigQuery Classic Explorer panel expand the entry that is the project id for the lab.
2. Now expand the entry **Connections**.
3. Click on the entry that you just created. The details for the connection will appear in the main panel on the right. Copy the entry listed for the **Service account id**. Here is an example of what it appears like: service-164632061610@gcp-sa-bigqueryconnection.iam.gserviceaccount.com
4. From the navigation menu select **IAM & Admin** and from the flyout submenu select **IAM**.
5. Click **+ Grant access**.
6. For **New principals** paste in the connection service account id you copied in step 3.
7. Click the **Select a role** drop down. In the **Filter** area that appears enter **AlloyDB**. Scroll until you find **AlloyDB Client** and select it.
8. Click **Add another role**.
9. Click the new **Select a role** drop down. In the **Filter** area that appears enter **BigQuery**. Scroll until you find **BigQuery Connection User** and select it.
10. Click the **Save** box at the bottom of the screen.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

Click **Check my progress** to verify the objective.
Set IAM permissions for the connection service account

## Task 3. Running a federated query from BigQuery

In this task you will run a query combining Cymbal's customer information in BigQuery with their weblog information in AlloyDB.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631452
ID: `ff62f877378a7b6b` | Provenance: `extracted_page`

1. In the Google Cloud Console **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. In BigQuery Classic Explorer panel expand the entry that is the project id for the lab.
3. Now expand the entry **Connections**.
4. Click the 3 vertical dots to the right of the connection you created. Select **Query**
5. Update the query by replacing the **SELECT** statement in the **EXTERNAL\_QUERY** portion of the query with the following code. Don't replace the entire query, only the portion within the **EXTERNAL\_QUERY** block between the **" "** marks:

SELECT customer\_id, CAST(log\_id AS VARCHAR(200)) AS log\_id, timestamp, url FROM web\_log LIMIT 100
6. Click **Run**. The returned data is from AlloyDB even through you are in BigQuery!
7. We will now extend the query to combine data in BigQuery native tables with the data in AlloyDB.
8. Replace the current query with the following code:

WITH log AS (
   SELECT customer\_id, log\_id, timestamp, url FROM EXTERNAL\_QUERY("{{{project\_0.project\_id | Project ID}}}.{{{project\_0.default\_region | Region}}}.AlloyDB-weblog", "SELECT customer\_id, CAST(log\_id AS VARCHAR(200)) AS log\_id, timestamp, url FROM web\_log LIMIT 100"))
   SELECT log.customer\_id
   , log.timestamp
   , log.url
   , C.\*
   FROM customers.customer\_details AS C
   INNER JOIN log
   ON C.id = log.customer\_id
   ORDER BY C.id
   LIMIT 100;
9. Click **Run**. The returned data combines data in AlloyDB and data in BigQuery!

Click **Check my progress** to verify the objective.
Running a federated query from BigQuery

## Congratulations!

You configured and used a BigQuery external connection to allow BigQuery to access and process data stored in AlloyDB.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `bbdd4f7ca1c83c81` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457

#### Checkpoints

Create a connection to Cloud Storage

Check my progress

/ 40

Create and load the Iceberg table in Cloud Storage with BigQuery

Check my progress

/ 30

Query the Iceberg table from BigQuery

Check my progress

/ 30

Create a connection to Cloud Storage

Check my progress

/ 40

Create and load the Iceberg table in Cloud Storage with BigQuery

Check my progress

/ 30

Query the Iceberg table from BigQuery

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Query Iceberg tables in Cloud Storage with BigQuery](https://cloud.google.com/bigquery/docs/iceberg-tables) In this lab, you'll explore how BigQuery's Lakehouse tables can query data in open-source formats directly within Cloud Storage. You'll learn how to create a Lakehouse table that points to an existing Iceberg table, enabling you to analyze data without moving or duplicating it. This powerful feature allows you to maintain a single source of truth in an open format while leveraging BigQuery's high-performance analytics engine. This hands-on experience is a cornerstone of a modern data lakehouse, where you can unify your data regardless of its format or location.

You'll start by creating a connection that allows BigQuery to securely access data in Cloud Storage. Then, you'll define a Lakehouse table over a sample Iceberg table that contains raw web log data. Iceberg is an open table format designed for huge analytic datasets, and it's often used with processing engines like Apache Spark.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `ecc6f0d7ab45f91a` | Provenance: `extracted_page`

Finally you will run a query that seamlessly joins the Iceberg data in Cloud Storage with a native BigQuery table containing customer information. By mastering these techniques, Cymbal E-commerce can answer critical business questions that span different data sources. For example: "Which products are most frequently viewed by our highest-value customers right before they make a purchase?"

### What you'll do

- Create an Iceberg table from a CSV file in Cloud Storage using BigQuery and Lakehouse.
- Query the Iceberg table to analyze data stored in Cloud Storage.
- Join the Lakehouse table with a native BigQuery table to combine datasets.
- Create a Cloud resource connection to Cloud Storage.

## Setup and requirements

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `caf8f5ac8746ab63` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `a1a59dbca6637c50` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Verify or enable required APIs

1. In the Google Cloud console, enter **Lakehouse API** in the top search bar.
2. Click on the result for **Lakehouse API**.
3. If the API is not already enabled, click **Enable** to enable the API.

### Check IAM permissions.

1. From the navigation menu select **IAM & Admin** and from the flyout submenu select **IAM**.
2. Find your username
3. Verify you have the role **BigQuery Connection Admin** and **BigQuery Connection User**

## Task 1. Create a connection to Cloud Storage

In this task, you create a new connection to Cloud Storage for BigQuery to use for reading the data in a CSV file in Cloud Storage as an external table.

### Create the connection

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. In the **Explorer** panel on the left, expand your project .
3. Click the three vertical dots (**⋮**) next to the **cymbal\_lake** dataset and select **Create table**.
4. In the **Create table** pane, configure the following values:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `c66e897224bc4145` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Property** | **Value** |
| **Create table from** | Google Cloud Storage |
| **Select file from GCS bucket or use a URI pattern** | cloud-training/OCBL462/cymbal\_synthetic\_weblog\_data.csv |
| **File format** | CSV |
| **Source Data Partitioning** | Leave un-checked |
| **Project** | {{{project\_0.project\_id | Project ID}}} |
| **Dataset** | cymbal\_lake |
| **Table** | web\_log |
| **Table type** | External table |
| **Create a Lakehouse table using a Cloud resource connection** | Check the box for this item |
| |  |  | | --- | --- | | Click the **Connection ID** drop down and select **Create a new Cloud resource connection** | | | **Connection type** | Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource) | | **Connection ID** | gcs-bucket-{{{project\_0.project\_id | Project ID}}}\_eds | | **Location type** | Region | | **Region** | {{{project\_0.default\_region | Region}}} | | **Friendly name** | Leave blank | | **Description** | Leave blank | | Click **Create connection** | | | |
| **Schema, Auto detect** | Check the box for this item |

5. Leave everything else at the defaults and click **Create table**.

To verify the objective, click **Check my progress**.
Create a connection to Cloud Storage

## Task 2. Create and load the Iceberg table in Cloud Storage with BigQuery

In this task you ingest the data from the external table you just created and load it into Iceberg format in a Cloud Storage bucket.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `f90622c6d787053a` | Provenance: `extracted_page`

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. If not already open click **Classic Explorer** and expand your project .
3. Expand the entry for **cymbal\_lake**.
4. Click the 3 vertical dots to the right of the entry for **web\_log**. Select **Query** from the popup menu.
5. Close the **reference** panel by clicking the **X** in the top right corner.
6. Replace the SQL query with the following code:

CREATE TABLE cymbal\_lake.iceberg\_web\_log
   WITH CONNECTION `projects/{{{project\_0.project\_id | Project ID}}}/locations/{{{project\_0.default\_region | Region}}}/connections/gcs-bucket-{{{project\_0.project\_id | Project ID}}}\_eds`
   OPTIONS (
   table\_format = 'ICEBERG',
   storage\_uri = 'gs://gcs-bucket-{{{project\_0.project\_id | Project ID}}}') AS
   SELECT \* FROM `cymbal\_lake.web\_log`;
7. Click the **Run** button. After processing you will get an error message. Don't close it as you need the BigQuery service account ID from it to set the proper permission. The error message will be like this example:

Access Denied: BigQuery BigQuery: Permission denied while writing data. bqcx-542604010272-n24h@gcp-sa-bigquery-condel.iam.gserviceaccount.com does not have storage.objects.create access to the Google Cloud Storage object. Permission 'storage.objects.create' denied on resource (or it may not exist). Please make sure gs://gcs-bucket-<ql-variable key="project\_0.project\_id"/>/data/46d259a5-5da4-4e66-afa8-ae849d1bef50-17da16d07142b039-f-00000-of-00001.parquet is accessible via appropriate IAM roles, e.g. Storage Object Viewer or Storage Object Creator

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `befb421b0f3a050d` | Provenance: `extracted_page`

8. Copy the user ID from the error message. It will be in this format **bqcx-xxxxxxxxxxxx-xxxx@gcp-sa-bigquery-condel.iam.gserviceaccount.com**
9. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Storage** > **Buckets**.
10. Click the 3 vertical dots at the right end of the row with your bucket **gcs-bucket-** and select **Edit access**.
11. In the box **Access control** click the link to **Switch to uniform**.
12. In the popup select **Uniform**. Click **Save**.
13. Click **+ Add principal**
14. In **New principal** paste in the user ID you copied from the BigQuery error message.
15. Click **Select a role**.
16. In the **Filter** enter **Storage Object User** and select **Storage Object User** from the resulting list, click **Save**.
17. Return to BigQuery and rerun the create table query by repeating Task 2 step 6.

To verify the objective, click **Check my progress**.
Create and load the Iceberg table in Cloud Storage with BigQuery

## Task 3. Query the Iceberg table from BigQuery

You will now work with BigQuery to access the data in the Iceberg table you just created in Cloud Storage.

1. In the Google Cloud console, in the **Navigation menu** (), navigate to **BigQuery** > **Studio**.
2. If not already open expand the entry in **Classic Explorer** for your project and expand your project id .
3. Expand the entry for **cymbal\_lake**.
4. Click the 3 vertical dots to the right of the entry for **iceberg\_web\_log**. Select **Query** from the popup menu.
5. Close the **reference** panel by clicking the **X** in the top right corner.
6. Replace the SQL query with the following code:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631457
ID: `9e37b5a22139d2e1` | Provenance: `extracted_page`

SELECT \* FROM cymbal\_lake.iceberg\_web\_log LIMIT 1000;
7. Click the **Run** button. The returned data is from your Iceberg table in Cloud Storage!
8. Replace the SQL query with the following code:

SELECT \* FROM cymbal\_lake.iceberg\_web\_log AS WL
   INNER JOIN customers.customer\_details AS CD
   ON WL.customer\_id = CD.id
   LIMIT 1000;
9. Click the **Run** button. The returned data is from your Iceberg table in Cloud Storage joined to customer data in a native BigQuery table!

To verify the objective, click **Check my progress**.
Query the Iceberg table from BigQuery

## Congratulations!

You configured an external table in BigQuery to access data from a CSV file in Cloud Storage. You then created an Iceberg table in Cloud Storage and populated it with data from the CSV file by using BigQuery. Finally, you ran a query combining data in the Iceberg table with data in a native BigQuery table. While this was a simple example, it demonstrates the power and flexibility that Cymbal's BigQuery and Lakehouse provides to turn data into a powerful business tool.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `a976bc38b27f0db9` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `e612c447828ae125` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `80ea6c81c1d0baf0` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `8e22cb478a61048b` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `d552a5a42a366be2` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `89ad84e5235e6633` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_sessions/46967412/labs/631467
ID: `157a9a2efce35683` | Provenance: `extracted_page`

You created an AI model, embeddings for your data, a vector index, and queried using the index to find the items most closely related to your search term.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `2f84ac3c1a20645a` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `fa03afab026a90c3` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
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

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `61a21d7ccbcd7919` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `436a1dde96c38285` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `e916a665787dd688` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `ee044294848afcc3` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592801
ID: `59ebfd2f6f166b0d` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `43b2d446eea7ecbb` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802

#### Checkpoints

Build and launch the Dataflow job

Check my progress

/ 30

Monitor the Dataflow job

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 40

Build and launch the Dataflow job

Check my progress

/ 30

Monitor the Dataflow job

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Welcome to your first batch data pipeline with Google Cloud's **Dataflow job builder**! This tool provides a user-friendly, form-based interface to build data processing jobs without writing complex code.

In this introductory lab, you'll build a simple but powerful pipeline to process financial data. You'll configure the job to read a CSV file of loan applications from a Cloud Storage bucket, filter the data to isolate only the "Approved" loans for a report, and load the clean, filtered results into a new BigQuery table for analysis. This is a fundamental pattern for many data engineering tasks.

---

## Objectives

In this lab, you'll learn how to:

- Build a simple batch data pipeline using the Dataflow job builder UI.
- Configure a pipeline to read CSV data from Cloud Storage.
- Use the **Filter (Python)** transform with a simple one-line expression to select specific records.
- Configure a sink to automatically create and write to a new BigQuery table.
- Execute and monitor the Dataflow job and verify the results in BigQuery.

---

## Setup and requirements

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `ec0d87d0a0f858f4` | Provenance: `extracted_page`

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `7f2fd23df5984f7d` | Provenance: `extracted_page`

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

---

## Your lab environment

When you begin this lab, a script runs to automatically provision the necessary infrastructure. The following have been created for you:

- **Project ID** =
- **Region** =
- **Two Cloud Storage buckets**:
  1. An **input bucket** (gs://-input-bucket) to store the raw source data file.
  2. A **staging bucket** (gs://-staging-bucket). This location is a **mandatory requirement** for the Dataflow service to store temporary files.
- **A raw data file**: A **1,000-record CSV file** (`source/loan_applications.csv`) containing mock financial data has been uploaded to the input bucket.

---

## Task 1. Explore your environment

First, confirm that your lab resources were created correctly and preview the source data.

### Confirm the Cloud Storage buckets

1. In the Google Cloud Console, use the **Navigation menu** (☰) to go to **Cloud Storage > Buckets**.
2. Confirm that you see two buckets listed, with suffixes `-input-bucket` and `-staging-bucket`.

### Preview the raw data and enable APIs

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `569e859379d37275` | Provenance: `extracted_page`

1. Click the **Activate Cloud Shell** icon () in the top-right corner of the console.
2. Run the following command to view the header and the first 5 records of the loan application data.
   gcloud storage cat gs://{{{project\_0.project\_id|Project\_ID}}}-input-bucket/source/loan\_applications.csv | head -n 6
3. Run the following command in Cloud Shell to enable the **Dataflow and BigQuery APIs**:
   gcloud services enable dataflow.googleapis.com bigquery.googleapis.com
4. Run the following commands in Cloud Shell to instantiate and authorize the Dataflow Service Agent permissions:
   # Generate Dataflow service identity account
   gcloud beta services identity create --service=dataflow.googleapis.com --project={{{project\_0.project\_id|Project\_ID}}}
   # Wait for the account to propagate across IAM directory servers
   sleep 15
   # Retrieve project identity details
   PROJECT\_NUMBER=$(gcloud projects describe {{{project\_0.project\_id|Project\_ID}}} --format="value(projectNumber)")
   # Assign necessary security roles
   gcloud projects add-iam-policy-binding {{{project\_0.project\_id|Project\_ID}}} \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/iam.serviceAccountUser"

---

## Task 2. Build and launch the Dataflow job

Now you'll use the Dataflow job builder's form-based interface to configure and launch your first pipeline.

1. In the Google Cloud Console, navigate to **Dataflow** > **Jobs**.
2. Click **+ Create Job from Builder**.

### Step 1: Configure Job Details and Source

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `fe988ff8227636f9` | Provenance: `extracted_page`

1. **Job name**: `filter-approved-loans`
2. **Job type**: Select **Batch**.
3. In the **Sources** section, fill out the **New source** form:
   - **Source name**: `read_loan_applications`
   - **Source type**: Select **CSV from Cloud Storage**.
   - **Cloud Storage path**: Click **Browse**. Navigate to and select the source file: gs://-input-bucket/source/loan\_applications.csv.
   - Click **Done**.

### Step 2: Configure the Filter Transform

This transform will inspect each row and only allow rows that match a specific condition to continue through the pipeline.

1. In the **Transforms** section, click **Add a transform**.
2. Fill out the new transform form:
   - **Transform name**: `filter_for_approved`
   - **Transform type**: From the dropdown, select **Filter (Python)**.
   - In the **Python expression** text box, enter the following one-line expression to select only the rows where the `status` column is 'Approved':
     status == 'Approved'
   - **Source**: Ensure `read_loan_applications` is selected.
   - Click **Done**.

### Step 3: Configure the BigQuery Sink

The sink is the final destination for your processed data. You'll configure it to create a new table in BigQuery for your filtered results.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `4bfd7e5af5c29e0c` | Provenance: `extracted_page`

1. In the **Sinks** section, a default "New sink" form will be present. Configure it as follows:
   - **Sink name**: `write_to_bigquery`
   - **Sink type**: Select **BigQuery Table**.
   - Select **Create new table**.
   - Click **Browse** then click the project name.
   - **Dataset**: Create a new dataset by entering `loan_data`.
   - For **Data location**, select **US (multiple regions in United States)** (or your lab assigned region), then click **Create dataset**.
   - **Table**: Enter `approved_loans`.
   - **Input step for the sink**: From the dropdown, select `filter_for_approved`.
   - Click **Done**.

### Step 4: Configure Runtime Options and Run

1. At the bottom of the page, expand the **Dataflow Options** section.
2. Make sure the **Regional endpoint** is set to the lab specified region.
3. For **Temporary location**, click **Browse**, navigate to your staging bucket (`...-staging-bucket`), and click **Select**.
4. Scroll down to the **Worker region** field and set it to the lab specified region.
5. Uncheck the **Use default machine type** checkbox.
6. Under the machine configurations that appear, update the following:

- **Series**: Select **E2**.
   - **Machine type**: Select **e2-standard-2**.
7. Click **Run job**.

> [!NOTE]
   > The total wait time for the job to complete is typically **5 to 10 minutes**:
   >
   > - **Queued / Starting**: Usually takes 2–3 minutes to provision the Launcher and Worker VMs.
   > - **Running**: Takes another 3–5 minutes to actually process the data and write it to BigQuery.
   >   Once the job finishes, the status will update to **Succeeded**!

Click **Check my progress** to verify the task.
Build and launch the Dataflow job

---

## Task 3. Monitor the Dataflow job

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `98cec202a3a0727e` | Provenance: `extracted_page`

1. You'll be taken to the **Jobs** page. Click on your `filter_approved_loans` job to view its details. You can monitor progress via the Job Logs and see job steps via a table view or graph view, as well as see the running logs as your pipeline runs.
2. The job will take approximately **10 minutes** to provision resources and process the data. Wait for the **Job status** to show **Succeeded**.

Click **Check my progress** to verify the task.
Monitor the Dataflow job

---

## Task 4. Verify the results in BigQuery

Now, confirm that your filtered data landed in the correct BigQuery table.

1. In the Google Cloud Console, navigate to **BigQuery**.
2. In the Explorer panel, find your project, expand it, and you should see the new `loan_data` dataset. Expand the dataset to find the `approved_loans` table.
3. Click the table name and then select the **Query** tab.
4. Run the following query to count the filtered records:
   SELECT count(\*) as total\_records FROM `{{{project\_0.project\_id|Project\_ID}}}.loan\_data.approved\_loans`;
   The count should be about 330 records.
5. Next, run a query to view a sample of the data to confirm that all records have the 'Approved' status.
   SELECT \* FROM `{{{project\_0.project\_id|Project\_ID}}}.loan\_data.approved\_loans` LIMIT 10;

Click **Check my progress** to verify the task.
Verify the results in BigQuery

---

## Congratulations!

You've successfully built and tested your first batch data pipeline using the Dataflow job builder!

You used the form-based job builder UI to read a CSV file, apply a simple filter to isolate approved loan applications, and create a new BigQuery table with the results. This is a foundational skill for building more complex data processing solutions on Google Cloud.

#### Next steps / Learn more

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592802
ID: `529436d0f4fbe849` | Provenance: `extracted_page`

- Now that you've mastered a simple pipeline, you're ready for a more advanced challenge. Try the next lab in this series: **Validate Data Quality in a Batch Pipeline with Dataflow job builder**, where you'll learn to use custom Python functions and handle data errors.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `4456fbf6b070c926` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810

#### Checkpoints

Enable the Dataproc API

Check my progress

/ 20

Create a BigQuery dataset

Check my progress

/ 20

Prepare the PySpark Data Quality Script

Check my progress

/ 20

Run the Batch Pipeline

Check my progress

/ 20

Verify the Data in BigQuery

Check my progress

/ 20

Enable the Dataproc API

Check my progress

/ 20

Create a BigQuery dataset

Check my progress

/ 20

Prepare the PySpark Data Quality Script

Check my progress

/ 20

Run the Batch Pipeline

Check my progress

/ 20

Verify the Data in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark from Google Cloud is a fully-managed service that simplifies running Spark batch workloads without managing infrastructure. This pattern provides a robust approach for ETL (Extract, Transform, Load) workflows, ensuring that only high-quality data lands in your analytical systems.

### The challenge

Raw data ingested into a data lake often contains imperfections such as missing values, incorrect formats, or invalid entries. Loading this data directly into an analytical warehouse can corrupt reports and lead to poor business decisions.

### The solution

Create an automated data quality pipeline. This pipeline intercepts raw data, applies a set of validation rules, and then intelligently routes the data. Clean records are sent to the production data warehouse, while records that fail validation are sent to a "dead-letter queue" (DLQ) for inspection and remediation.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `5108858a806542aa` | Provenance: `extracted_page`

In this lab, you will build this solution by running a custom PySpark job on Serverless for Apache Spark. The job will:

1. Read a raw CSV file from a Cloud Storage bucket.
2. Apply data quality rules to validate each record.
3. Load the clean, valid records into a BigQuery table.
4. Write the invalid records to a separate DLQ bucket in Cloud Storage.

This pattern ensures that your data warehouse remains pristine and provides a clear, auditable process for handling data errors.

### Enterprise use cases

- **E-commerce**: A pipeline validates incoming order data, ensuring product IDs are valid and customer emails are correctly formatted before loading into a sales analytics BigQuery table. Invalid orders are routed to a DLQ for manual review.
- **Healthcare**: A system processes patient records, validating that medical codes exist and dates are in the correct format. Records with errors are sent to a secure DLQ bucket for data stewardship review to ensure compliance.
- **Finance**: A daily pipeline ingests stock market data, checking for null values in critical fields like `close_price`. Incomplete ticker data is sent to a DLQ, preventing corruption of time-series analysis models.

### Objectives

In this lab, you will learn how to:

- Explore the pre-configured lab environment provisioned by Terraform.
- Complete the environment setup by creating a BigQuery dataset.
- Write a commented, custom PySpark script with data quality and routing logic.
- Configure and execute a Spark batch job on a custom, secure VPC network.
- Verify the clean data output in a BigQuery table.
- Review the invalid records in the Cloud Storage DLQ.

---

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `8df81f5307e21423` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `a7351a307cd171d6` | Provenance: `extracted_page`

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

---

## Your Lab Environment

When you begin this lab, a Terraform script runs to automatically provision most of the necessary infrastructure and resources. The following have been created for you:

- **Project ID** =
- **Region** =
- **Zone** =
- **A custom VPC Network** (`spark-network`) and Subnet (`spark-subnet`) configured with the required network access for Serverless for Apache Spark.
- **Two Cloud Storage buckets**:

1. A **main bucket** (gs://-main-bucket) used for storing your PySpark script (`scripts/`), the raw input data (`source/`), and as a temporary staging area for the BigQuery connector.
  2. A **DLQ bucket** (gs://-dlq-bucket) dedicated to storing invalid records.
- **A raw data file**: A Python script has automatically generated and uploaded a **1,000-record CSV file** (`source/customer_contacts_1000.csv`) to the main bucket. Approximately **20%** of these records contain intentional imperfections (e.g., missing IDs, invalid emails) to test your pipeline.

Your goal is to write a script that can identify and separate the good records from the bad ones and then load them into the correct destinations.

#### Note on Bucket Strategy:

For simplicity in this lab, the main bucket is used for scripts, source data, and BigQuery temporary staging. In production environments, it is a best practice to use three separate buckets: one for raw/input data, one for the dead-letter queue, and a dedicated bucket for temporary staging data used by connectors like the BigQuery connector. This provides better isolation, security, and lifecycle management.

---

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `4f3763c4edbe3892` | Provenance: `extracted_page`

## Task 1. Explore the Environment and Prepare Services

First, you'll confirm that the lab resources were created correctly and preview the source data you will be working with.

### Confirm the Cloud Storage buckets

1. In the Google Cloud Console, use the **Navigation menu** (☰) to go to **Cloud Storage > Buckets**.
2. Confirm that you see two buckets listed: one ending in `-main-bucket` and another ending in `-dlq-bucket`.

### Preview the raw data and enable the API

1. **Activate Cloud Shell**.
2. Run the following command to view the header and the first 10 records of the raw CSV file located in your main bucket.

gsutil cat gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/source/customer\_contacts\_1000.csv | head -n 11
3. Before you can run a job, you must enable the Dataproc API. Run the following command in Cloud Shell to enable it:

gcloud services enable dataproc.googleapis.com

Click **Check my progress** to verify your performed task.

Enable the Dataproc API.

## Task 2. Prepare the BigQuery Environment

Your Terraform script has set up the network and storage, but you still need to create the destination BigQuery dataset where your clean data will be loaded.

### Create the dataset

1. In **Cloud Shell**, run the following command to create a new BigQuery dataset named `customer_data_clean`.

bq mk customer\_data\_clean
2. You can now validate that the dataset was created successfully in the console. Use the **Navigation Menu** (☰) to go to **BigQuery**. In the **Classic explorer** panel, click the arrow next to your project ID to expand its contents, and you should see your new `customer_data_clean` dataset.

Click **Check my progress** to verify your performed task.

Create a BigQuery dataset.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `edef60d5c3b4d629` | Provenance: `extracted_page`

## Task 3. Prepare the PySpark Data Quality Script

Now, create the custom PySpark script that contains the logic for validating the data. The script's logic is straightforward:

- it reads the source CSV file from Cloud Storage into a DataFrame,
- applies a series of validation rules to check for null IDs and valid email formats,
- splits the DataFrame into two—one with clean records and one with invalid records, and finally,
- writes the clean data to BigQuery and the invalid data to the DLQ bucket in Cloud Storage.

### Write and upload the script

1. In **Cloud Shell**, create the PySpark script file named `customer_dq.py`.

nano customer\_dq.py
2. Paste the following commented Python code into the `nano` editor.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `608bb154fe00e6a5` | Provenance: `extracted_page`

# Import necessary libraries
   import sys
   from pyspark.sql import SparkSession
   from pyspark.sql.functions import col, when
   # This script expects 1 command-line argument:
   # 1. The destination BigQuery table path in format 'dataset.table'
   if len(sys.argv) != 2:
   print("Usage: customer\_dq.py <bq\_dataset\_table>")
   sys.exit(-1)
   # Assign command-line argument to variable
   bq\_dataset\_table = sys.argv[1]
   # Lab variables are substituted here when the lab runs
   bq\_project = "{{{project\_0.project\_id|Project\_ID}}}"
   gcs\_source\_path = f"gs://{bq\_project}-main-bucket/source/customer\_contacts\_1000.csv"
   gcs\_dlq\_path = f"gs://{bq\_project}-dlq-bucket/errors/"
   # Initialize a new Spark Session
   spark = SparkSession.builder.appName("Customer DQ Check").getOrCreate()
   # Step 1: Read the source CSV data from the GCS bucket
   df = spark.read.option("header", "true").option("inferSchema", "true").csv(gcs\_source\_path)
   # Step 2: Define the Data Quality rules
   # Rule 1: The 'id' column must not be null.
   dq\_rule\_id = col("id").isNotNull()
   # Rule 2: The 'email' column must not be null and must match a valid email format regex.
   email\_regex = r"^[a-zA-Z0-9.\_%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
   dq\_rule\_email = col("email").isNotNull().\_\_and\_\_(col("email").rlike(email\_regex))
   # Step 3: Apply rules and split the DataFrame into clean and error records
   df\_with\_dq = df.withColumn("dq\_passed", when(dq\_rule\_id.\_\_and\_\_(dq\_rule\_email), True).otherwise(False))
   clean\_df = df\_with\_dq.filter(col("dq\_passed") == True).drop("dq\_passed")
   error\_df = df\_with\_dq.filter(col("dq\_passed") == False).drop("dq\_passed")
   # Step 4: Write the clean records to the specified BigQuery table
   # The BigQuery

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `2902611e743de475` | Provenance: `extracted_page`

connector requires a temporary GCS bucket NAME.
   temp\_gcs\_bucket\_name = f"{bq\_project}-main-bucket"
   clean\_df.write \
   .format("bigquery") \
   .option("table", bq\_dataset\_table) \
   .option("temporaryGcsBucket", temp\_gcs\_bucket\_name) \
   .option("project", bq\_project) \
   .mode("overwrite") \
   .save()
   # Step 5: Write the error records to the DLQ bucket in GCS as a single CSV file
   error\_df.repartition(1).write \
   .option("header", "true") \
   .mode("overwrite") \
   .csv(gcs\_dlq\_path)
   # Stop the Spark session
   spark.stop()

**Critical Note** Ensure the final line of the script is `spark.stop()`. Delete anything that is below it, such as `</bq_dataset_table>`.

3. Press **CTRL+X**, then **Y**, and then **Enter** to save and exit `nano`.
4. Upload your new PySpark script to the main Cloud Storage bucket.

# The command below uploads the script to a 'scripts' folder in the main data bucket
   gcloud storage cp customer\_dq.py gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/scripts/

Click **Check my progress** to verify your performed task.

Prepare the PySpark Data Quality Script.

## Task 4. Configure and Run the Batch Pipeline

With the script uploaded, you can now configure and submit the job to Serverless for Apache Spark.

### Execute the Spark job

1.  Set the following environment variables in **Cloud Shell**. These variables create shortcuts to the resources provisioned by Terraform.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `b06bb7c42d83065a` | Provenance: `extracted_page`

# The name for the final table in BigQuery
export BQ\_TABLE="valid\_customers"
# The BigQuery table path in 'dataset.table' format
export BQ\_DATASET\_TABLE="customer\_data\_clean.${BQ\_TABLE}"
# The path to the 1000-record source CSV file
export GCS\_SOURCE\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/source/customer\_contacts\_1000.csv"
# The GCS path where error records will be written
export GCS\_DLQ\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-dlq-bucket/errors/"
# The GCS path to the PySpark script you just uploaded
export PYSPARK\_SCRIPT\_PATH="gs://{{{project\_0.project\_id|Project\_ID}}}-main-bucket/scripts/customer\_dq.py"
# The full URI of the custom subnet created by Terraform
export SUBNET\_URI="projects/{{{project\_0.project\_id |PROJECT\_ID}}}/regions/{{{project\_0.default\_region |REGION}}}/subnetworks/spark-subnet"

2. Review the command below before running it. It submits your script as a batch job and passes your environment variables as arguments.

- `--subnet`: This flag is critical. It tells the job to run within the secure, custom `spark-subnet` created by Terraform, which is a security best practice.
   - `--deps-bucket`: This flag specifies a GCS bucket for staging job dependencies.
   - `--`: This double-dash separates the `gcloud` command's flags from the arguments that will be passed directly to your PySpark script.
3. Run the command to submit the job:

gcloud dataproc batches submit pyspark $PYSPARK\_SCRIPT\_PATH \
   --version=2.1 \
   --batch="customer-dq-job-$(date +%s)" \
   --region={{{project\_0.default\_region |REGION}}} \
   --subnet=$SUBNET\_URI \
   --deps-bucket=gs://{{{project\_0.project\_id |PROJECT\_ID}}}-main-bucket \
   -- \
   $BQ\_DATASET\_TABLE

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `5c3e72b7df49bd20` | Provenance: `extracted_page`

**Note:** The job will take 3-5 minutes to complete. You can monitor its progress in the Google Cloud Console by navigating to **Managed Apache Spark > Serverless > Batches**.

Click **Check my progress** to verify your performed task.

Run the Batch Pipeline.

## Task 5. Verify the Clean Data in BigQuery

Now that the pipeline has run, verify that only the clean records were loaded into BigQuery.

### Query the results table

1. In **Cloud Shell**, run a query to count the clean records in the BigQuery table. The count should be approximately 800.

bq query \
   --use\_legacy\_sql=false \
   'SELECT count(\*) as total\_clean\_records FROM `customer\_data\_clean.valid\_customers`;'
2. To view a sample of the clean data, run the following command. The output will show records that all have valid IDs and email formats.

bq query \
   --use\_legacy\_sql=false \
   'SELECT \* FROM `customer\_data\_clean.valid\_customers` LIMIT 10;'

Click **Check my progress** to verify your performed task.

Verify the Data in BigQuery.

## Task 6. Review the Invalid Records in the DLQ

Finally, verify that the records that failed the data quality checks were correctly routed to the DLQ bucket for later analysis.

### Inspect the error files via Cloud Shell

1. In **Cloud Shell**, view a sample of the invalid records in the DLQ bucket. The `head -n 11` command will show the header row plus the first 10 error records.

gcloud storage cat gs://{{{project\_0.project\_id |PROJECT\_ID}}}-dlq-bucket/errors/\*.csv | head -n 11
2. The command should return a sample of the approximately 200 records that failed validation. You will see rows with missing IDs or malformed emails.

Example output:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967479/labs/592810
ID: `9660b75b648e15e3` | Provenance: `extracted_page`

id,first\_name,last\_name,email
   ,Isabella,Smith,<REDACTED\_EMAIL>
   12,Michael,Johnson,
   21,Sophia,Williams,sophia.williams@example

### (Optional) Inspect the error files via the console

You can also view the error file directly in the Google Cloud Console:

1. In the **Navigation Menu** (☰), go to **Cloud Storage > Buckets**.
2. Click on the name of the bucket ending in **-dlq-bucket**.
3. Navigate into the `errors/` folder.
4. Click on the name of the `.csv` file to open and view its contents in the browser.

---

## Congratulations!

You have successfully built and tested a production-grade, batch data quality pipeline!

In this lab, you wrote a custom PySpark job to validate and process a file from Cloud Storage, loaded the clean results into a BigQuery table, and routed the invalid records to a DLQ bucket, all within a pre-provisioned, secure network environment. This pattern is a foundational component of modern, reliable data platforms.

### Next steps / Learn more

- Learn more about the BigQuery Connector for Spark in the official [Google Cloud documentation](https://cloud.google.com/dataproc/docs/concepts/connectors/bigquery).
- Discover pre-built solutions for common data tasks in the [Managed Service for Spark Templates GitHub repository](https://github.com/GoogleCloudPlatform/dataproc-templates).

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `71d8f0863d3c41bc` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348

#### Checkpoints

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn to set up IAM permissions and use private IP addresses for your Datafow jobs.

### Objectives

- Use IAM permissions that affect whether a job can be launched.
- Use Private IP addresses for your Dataflow jobs.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `c7baa3604b96ba58` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a Cloud Storage bucket

1. In Cloud Shell, to set up your variables, run the following command:

PROJECT=`gcloud config list --format 'value(core.project)'`
   USER\_EMAIL=`gcloud config list account --format "value(core.account)"`
   REGION={{{ project\_0.default\_region | "REGION" }}}
2. Create a Cloud Storage bucket:

gcloud storage buckets create gs://$PROJECT --project=$PROJECT

Click **Check my progress** to verify the objective.
Create a Cloud Storage bucket.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `915758ce4c3c2b78` | Provenance: `extracted_page`

## Task 2. Launch a Dataflow job

In this task, you try to run a Dataflow job. It will initially fail because of the lack of IAM permissions. After you assign the required role, the job runs successfully.

1. Firstly, verify the IAM roles associated with the account:

gcloud projects get-iam-policy $PROJECT \
   --format='table(bindings.role)' \
   --flatten="bindings[].members" \
   --filter="bindings.members:$USER\_EMAIL"
2. Attempt to launch a Dataflow job:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs

This will fail as expected because of missing IAM permissions.

3. Add the Dataflow Admin role to the user account:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/dataflow.admin
4. Launch the Dataflow job again:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs
5. On the Google Cloud console title bar, type **Dataflow** in the Search field, then click **Dataflow** in the **Products & Pages** section.

Please wait for about 5 minutes for your job to complete before you proceed.

Click **Check my progress** to verify the objective.
Launch a Dataflow job.

## Task 3. Launch in private IPs

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `0b9128c6f6f72b85` | Provenance: `extracted_page`

In this task, you first try to launch a Dataflow job with the **--disable-public-ips** directive. It will fail in the first attempt because the network does not have Private Google Access (PGA) turned on. You configure PGA and re-run the command to launch the job.

1. In Cloud Shell, to launch a Dataflow job using the **--disable-public-ips** directive, run the following command:
   gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips

This job will fail as expected because PGA is not turned on.

2. To verify, go to the **Google Cloud console**, on the **Navigation menu**, click **Dataflow > Jobs**, and notice that job2 failed.
3. Click on **job2**, then scroll to the bottom to click on "SHOW" next to *Logs* to see the cause of error.
4. In Cloud Shell, run the following commands to give the user the required role to enable PGA, and then enable PGA:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/compute.networkAdmin
   gcloud compute networks subnets update default \
   --region=$REGION \
   --enable-private-ip-google-access
5. Repeat step 1:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `4a7b8c161f514258` | Provenance: `extracted_page`

gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips
6. In the **Google Cloud console**, on the **Navigation menu**, click **Compute Engine > VM Instances**, and notice that the VM launched has no external IP address.

**Note:** The VM instance will be deleted once the job status will change to succeeded.

Click **Check my progress** to verify the objective.
Launch in Private IPs.

## Congratulations!

This concludes the lab. In the lab, you used the correct IAM roles to launch a Dataflow job. Next, you changed the subnet to Private Google Access and launched the VMs that do not use an external IP address as part of your Dataflow job.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967583/labs/520348
ID: `9c8d212bdb69f748` | Provenance: `extracted_page`

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `3d2a2c087e419f72` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613

#### Checkpoints

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

Prerequisites:

- Basic familiarity with Java.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `68f673868a286fee` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `2b06e0ab45b1c0e6` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `d43a79921591067e` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `53b0f3e65fb82d41` | Provenance: `extracted_page`

Apache Beam is an open source, advanced, unified and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis..

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 1\_Basic\_ETL/labs
export BASE\_DIR=$(pwd)

#### Modifying the pom.xml file

Before you can begin editing the actual pipeline code, you need to add in necessary dependencies.

1. Add the following dependencies to your `pom.xml` file, which is located in `1_Basic_ETL/labs` , inside the dependencies tag:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `9d2e8364b6ea15d0` | Provenance: `extracted_page`

<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-core</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-direct-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-io-google-cloud-platform</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-google-cloud-dataflow-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-extensions-google-cloud-platform-core</artifactId>
<version>${beam.version}</version>
</dependency>

2. A `<beam.version>` tag has already been added in the `pom.xml` to indicate which version of Beam to install.
3. Save the file.
4. Lastly, download these dependencies for use in your pipeline:

# Download dependencies listed in pom.xml
mvn clean dependency:resolve

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the shell to clone a repository containing scripts for generating synthetic web server logs:

# Change to the directory containing the relevant code
cd $BASE\_DIR/../..
# Create GCS buckets and BQ dataset
source create\_batch\_sinks.sh
# Run a script to generate a batch of web server log events
bash generate\_batch\_events.sh
# Examine some sample events
head events.json

The script creates a file called `events.json` containing lines resembling the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `00baa8bb6d2f7a89` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://<YOUR-PROJECT-ID>/events.json`.

2. Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

1. Open up `MyPipeline.java` in your IDE, which can be found in `1_Basic_ETL/labs/src/main/java/com/mypackage/pipeline`. Make sure the following packages are imported:

import com.google.gson.Gson;
import org.apache.beam.runners.dataflow.options.DataflowPipelineOptions;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.PipelineResult;
import org.apache.beam.sdk.io.TextIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.schemas.JavaFieldSchema;
import org.apache.beam.sdk.schemas.annotations.DefaultSchema;
import org.apache.beam.sdk.transforms.DoFn;
import org.apache.beam.sdk.transforms.ParDo;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `f879d068dbcc97d0` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/Pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/PipelineOptions.html) object and the final line of the method runs the pipeline.

Pipeline pipeline = Pipeline.create(options);
// Do stuff
pipeline.run();

All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html). To create your pipeline’s initial `PCollection`, apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.

There are two kinds of root transforms in the Beam SDKs: Read and Create. Read transforms read data from an external source, such as a text file or a database table. Create transforms create a `PCollection` from an in-memory `java.util.Collection` and are especially useful for testing.

The following example code shows how to apply a `TextIO.Read` root transform to read data from a text file. The transform is applied to a `Pipeline` object p, and returns a pipeline data set in the form of a `PCollection<String>`. "ReadLines" is your name for the transform, which will be helpful later when working with larger pipelines:

PCollection<String> lines = pipeline.apply("ReadLines", TextIO.read().from("gs://path/to/input.txt"));

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `5ccc829b6fe77894` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called “input” and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [TextIO.read()](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/TextIO.html) transform.
5. Add any appropriate import statements to the top of `MyPipeline.java`, in this case `import org.apache.beam.sdk.values.PCollection;`

## Task 3. Run your pipeline to verify that it works

- Return to the terminal and return to `$BASE_DIR` folder and execute the `mvn compile exec:java` command:

cd $BASE\_DIR
# Set up environment variables
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME}
**Note:** In Case build fails, run the command: **mvn clean install**

At the moment, your pipeline doesn’t actually do anything; it simply reads in data. However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Adding in a transformation

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `c98a814f587df255` | Provenance: `extracted_page`

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/PTransform.html) class. At runtime, these operations will be performed on a number of independent workers. The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Final Output PCollection] = [Initial Input PCollection].apply([First Transform])
.apply([Second Transform])
.apply([Third Transform]);

For this task, use a new sort of transform: [a ParDo](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/ParDo.html). `ParDo` is a Beam transform for generic parallel processing. The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

`ParDo` is useful for a variety of common data processing operations, including:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6db8e14b67b18197` | Provenance: `extracted_page`

- Filtering a data set. You can use `ParDo` to consider each element in a `PCollection` and either output that element to a new collection, or discard it.
- Formatting or type-converting each element in a data set. If your input `PCollection` contains elements that are of a different type or format than you want, you can use `ParDo` to perform a conversion on each element and output the result to a new `PCollection`.
- Extracting parts of each element in a data set. If you have a `PCollection` of records with multiple fields, for example, you can use a `ParDo` to parse out just the fields you want to consider into a new `PCollection`.
- Performing computations on each element in a data set. You can use `ParDo` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

1. To complete this task, write a `ParDo` transform that reads in a JSON string representing a single event, parses it using [Gson](https://github.com/google/gson), and outputs the custom object returned by Gson.

`ParDo` functions can be implemented in two ways, either inline or as a static class. Write inline `ParDo` functions like this:

pCollection.apply(ParDo.of(new DoFn<T1, T2>() {
@ProcessElement
public void processElement(@Element T1 i, OutputReceiver<T2> r) {
// Do something
r.output(0);
}
}));

Alternatively, they can be implemented as static classes that extend [DoFn](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/DoFn.html). This allows them to be more easily integrated with testing frameworks:

static class MyDoFn extends DoFn<T1, T2> {
@ProcessElement
public void processElement(@Element T1 json, OutputReceiver<T2> r) throws Exception {
// Do something
r.output(0);
}
}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6bc7ba109c37925e` | Provenance: `extracted_page`

And then, within the pipeline itself:

[Initial Input PCollection].apply(ParDo.of(new MyDoFn());

2. In order to use `Gson`, you will need to create an inner class inside of `MyPipeline`. To take advantage of Beam Schemas, add the @DefaultSchema annotation. More on that later. Here’s an example of how to use `Gson`:

// Elsewhere
@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
String field2;
}
// Within the DoFn
Gson gson = new Gson();
MyClass myClass = gson.fromJson(jsonString, MyClass.class);

3. Name your inner class `CommmonLog`. To construct this inner class with the right state variables, refer to the sample JSON above: the class should have one state variable for every key in the incoming JSON, and this variable should agree in type and name with the value and key.
4. Use `String` for the "timestamp" for now, `Long` for "INTEGER" (BigQuery Integer is INT64), `Double` for "FLOAT" (BigQuery FLOAT is FLOAT64), and match the following BigQuery schema:

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

## Task 5. Writing to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a `CommonLog` for each element. The next step is to write these `CommonLog` objects into a BigQuery table.

While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script.

You can examine the dataset:

# Examine dataset
bq ls
# No tables yet
bq ls logs

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `62f43e49e1363279` | Provenance: `extracted_page`

To output your pipeline’s final `PCollection`s, you apply a Write transform to that `PCollection`. Write transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use Write to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `TextIO.Write` transform to write a `PCollection` of String to a text file:

PCollection<String> pCollection = ...;
pCollection.apply("WriteMyFile", TextIO.write().to("gs://path/to/output"));

1. In this case, instead of using `TextIO.write()`, use [BigQueryIO.write()](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html).

This function requires a number of things to be specified, including the specific table to write to, the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform [*will* create tables that don't exist](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.CreateDisposition.html#CREATE_IF_NEEDED) and [*won't* write to a non-empty table](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.WriteDisposition.html#WRITE_EMPTY).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `c9efd0f2d17b0140` | Provenance: `extracted_page`

Since the addition of Beam Schemas to the SDK, you can instruct the transform to infer the table schema from the object passed to it using `.useBeamSchema()` and by marking the input type. Alternatively, you can explicitly provide the schema with `.withSchema()` but would need to build a BigQuery TableSchema object to pass. Because you annotated the `CommonLog` class with `@DefaultSchema(JavaFieldSchema.class)`, each transform is aware of the names and types of the fields in the object, including `BigQueryIO.write()`.

2. Examine the various alternatives in the ['Writing' section of BigQueryIO](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html). In this case, since you annotated your `CommonLog` object, utilize `.useBeamSchema()`, and target `<YOUR-PROJECT-ID>:logs.logs` table like this:

pCollection.apply(BigQueryIO.<MyObject>write()
.to("my-project:output\_dataset.output\_table")
.useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
);
**Note:** WRITE\_TRUNCATE will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. WRITE\_APPEND or WRITE\_EMPTY are safer.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `6f8186b49b361f52` | Provenance: `extracted_page`

The set of all available types in Beam Schemas can be found in the [Schema. FieldType](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/schemas/Schema.FieldType.html) documentation. All the possible BigQuery datatypes in [Standard SQL](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types) that can be used can be found in the [setType](https://developers.google.com/resources/api-libraries/documentation/bigquery/v2/java/latest/com/google/api/services/bigquery/model/TableFieldSchema.html#setType-java.lang.String-) documentation and if you're curious, inspect the Beam Schema to BigQuery [conversion](https://github.com/apache/beam/blob/2bd3c5c0860846d47218b2d8715dc84e2161bdcc/sdks/java/io/google-cloud-platform/src/main/java/org/apache/beam/sdk/io/gcp/bigquery/BigQueryUtils.java#L424).

## Task 6. Run your pipeline

Return to the terminal, change the value of the `RUNNER` environment variable to `DataflowRunner` and run your pipeline using the same command as earlier. Once it has started, navigate to the [Dataflow](https://console.cloud.google.com/dataflow) product page and note the arrangement of your pipeline. If you gave your transforms names, they will be displayed. Clicking on each one will reveal in real time the number of elements being processed each second.

The overall shape should be a single path, starting with the Read transform and ending with the Write transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `ecea31f3d7ab9d1a` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export PIPELINE\_FOLDER=gs://${PROJECT\_ID}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER}"

- Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `1fc6828fe07b9578` | Provenance: `extracted_page`

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would allow you also to pipelines to run.

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Creating a JSON schema file

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `69ae787d766af5eb` | Provenance: `extracted_page`

While you didn't have to pass a `TableSchema` object to the `BigQueryIO.writeTableRows()` transform since you utilized `.usedBeamSchema()` , you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Open up the terminal and navigate back to the main directory. Run the following command to grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra sed commands are to build a full JSON object that DataFlow will expect.

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Writing a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

To complete this task, use the IDE to create a `.js` file with the contents below and then copy it to Google Cloud Storage.

1. Copy the function below to its own `transform.js` file in the 1\_Basic\_ETL/ folder:

function transform(line) {
return line;
}

2. Then run the following to copy the file to Google Cloud Storage:

cd 1\_Basic\_ETL/
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Writing a JavaScript User-Defined Function

## Task 3. Running a Dataflow Template

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `a3a89ac912e8b138` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a job name for your Dataflow job.
4. For **Regional endpoint** select  region.
5. Under Dataflow template, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section - NOT the Streaming section.
6. For **Cloud Storage input path**, enter the path to `events.json` in the form `gs://<YOUR-PROJECT-ID>/events.json`
7. For **Cloud Storage location of your BigQuery schema file**, write the path to your schema.json file, in the form `gs://<YOUR-PROJECT-ID>/schema.json`
8. For **BigQuery output table**, enter `<myprojectid>:logs.logs`
9. For **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
10. For **Temporary location**, enter a second new folder within this same bucket.
11. Leave **Encryption** at **Google-managed key**.
12. Click to open **Optional Prameters**.
13. For **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js` , in the form `gs://<YOUR-PROJECT-ID>/transform.js`
14. For **Javascript UDF name**, enter `transform`
15. Click the **Run job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `16ac8d2ae667a4be` | Provenance: `extracted_page`

1. Recall the [code for the Dataflow Template](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) you just used.
2. Scroll down to the main method. The code should look familiar to the pipeline you authored!

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `d07acb47718fabad` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
- It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L142) transform.
- The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L144) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
- The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L148) uses a library function to convert the JSON into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L344).
- The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L151) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible. It also is using

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607613
ID: `02f4ffae23df1348` | Provenance: `extracted_page`

an explicitally set schema, vs one inferred from Beam schema using `.useBeamSchema()` as you did.

3. Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `2dee7c2f654fb87f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614

#### Checkpoints

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn how to:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

**Prerequisites:**

- Basic familiarity with Python.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `aeb125a37be862e3` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `c5dbb2d0a5c2dd71` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f5881e3f04d57003` | Provenance: `extracted_page`

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

### Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

Apache Beam is an open source, advanced, unified, and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `30d44728eec0457e` | Provenance: `extracted_page`

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis.

#### Open the appropriate lab

- Return to the terminal in your IDE, and copy and paste the following command:

cd 1\_Basic\_ETL/lab
export BASE\_DIR=$(pwd)

#### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal, create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the terminal to clone a repository containing scripts for generating synthetic web server logs:

cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
bash generate\_batch\_events.sh
head events.json

The script creates a file called `events.json` containing lines resembling the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `410aa639ae808e36` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

2. In another browser tab, navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, you can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

1. In your file explorer, navigate to the lab folder `1_Basic_ETL/lab` and click **my\_pipeline.py**. This will open the file in an editor panel. Make sure the following packages are imported:

import argparse
import time
import logging
import json
import apache\_beam as beam
from apache\_beam.options.pipeline\_options import GoogleCloudOptions
from apache\_beam.options.pipeline\_options import PipelineOptions
from apache\_beam.options.pipeline\_options import StandardOptions
from apache\_beam.runners import DataflowRunner, DirectRunner
from apache\_beam.options.pipeline\_options import WorkerOptions

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `ebee009a1b91b5c0` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) object and the final line of the method runs the pipeline:

options = PipelineOptions()
# Set options
p = beam.Pipeline(options=options)
# Do stuff
p.run()

- All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pvalue.html). To create your pipeline’s initial `PCollection`, you will need to apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.
- There are two kinds of root transforms in the Beam SDKs: **Read** and **Create**. **Read** transforms read data from an external source, such as a text file or a database table. **Create** transforms create a `PCollection` from an in-memory `list` and are especially useful for testing.

The following example code shows how to apply a `ReadFromText` root transform to read data from a text file. The transform is applied to a `Pipeline` object, `p`, and returns a pipeline dataset in the form of a `PCollection[str]` (using notation coming from [parameterized type hints](https://beam.apache.org/documentation/sdks/python-type-safety/#parameterized-type-hints)). *"ReadLines"* is your name for the transform, which will be helpful later when working with larger pipelines.

lines = p | "ReadLines" >> beam.io.ReadFromText("gs://path/to/input.txt")

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f15b78344e678d5e` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called *“input”* and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [`textio.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) transform.
5. Add any appropriate import statements to the top of `my_pipeline.py`.
6. To save your work, click on **File** and select **Save** in the top navigation menu.

## Task 3. Run your pipeline to verify that it works

- Return to the terminal, and return to the `$BASE_DIR` folder and execute the following commands. Be sure to set the `PROJECT_ID` environment variable before running the pipeline:

cd $BASE\_DIR
# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DirectRunner \
--machine\_type=e2-standard-2

At the moment, your pipeline doesn’t actually do anything; it simply reads in data.

However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Google Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Add in a transformation

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `02264b9c0c244ad7` | Provenance: `extracted_page`

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.ptransform.html#apache_beam.transforms.ptransform.PTransform) class. At runtime, these operations will be performed on a number of independent workers.

The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, represented by the pipe operator `|` in Python, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Output\_PCollection] = ([Input\_PCollection] | [First Transform]
| [Second Transform]
| [Third Transform])

For this task, you will use a new sort of transform, [a ParDo](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.ParDo). `ParDo` is a Beam transform for generic parallel processing.

The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `902b26ff0d4f8874` | Provenance: `extracted_page`

`ParDo` is useful for a variety of common data processing operations, however there are special `PTransform`s in Python to make the process simpler, including:

- **Filtering a dataset.** You can use `Filter` to consider each element in a `PCollection` and either output that element to a new `PCollection`, or discard it depending on the output of a Python callable which returns a boolean value.
- **Formatting or type-converting each element in a dataset.** If your input `PCollection` contains elements that are of a different type or format than you want, you can use `Map` to perform a conversion on each element and output the result to a new `PCollection`.
- **Extracting parts of each element in a dataset.** If you have a `PCollection` of records with multiple fields, for example, you can also use `Map` or `FlatMap` to parse out just the fields you want to consider into a new `PCollection`.
- **Performing computations on each element in a dataset.** You can use `ParDo`, `Map`, or `FlatMap` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

To complete this task, you need to write a `Map` transform that reads in a JSON string representing a single event, parses it using the Python [`json` package](https://docs.python.org/3/library/json.html), and outputs the dictionary returned by `json.loads`.

`Map` functions can be implemented in two ways, either *inline* or via a *predefined callable*. You write inline `Map` functions like this:

p | beam.Map(lambda x : something(x))

Alternatively, `beam.Map` can be used with a Python callable defined earlier in the script:

def something(x):
y = # Do something!
return y
p | beam.Map(something)

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `bc515dcaf96084a2` | Provenance: `extracted_page`

If you need more flexibility, than `beam.Map` (and other lightweight `DoFn`s) offers, then you can implement `ParDo` with custom `DoFn`s that subclass [DoFn](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.DoFn). This allows them to be more easily integrated with testing frameworks.

class MyDoFn(beam.DoFn):
def process(self, element):
output = #Do Something!
yield output
p | beam.ParDo(MyDoFn())

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 5. Write to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a Python dictionary for each element. The next step is to write these objects into a BigQuery table.

1. While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script. You can examine the dataset using the following code:

# Examine dataset
bq ls
# No tables yet
bq ls logs

To output your pipeline’s final `PCollection`s, you apply a *Write* transform to that `PCollection`. *Write* transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use *Write* to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `WriteToText` transform to write a `PCollection` of string to a text file:

p | "WriteMyFile" >> beam.io.WriteToText("gs://path/to/output")

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `df8cecd6cdcd1b79` | Provenance: `extracted_page`

2. In this case, instead of using `WriteToText`, use [`WriteToBigQuery`](https://beam.apache.org/releases/pydoc/2.9.0/apache_beam.io.gcp.bigquery.html).

This function requires a number of things to be specified, including the specific table to write to and the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform *will* create tables that don't exist and *won't* write to a non-empty table.

3. However, we do need to specify our schema. There are two ways to do this. We can specify the schema as a single string or in JSON format. For example, suppose our dictionary has three fields: name (of type `str`), ID (of type `int`) and balance (of type `float`). Then we can specify the schema in a single line:

table\_schema = 'name:STRING,id:INTEGER,balance:FLOAT'

Or specify it as JSON:

table\_schema = {
"fields": [
{
"name": "name",
"type": "STRING"
},
{
"name": "id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "balance",
"type": "FLOAT",
"mode": "REQUIRED"
}
]
}

In the first case (the single string), all fields are assumed to be `NULLABLE`. We can specify the mode if we use the JSON approach instead.

4. Once we have defined the table schema, then we can add the sink to our DAG:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `d6b4aaa9e7a2486b` | Provenance: `extracted_page`

p | 'WriteToBQ' >> beam.io.WriteToBigQuery(
'project:dataset.table',
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
**Note:** `WRITE_TRUNCATE` will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. `WRITE_APPEND` or `WRITE_EMPTY` are safer.

Remember to define the table schema **and** add the BigQuery sink to your pipeline. Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 6. Run your pipeline

1. Return to the terminal, and run your pipeline using almost the same command as earlier. However, now use the `DataflowRunner` to run the pipeline on Dataflow.

# Set up environment variables
cd $BASE\_DIR
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipelines
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--machine\_type=e2-standard-2

The overall shape should be a single path, starting with the `Read` transform and ending with the `Write` transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `4a37a94d5da61f2a` | Provenance: `extracted_page`

**Note:** 
If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to `DirectRunner` to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by `DirectRunner`.

2. Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if there were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would also allow you to run pipelines.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `b18cb9024a2fdce9` | Provenance: `extracted_page`

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Create a JSON schema file

Just like before, you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Return to the terminal in your IDE. Run the following commands to navigate back to the main directory, then grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra `sed` commands are to build a full JSON object that Dataflow will expect.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `a4bb0e47e44dea39` | Provenance: `extracted_page`

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Write a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

1. To complete this task, create a **New File** in the **dataflow\_python** folder in the file explorer of your IDE.
2. To create **New File**, click on **File >> New >> Text File**.
3. Rename the file name as **transform.js**, to rename the file name right click on it.
4. Open **transform.js file** in the editor panel, click on the file to open it.
5. Copy the function below to the transform.js file and save it:

function transform(line) {
return line;
}

6. Then run the following to copy the file to Google Cloud Storage:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Write a JavaScript user-defined function in Javascript file

## Task 3. Run a Dataflow Template

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `f11f026a5d120bac` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a Job name for your Dataflow job.
4. Under **Dataflow template**, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section, NOT the Streaming section.
5. Under **Cloud Storage Input File**, enter the path to `events.json` in the form
6. Under **Cloud Storage location of your BigQuery schema file**, write the path to your `schema.json` file, in the form
7. Under **BigQuery output table**, enter
8. Under **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
9. Under **Temporary location**, enter a second new folder within this same bucket.
10. Leave **Encryption** at **Google-managed encryption key**.
11. Click to open **Optional Prameters**.
12. Under **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js`, in the form
13. Under **JavaScript UDF name**, enter `transform`.
14. Uncheck **Use default machine type**.
15. Under **General purpose**, choose the following:

Series: **E2**   
    Machine type: **e2-standard-2 (2 vCPU, 8 GB memory)**
16. Click **Run Job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

The code for the Dataflow Template you just used is located in this [TextIOToBigQuery](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) guide.

- Scroll down to the main method. The code should look familiar to the pipeline you authored!

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `6c49670c5b41a7a7` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
  - It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) transform.
  - The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
  - The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L103) uses a library function to convert the Json into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L324).
  - The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L106) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607614
ID: `5a9062aed99f9e10` | Provenance: `extracted_page`

Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `f258906a38410d2e` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620

#### Checkpoints

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

Basic familiarity with Java.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `e133fedf65ba2131` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `fc8c62c8dc301400` | Provenance: `extracted_page`

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `77a6b9f0b5fdd6c2` | Provenance: `extracted_page`

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Part 1: Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 1. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 3\_Batch\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `80bae03cf7a70262` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://my-project-id/events.json`.

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click *Check my progress* to verify the objective.
Generate synthetic data

## Task 2. Sum pageviews per user

1. Open up `BatchUserTrafficPipeline.java` in your IDE, which can be found in `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing.

2. The next step in the pipeline is to aggregate the events by each unique `user_id` and count pagviews for each. Any easy way to do this on `Rows` or objects with a Beam schema is to use the `Group.byFieldNames()` transform and then perform some aggregations on the resulting group. For example:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `414da509e24dba4e` | Provenance: `extracted_page`

purchases.apply(Group.<MyObject>byFieldNames("userId", "address"));

will return a PCollection of rows with two fields, "key" and "values". The "key" field is itself a `Row` with schema `<userID:STRING, address:STRING>` representing every unique combination of `userID` and `address`. The "values" field is of type `ITERABLE[ROW[MyObject]]` containing all of the objects in that unique group.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING, streetAddress:STRING} |
| values | ITERABLE[ROW[Purchase]] |

3. This is most useful when you can perform aggregate calculations on this grouping and name the resulting fields, like so:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"));

This returns a "key" "value" `Row`, as opposed to "values" plural.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING} |
| value | ROW{numPurchases: INT64, totalSpendCents: INT64, largestPurchases: INT64} |

The [Sum](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Sum.html) and [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html) transforms are perfect for this use. Sum and Count are examples of [Combine](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Combine.html) transforms that can act on groups of data.

**Note:** In this example you could aggregate on any of the fields for `Count.combineFn()`, or even on the wildcard field `*`, as this transform is simply counting how many elements are in the entire group.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `8a956bbe1427579a` | Provenance: `extracted_page`

4. The next step in the pipeline is to aggregate events by user\_id, sum the pageviews, and also calculate some additional aggregations on num\_bytes, for example total user bytes.

To complete this task, add another transform to the pipeline which groups the events by `user_id` and then performs the relevant aggregations. Keep in mind the input, the CombineFns to use, and how you name the output fields.

## Task 3. Flatten the schema

At this point, your new transform is returning a `PCollection` with schema `<Key,Value>` as already mentioned. If you run your pipeline as is, it will be written to BigQuery as two nested [RECORDS](https://cloud.google.com/bigquery/docs/nested-repeated), even though there is essentially only one row of values in each.

1. You can avoid this by adding a `Select` transform like the following:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"))
.apply(Select.fieldNames("key.userId", "value.numPurchases", "value.totalSpendCents", "value.largestPurchases")

This will retain the relevant field names in the new flattened Schema, and remove "key" and "value".

2. To complete this task, add a `Select` Transform to flatten the schema of your new row.

**Note:** Remember to change the object hint in `BigQueryIO.<CommonLog>write()` to `<Row>` if you haven't already.

## Task 4. Run your pipeline

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `ea2e753cb1423e59` | Provenance: `extracted_page`

- Return to Cloud Shell and execute the following command to run your pipeline using the Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchUserTrafficPipeline.java).

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchUserTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by user and running your pipeline

## Task 5. Verify results in BigQuery

1. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.
2. If you are curious, comment out your `Select` transform step and re-run the pipeline to see the resulting BigQuery schema.

## Part 2: Aggregating site traffic by minute

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `5662435a6f09d489` | Provenance: `extracted_page`

In this part of the lab, you create a new pipeline called BatchMinuteTraffic. BatchMinuteTraffic expands on the basic batch analysis principles used in BatchUserTraffic and, instead of aggregating by users across the entire batch, aggregates by when events occurred.

- In the IDE, open up the file `BatchMinuteTrafficPipeline.java` inside `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

## Task 1. Add timestamps to each element

An unbounded source provides a timestamp for each element. Depending on your unbounded source, you may need to configure how the timestamp is extracted from the raw data stream.

However, bounded sources (such as a file from TextIO, as is used in this pipeline) do not provide timestamps.

1. You can parse the timestamp field from each record and use the [WithTimestamps](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/WithTimestamps.html) transform to attach the timestamps to each element in your PCollection:

PCollection<MyClass> unstamped = ...;
PCollection<MyClass> stamped =
unstampedLogs.apply(WithTimestamps.of((MyClass m) -> org.joda.time.Instant.parse(m.getTimestamp())));

2. To complete this task, add a transform to the pipeline that adds timestamps to each element of the pipeline.

## Task 2. Window into one-minute windows

Windowing subdivides a `PCollection` according to the timestamps of its individual elements. Transforms that aggregate multiple elements, such as `GroupByKey` and Combine, work implicitly on a per-window basis — they process each `PCollection` as a succession of multiple, finite windows, though the entire collection itself may be of unbounded size.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `a700c3d5015d6364` | Provenance: `extracted_page`

You can define different kinds of windows to divide the elements of your `PCollection`. Beam provides several windowing functions, including:

- Fixed-time windows
- Sliding-time windows
- Per-session windows
- Single global window
- Calendar-based windows (not supported by the Beam SDK for Python)

In this lab, you use fixed-time windows. A fixed-time window represents a consistent duration, non-overlapping time interval of consistent duration in the data stream. Consider windows with a five-minute duration: all of the elements in your unbounded `PCollection` with timestamp values from 0:00:00 up to (but not including) 0:05:00 belong to the first window, elements with timestamp values from 0:05:00 up to (but not including) 0:10:00 belong to the second window, and so on.

1. Implement a fixed-time window with a one-second duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that windows elements into windows one minute long.

To learn more about other types of windowing, read [the section on window functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions) in the Apache Beam documentation.

## Task 3. Count events per window

Next, the pipeline needs to compute the number of events that occurred within each window. In the BatchUserTraffic pipeline, a Sum transform was used to sum per key. However, unlike in that pipeline, in this case the elements have been windowed and the desired computation needs to respect window boundaries.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `06aa5f2ef2f3f349` | Provenance: `extracted_page`

Despite this new constraint, the Combine transform is still appropriate. That’s because Combine transforms automatically respect window boundaries.

1. Refer to the documentation for [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) for how to add a new transform that counts the number of elements per window.

As of Beam 2.22, the best option to count elements of rows while windowing is to use `Combine.globally(Count.<T>combineFn()).withoutDefaults()` (that is, without using full-on SQL, which we will cover more in the next lab). This transform will output type `PCollection<Long>` which, you'll notice, is no longer using Beam schemas.

2. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) if you get stuck.

## Task 4. Convert back to a row and add timestamp

In order to write to BigQuery, each element needs to be converted back to a Row object with "pageviews" as a field and additional field called "minute". The idea is to use the boundary of each window as one field and the combined number of pageviews as the other.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `52e2ddf21c3139af` | Provenance: `extracted_page`

Thus far, the elements have always conformed to a Beam schema once converted from a JSON String to CommonLog object, and sometimes reverting back to Row object. The original schema was inferred from the CommonLog POJO via the `@DefaultSchema(JavaFieldSchema.class)` annotation and any subsequently added/deleted fields were specified in pipeline transforms. However, at this point in the pipline, as per the output of the Count transform, every element is of type Long. Therefore, a new Row object will need to be created from scratch.

1. Schemas can be created and registered manually as follows. This code would be added outside the main() method, similar to the `CommonLog` object definition:

// Define the schema for the records.
Schema appSchema =
Schema
.builder()
.addInt32Field("appId")
.addStringField("description")
.addDateTimeField("rowtime")
.build();

2. Subsequent `Row` objects of this schema could then be created in a PTransform, potentially based on inputs such as a `Long`, like:

Row row =
Row
.withSchema(appSchema)
.addValues(1, "Some cool app", new Date())
.build();

3. Usually Beam will require an indication of the new schema on the PTransform if the transform is creating a new row as opposed to mutating a previous one:

.apply().setRowSchema(appSchema)

More on creating versus inferring schemas in [Apache's Beam SQL walkthrough](https://beam.apache.org/documentation/dsls/sql/walkthrough/).

One other issue, at this point, is that the Count transform is only providing elements of type Long that no longer bear any sort of timestamp information.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `3ee15b0561b7b33a` | Provenance: `extracted_page`

In fact, however, they do, though not in so obvious a way. Apache Beam runners know by default how to supply the value for a number of additional parameters, including event timestamps, windows, and pipeline options; see [Apache's DoFn parameters documentation](https://beam.apache.org/documentation/programming-guide/#other-dofn-parameters) for a full list.

4. To complete this task, write a ParDo function that accepts elements of type Long and emits elements of type Row with schema type `pageViewsSchema`, which has been provided for you, and that has an additional input parameter of type [IntervalWindow](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/IntervalWindow.html). Use this additional parameter to create an instance of [Instant](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html), and use this to derive a string representation for the minute field":"

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.start().getMillis());
...
r.output(...);
}

## Task 5. Run the pipeline

- Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `6638da5b73dbcb2c` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchMinuteTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by minute and running the pipeline

## Task 6. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607620
ID: `d9ea84572dcfcdf7` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `42f449e8b27c962f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

**NOTE:** Lab level is **advanced** and skilled knowledge of python is required.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `12bedd744f366376` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

## Part A. Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Workbench instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform**, or else you can go to [Agent Platform Dashboard](https://console.cloud.google.com/agent-platform/dashboard?) and click on **Enable APIs > Enable**.
2. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
3. Click **Create New**.
4. **Configure the Instance**:

| **Name** | **Region** | **Zone** | **Advanced Options (Optional)** |
| --- | --- | --- | --- |
| lab-workbench |  |  | If needed, click "Advanced Options" for further customization (e.g., machine type, disk size) |

5. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `ced68765048ecf93` | Provenance: `extracted_page`

6. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.
7. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Enable Notebook API

1. In the terminal you just opened, run the following command to verify that the Notebook API is enabled.

gcloud services enable notebooks.googleapis.com

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `d6ea26b8fe097a4a` | Provenance: `extracted_page`

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 2. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE environment, run the following commands:

# Change directory into the lab
cd 3\_Batch\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `c6e5f670fb9a40f9` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 3. Sum page views per user

This task has two mini challenges. You can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

In the file explorer, navigate to below mentioned path and open the `batch_user_traffic_pipeline.py` file.

training-data-analyst/quests/dataflow\_python/3\_Batch\_Analytics/lab

### Mini Challenge - #TODO 1:

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing and are marked as `#TODOs`.

This is a data modeling task. In this step, you should consider, after you group all the log events by user, what information do you want to calculate for each one?

You need to define the structure (the schema) that will hold the results of your aggregation. You must look at the CommonLog class to see what fields are available to aggregate.

### How to solve it:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `d1d2700cf967b140` | Provenance: `extracted_page`

1. **Identify the Key:** The class name is `PerUserAggregation`, so the primary piece of information you need to keep is the `user_id`.
2. **Choose Metrics to Calculate:** What can you calculate from a user's collection of `CommonLog` entries?

- **A count:** How many times did the user access the server?
   - **A sum:** What is the total number of bytes (num\_bytes) they downloaded?
   - **A min/max:** What was their first and last activity timestamp?
3. For example:

user\_id: str
page\_views: int
...

### Mini Challenge - #TODO 2:

This is a technical requirement of the Apache Beam framework. The challenge is testing your knowledge of how Beam handles custom data types.

When Apache Beam runs a pipeline, it often needs to send data between different computers (called workers). To do this, it must **serialize** your Python object (like a `PerUserAggregation instance`) into a stream of bytes, send it over the network, and then **deserialize** it back into an object on the other side. A `Coder` is the object that tells Beam how to perform this serialization and deserialization.

If you don't tell Beam how to encode/decode your custom `PerUserAggregation` class, the pipeline will fail with an error.

### How to solve it:

The solution is right in the line above the `#TODOs`. Beam provides a `RowCoder` that works perfectly with NamedTuple classes. You simply need to register a `RowCoder` for your new PerUserAggregation class, just as it was done for `CommonLog`.

4. For example:

beam.coders.registry.register\_coder(PerUserAggregation, ...)

## Task 4. Run your pipeline

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `064ef9896edafe5f` | Provenance: `extracted_page`

Return to the Terminal and execute the following command to run your pipeline using the Cloud Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

- In below code snippet, replace `ENTER_REGION_ID` and `ENTER_ZONE_ID` field as per the table below

| **Region** | **Zone** |  |
| --- | --- | --- |
|  |  |  |

- Replace the regional and zonal values as per your lab specifications.

# 1. Set all environment variables
export GCE\_METADATA\_MTLS\_MODE=none
export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export ZONE=ENTER\_ZONE\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export MACHINE\_TYPE=e2-standard-2
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
# 2. Double-check the input file exists
# This command should NOT return an error.
echo "Verifying input file exists at ${INPUT\_PATH}..."
gcloud storage ls ${INPUT\_PATH}
# 3. Execute the pipeline script
echo "Running the Dataflow pipeline..."
python3 batch\_user\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--worker\_machine\_type=${MACHINE\_TYPE} \
--worker\_zone=${ZONE} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_path=${INPUT\_PATH} \
--table\_name=${TABLE\_NAME}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `3e8e8be0ce248038` | Provenance: `extracted_page`

- You can check your submitted job in the [Dataflow Dashboard](https://console.cloud.google.com/dataflow/jobs?)
- Once job status is successful, let's verify results in BigQuery. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by user and running your pipeline

## Part B. Aggregating site traffic by minute

In this part of the lab, you create a new pipeline called `batch_minute_traffic`. It expands on the basic batch analysis principles used in `batch_user_traffic` and, instead of aggregating by users across the entire batch, aggregates by when events occurred. There are again multiple `#TODOs` which basically you need to fix or can take help from the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py)

In the IDE, navigate to below path and open the file `batch_minute_traffic_pipeline.py`.

3\_Batch\_Analytics/lab

**Note:** Before start working with the main script(batch\_minute\_traffic\_pipeline.py), make sure you go through the two helper files **pipeline\_utils.py** and **setup.py**. To run our dataflow jobs, we will take help of these helper files as pipeline\_utils holds custom Python logic (classes and functions) in a separate module that can be packaged and sent to remote Dataflow workers. Whereas, setup.py acts as the instruction manual for Dataflow, telling it exactly how to bundle your pipeline\_utils.py file into a proper package to be installed on every worker.

## Task 5. Add timestamps to each element

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `8e7cd328ba9c9559` | Provenance: `extracted_page`

These `#TODOs` items guide you through building a classic time-series aggregation pipeline in Apache Beam. Each one represents a core concept in batch and stream processing.
The goal of this pipeline is to process a JSON file of web events (events.json), count how many events occurred every minute, and write these minute-by-minute counts to a BigQuery table.

The pipeline flow looks like this:
`Read Text` -> `Parse to CommonLog` -> `TODOs` -> `Write to BigQuery`

The `#TODOs` are the core concept of the pipeline, where the actual aggregation logic happens.

### Mini Challenge - #TODO 1:

You have a collection of CommonLog objects. The next step in the pipeline is to group these events by time (WindowByMinute). Apache Beam cannot do this unless it knows the **event time** for each piece of data. Your challenge is to tell Beam how to find this timestamp within your `CommonLog` object.

### How to solve it:

1. The `add_timestamp` function (defined in pipeline\_utils.py) parses the timestamp string from each log record and attaches it to the element as a proper Beam timestamp, which is required for windowing.
2. For Example:

| 'AddEventTimestamp' >> beam.Map(...)

## Task 6. Window into one-minute windows

Let's move to second task of the script where we transform groups elements as per the challenge.

### Mini Challenge - #TODO 2:

3. This transform groups elements into fixed-size, non-overlapping windows of 60 seconds (one minute) based on their event timestamps.
4. For Example:

| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(...))

5. To learn more about other types of windowing, read the Apache Beam documentation [Section 8.2. Provided windowing functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `b1c4f47135be9550` | Provenance: `extracted_page`

## Task 7. Count events per window

Let's move to the third task of the script where we count events per window.

### Mini Challenge - #TODO 3:

6. This combiner counts the number of elements within each one-minute window. Use `.without_defaults()` to make sure that no output is generated for empty windows.
7. For Example:

| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn())...()

8. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) if you get stuck.

## Task 8. Convert back to a row and add timestamp

Let's move to the final task of the script where we convert back to a row and add timestamp

### Mini Challenge - #TODO 4:

9. The `GetTimestampFn` (defined in pipeline\_utils.py) takes the integer count for each window and formats it into a dictionary, adding the window's start time as a string to match the BigQuery schema.
10. To complete this task, write a `ParDo function` that accepts elements of type int, passes in the additional parameter to access window information. Note that the timestamp field in the BigQuery table schema is a STRING, so you will have to convert the timestamp to a string.
11. For Example:

| "AddWindowTimestamp" >> beam.ParDo(...())
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
table\_name,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)

## Task 9. Run the pipeline

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `02584a0f3594c4b7` | Provenance: `extracted_page`

Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally. For now, we run the pipeline using `Dataflow`.

- Replace the regional and zonal values as per your lab specifications.

| **Region** |  |  |
| --- | --- | --- |
|  |  |  |

export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export MACHINE\_TYPE=e2-standard-2
pip install "apache-beam[dill]"
python3 batch\_minute\_traffic\_pipeline.py \
--project ${PROJECT\_ID} \
--region ${REGION} \
--worker\_machine\_type ${MACHINE\_TYPE} \
--staging\_location ${PIPELINE\_FOLDER}/staging \
--temp\_location ${PIPELINE\_FOLDER}/temp \
--runner ${RUNNER} \
--input\_path ${INPUT\_PATH} \
--table\_name ${TABLE\_NAME} \
--setup\_file ./setup.py

## Task 10. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by minute and running the pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607621
ID: `4192d508c6142801` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b46c23aefbdfec3c` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622

#### Checkpoints

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to BatchMinuteTrafficPipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `37aad7367b61c1ed` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `029afafa616128c7` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `f81ab2c364521f91` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 5\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

#### Set up the data environment

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `e73276b67d0f7b7e` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In previous labs, you used [TextIO.read()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.html) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `5b64635b1ee1b980` | Provenance: `extracted_page`

To read from Pub/Sub using Apache Beam’s IO connectors, open the file `StreamingMinuteTrafficPipeline.java` and add a transform to the pipeline that uses the [PubsubIO.readStrings()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.html#readStrings--) function. This function returns an instance of [PubsubIO.Read](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html), which has a method for specifying the source topic as well as the [timestamp attribute](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html#withTimestampAttribute-java.lang.String-). Note that there is already a command-line option for the Pub/Sub topic name. Set the timestamp attribute to “timestamp”, which corresponds to an attribute that will be added to each Pub/Sub message. In the event that message publication time is sufficient, this step would be unnecessary.

**Note:** Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e. late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload.You can see the client code generating the messages you'll use in [Github](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `cae00473176ed494` | Provenance: `extracted_page`

To complete this task, add a transform that reads from the Pub/Sub topic specified by the `inputTopic` command-line parameter. Then, use the provided `DoFn`, `JsonToCommonLog`, to convert each JSON string into a `CommonLog` instance. Collect the results from this transform into a `PCollection` of `CommonLog` instances.

## Task 2. Window the data

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/5_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java) if you get stuck.

### Window into one-minute windows

1. Implement a fixed-time window with a one-minute duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `windowDuration` seconds long, with `windowDuration` as another command-line parameter.

## Task 3. Aggregate the data

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b260403701160971` | Provenance: `extracted_page`

In the previous lab, you used the [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) transform to count the number of events per window. Do the same here.

### Count events per window

1. To count the number of events within a non-global window, you can write code like the following:

PCollection<Long> counts = pColl.apply("CountPerWindow",
Combine.globally(Count.<MyClass>combineFn()).withoutDefaults());

2. As before, you would need to convert back from the `<Long>` value to a `<Row>` value and extract the timestamp as follows:

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.end().getMillis());
Row row = Row.withSchema(appSchema)
.addValues(.......)
.build()
...
r.output(...);
}

3. Remember to indicate the schema for serialization purposes as such:

apply().setRowSchema(appSchema)

4. To complete this task, pass the windowed `PCollection` as input to a transform that counts the number of events per window.
5. Add an additional transform to convert the results back to a PCollection of `Row`s with the schema `pageviewsSchema` that has been provided for you.

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `d83d807e71d25058` | Provenance: `extracted_page`

This task makes use of code that has been provided.

To complete this task:

1. Create a new command-line parameter called `aggregateTableName` for the table intended to house aggregated data.
2. Add a transform, as before, that writes to BigQuery and uses `.useBeamSchema()`.

**Note:** When in a streaming context, `BigQueryIO.write()` does not support `WriteDisposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

#### BigQuery insertion method

`BigQueryIO.Write` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing).

In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via `.withMethod()`, and also set the frequency with `.withTriggeringFrequency(org.joda.time.Duration)`.

Refer to the [BigQueryIO.Write.Method documentation](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.Method.html) to learn more.

rowsPCollection.apply("WriteToBQ",
BigQueryIO.<Row>write().to(myTableName).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_APPEND)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

### Write raw data to BigQuery

To complete this task:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `8ae70a4419db5cd5` | Provenance: `extracted_page`

1. Find the command-line parameter for the name of the table intended to house the raw data.
2. Examine the pipeline branch that has been authored for you already. It is capturing processing time in addition to the event time.

## Task 5. Run your pipeline

1. To run your pipeline, construct a command resembling the example below:

**Note:** It may need to be modified to reflect the names of any command-line options that you have included.

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--workerMachineType=e2-standard-2 \
--workerDiskType=compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--aggregateTableName=${AGGREGATE\_TABLE\_NAME} \
--rawTableName=${RAW\_TABLE\_NAME}"

2. Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `68b51056b2b528a8` | Provenance: `extracted_page`

**Note:** There is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate, then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the logs.minute\_traffic table with something like the following query:

SELECT minute, pageviews
FROM `logs.windowed\_traffic`
ORDER BY minute ASC

You should see that the number of pageviews hovered around 100 views a minute.

Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

2. Now, enter the following query:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `9c536cf0b6bc7a9f` | Provenance: `extracted_page`

SELECT
UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(processing\_timestamp) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(event\_timestamp)) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Data Studio, a lightweight data visualization and BI engine.

3. To enable Data Studio:

- Visit [Data Studio](https://datastudio.google.com).
- Click **Create** in the upper left.
- Click **Report**.
- In the Account Setup screen, enter **Country** and **Company** name.
- Accept the Data Studio Terms of Service and click **Continue**.
- Select **No** for receiving **Tips and recommendations, Product announcements** and **Market research**.
- Click **Continue**.
- Return to the BigQuery UI.

4. In the BigQuery UI, click on the **Open in** button and choose **Data Studio**.

This will open a new window.

5. Select the existing bar chart. In the right-hand panel, change the chart type to **scatter chart**.
6. In the **Setup** column of the panel on the right-hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `33b9fe07acf219b3` | Provenance: `extracted_page`

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Data Studio window.
2. Then, to turn on lag, return to the window containing IDE Terminal.
3. Next, stop the running script using `CTRL+C` in the Terminal.
4. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Data Studio view as before.

The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## End your lab

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607622
ID: `b8667625204d3288` | Provenance: `extracted_page`

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `599dca0095e00e36` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623

#### Checkpoints

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to batch\_minute\_traffic\_pipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `a7d69ca1ae709084` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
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

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `593c87bea85ab4ad` | Provenance: `extracted_page`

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

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `2bee7e47ae11fd9a` | Provenance: `extracted_page`

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

### Open the appropriate lab

- In your terminal, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 5\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `3c874eb5df638306` | Provenance: `extracted_page`

3. Finally, grant the `dataflow.worker` role to the Compute Engine default service account:

PROJECT\_ID=$(gcloud config get-value project)
export PROJECT\_NUMBER=$(gcloud projects list --filter="$PROJECT\_ID" --format="value(PROJECT\_NUMBER)")
export serviceAccount=""$PROJECT\_NUMBER"-compute@developer.gserviceaccount.com"

4. In the Cloud Console, navigate to **IAM & ADMIN > IAM**, click on **Edit principal** icon for `Compute Engine default service account`.
5. Add **Dataflow Worker** as another role and click **Save**.

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In the previous labs, you used [`beam.io.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

1. In the file explorer, navigate to `training-data-analyst/quest/dataflow_python/5_Streaming_Analytics/lab/` and open the `streaming_minute_traffic_pipeline.py` file.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `c232f7d588b176c1` | Provenance: `extracted_page`

- To read from Pub/Sub using Apache Beam’s IO connectors, add a transform to the pipeline which uses the [`beam.io.ReadFromPubSub()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.pubsub.html?highlight=pubsub#apache_beam.io.gcp.pubsub.ReadFromPubSub) class. This class has attributes for specifying the source topic as well as the `timestamp_attribute`. By default, this attribute is set to the message publishing time.

**Note:** 
Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e., late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload. You can see the [client code generating the messages you'll use here](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

To complete this task:

- Add a transform that reads from the Pub/Sub topic specified by the `input_topic` command-line parameter.
- Then, use the provided function, `parse_json` with `beam.Map` to convert each JSON string into a `CommonLog` instance.
- Collect the results from this transform into a `PCollection` of `CommonLog` instances using `with_output_types()`.

2. In the first `#TODO`, add the following code:

beam.io.ReadFromPubSub(input\_topic)

## Task 2. Window the data

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `230fb5cd8f63033b` | Provenance: `extracted_page`

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/5_Streaming_Analytics/solution/streaming_minute_traffic_pipeline.py) if you get stuck.

### Window into one-minute windows

To complete this task:

1. Add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `window_duration` seconds long, with `window_duration` as another command-line parameter.
2. Use the following code to add a transform to your pipeline that windows elements into one-minute windows:

"WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60))

## Task 3. Aggregate the data

In the previous lab, you used the [`CountCombineFn()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.combiners.html#apache_beam.transforms.combiners.Count) combiner to count the number of events per window. Do the same here.

### Count events per window

To complete this task:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `08214595a8140b23` | Provenance: `extracted_page`

1. Pass the windowed `PCollection` as input to a transform that counts the number of events per window.
2. After this, use the provided `DoFn`, `GetTimestampFn`, with `beam.ParDo` to include the window start timestamp.
3. Use the following code to add a transform to your pipeline that counts the number of events per window:

"CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

To complete this task:

- Create a new command-line parameter called `agg_table_name` for the table intended to house aggregated data.
- Add a transfrom as before that writes to BigQuery.

**Note:** 
When in a streaming context, `beam.io.WriteToBigQuery()` does not support `write_disposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

### BigQuery insertion method

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `4e971dbf75519ee3` | Provenance: `extracted_page`

`beam.io.WriteToBigQuery` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing). In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via the `method` keyword argument, and also set the frequency with the `triggering_frequency` keyword argument. Learn more from the [Write data to BigQuery section of the apache\_beam.io.gcp.bigquery module documentation](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.bigquery.html#apache_beam.io.gcp.bigquery.WriteToBigQuery).

- Use the following code to add a transform to your pipeline that writes aggregated data to the BigQuery table.

'WriteAggToBQ' >> beam.io.WriteToBigQuery(
agg\_table\_name,
schema=agg\_table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_APPEND
)

## Task 5. Run your pipeline

- Return to the terminal and execute the following code to run your pipeline:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `86cce003a254d56c` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--agg\_table\_name=${AGGREGATE\_TABLE\_NAME} \
--raw\_table\_name=${RAW\_TABLE\_NAME}
**Note:** If you get a Dataflow pipeline failed error saying that it is unable to open the `pipeline.py` file, run the pipeline again and it should run with no issues.

Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors. Note that there is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `ac014d809517ce0f` | Provenance: `extracted_page`

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate. Then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the `logs.minute_traffic` table with the following query:

SELECT timestamp, page\_views
FROM `logs.windowed\_traffic`
ORDER BY timestamp ASC

You should see that the number of pageviews hovered around 100 views a minute.

2. Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

3. Now, enter the following query:

SELECT
UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(TIMESTAMP(processing\_timestamp)) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(TIMESTAMP(event\_timestamp))) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Looker Studio, a lightweight data visualization and BI engine.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `2295b48d4a2ea1a0` | Provenance: `extracted_page`

4. To enable Looker Studio:

- Visit [Looker Studio](https://lookerstudio.google.com/).
- Click **Create** in the upper left.
- Click **Report**.
- Select **Country** name and enter a **Company** name. Check the checkbox to acknowledge you have read and agree to the Looker Studio Additional Terms, then click **Continue**.
- Select "No" to all options, then click **Continue**.
- Return to the BigQuery UI.

5. In the BigQuery UI, click on the **Open in** dropdown and choose **Looker Studio**.

This will open a new window.

6. Click **Get Started**.

Notice that default visualizations are created for the data.

7. To remove the default visualizations, right-click on each, and select **Delete**.
8. Click **Add a chart** on the top menu bar.
9. Select the **Scatter chart** type.
10. In the **Data** column of the panel on the right hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `b5fd4d7f36a92c11` | Provenance: `extracted_page`

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Looker Studio window.
2. Then, to turn on lag, return to the terminal and stop the running script using `CTRL+C`.
3. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Looker Studio view as before. The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607623
ID: `a8146e4b2654ebe0` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `13ebc13621e1aedb` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab you:

- Implement a pipeline that has branches
- Filter data before writing
- Handle data as a `<Row>` object
- Add custom command line parameters to a pipeline

### Prerequisites

Basic familiarity with Java

In the previous lab, you created a basic extract-transform-load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure though. In this lab, you build a more sophisticated, non-sequential pipeline.

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery.

In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very-low-cost highly durable storage service, Coldline storage in Google Cloud Storage.

## Setup and requirements

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `d2c68ba3e2500599` | Provenance: `extracted_page`

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `bb231535d087e2b7` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `32cf7d8d8157dc7b` | Provenance: `extracted_page`

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

### Multiple transforms process the same PCollection

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `555f03afc4426489` | Provenance: `extracted_page`

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.
One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections.

[PCollection1] = [Initial Input PCollection].apply([A Transform])
[PCollection2] = [Initial Input PCollection].apply([A Different Transform])

### Implementing a branching pipeline

If you get stuck in this or later sections, refer to [the solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- Create a new terminal in your IDE environment if you haven't already, and then copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Setup the data environment

1. Open up `MyPipeline.java` in your IDE, which can be found in `2_Branching_Pipelines/labs/src/main/java/com/mypackage/pipeline`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `f8826708a1db308a` | Provenance: `extracted_page`

pipeline.apply("ReadFromGCS", TextIO.read().from(input))
.apply("ParseJson", ParDo.of(new JsonToCommonLog()))
.apply("WriteToBQ",
BigQueryIO.<CommonLog>write().to(output).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [TextIO.write()](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/io/TextIO.Write.html) before each element is converted from Json to `<CommonLog>`.

If you get stuck in this or later sections, refer to the solution, which can be found in the [training-data-analyst file](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java)

### First, why schemas?

Schemas provide us a type-system for Beam records that is independent of any specific programming-language type. There might be multiple Java classes that all have the same schema (for example a Protocol-Buffer class or a POJO class), and Beam will allow us to seamlessly convert between these types. Schemas also provide a simple way to reason about types across different programming-language APIs.

A PCollection with a schema does not need to have a Coder specified, as Beam knows how to encode and decode Schema rows. Beam uses a special coder to encode schema types. Before the introduction of the Schema API, Beam would have to know how to encode all objects in the pipeline.

## Task 2. Filter data by field

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `49b266ca75d38f48` | Provenance: `extracted_page`

At the moment, the new pipeline doesn’t actually consume less resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data. The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data needs to be sent to BigQuery.

Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary.

While you could write a `DoFn` that transforms each object and only returns a subset of the fields, Apache Beam provides a rich variety of [relational transforms](https://beam.apache.org/documentation/programming-guide/#using-schemas) for `PCollection`s that have a schema. The fact that each record is composed of named fields allows for simple and readable aggregations that reference fields by name, similar to the aggregations in a SQL expression.

`Select` and `DropFields` are two of these transforms:

PCollection<MyClass> pCollection = ...;
pCollection.apply("SelectUserState", Select.fieldNames("state")));

PCollection<MyClass> pCollection = ...;
pCollection.apply("DropPII", DropFields.fields("ssn", "state"));

**Important:** Each of these examples will return `PCollection<Row>` instead of `PCollection<MyClass>`. The `Row` class can support any schema and can be considered a generic schematized object. Any `PCollection` with a schema can be cast as a `PCollection` of rows.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `b752003f54225a7c` | Provenance: `extracted_page`

Both of the above transforms will not return a full `CommonLog` object, since fields are being removed, and the transform will thus revert to returning a `Row`. While you could create a new named schema or register an intermediate POJO schema, it's easier to just use `Row` for the time being.

- To complete this task, add the following imports and change the set of fields that are saved in BigQuery so that only those analysts intend to use are sent by adding one of these transforms to the pipeline.

import org.apache.beam.sdk.values.Row;
import org.apache.beam.sdk.schemas.transforms.Select;
import org.apache.beam.sdk.schemas.transforms.DropFields;

**Remember:** If you already have the BigQueryIO.`<CommonLog>`write() method chained, you will need to change it to `<Row>` because of the new type.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. The previous task demonstrated one method: using a Schema Transform. In this implementation, you filtered out parts of each element, resulting in a new `Row` object with a schema and a subset of the fields remaining. You can just as easily be used to filter out entire elements, as in the example below:

purchases.apply(Filter.<MyObject>create()
.whereFieldName(“costCents”, (Long c) -> c > 100 \* 20)
.whereFieldName(“shippingAddress.country”, (String c) -> c.equals(“de”));
**Note:** This Filter transform, org.apache.beam.sdk.schemas.transforms.Filter, is not to be confused with the older, non-schema Filter Function org.apache.beam.sdk.transforms.Filter

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `cc82d51c29a43cf5` | Provenance: `extracted_page`

- To complete this task, first, add the below import statements to your code and then add a Filter transform to the pipeline. You may filter on whatever criteria you wish. You may need to add type hints to your lambda function, i.e. (Integer c) -> c > 100.

import org.apache.beam.sdk.schemas.transforms.Filter;

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* json file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

The pipeline currently uses a `PipelineOptionsFactory` to generate an instance of a custom class called Options, but this class doesn’t change anything from the `PipelineOptions` class, so it is effectively an instance of `PipelineOptions`:

public interface Options extends PipelineOptions {
}
public static void main(String[] args) {
Options options = PipelineOptionsFactory.fromArgs(args).withValidation().as(Options.class);
run(options);
}

The [PipelineOptions](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/options/PipelineOptions.html) class interprets command-line arguments that follow the format:

--<option>=<value>

However, it is a small set of predefined parameters; you can see the get- functions [here](https://beam.apache.org/releases/javadoc/2.12.0/index.html?org/apache/beam/runners/dataflow/options/DataflowPipelineOptions.html).

To add a custom parameter, do two things.

1. First, add a state variable to the Options class, as in the example below:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `c24cfef58e37b362` | Provenance: `extracted_page`

public interface Options extends PipelineOptions {
@Description("My custom command line argument.")
@Default.String("DEFAULT")
String getMyCustomOption();
void setMyCustomOption(String myCustomOption);
}

2. Second, register your interface with `PipelineOptionsFactory` inside the main() method and then pass the interface when creating the `PipelineOptions` object. When you register your interface with `PipelineOptionsFactory`, the --help can find your custom options interface and add it to the output of the --help command. `PipelineOptionsFactory` will also validate that your custom options are compatible with all other registered options.

The following example code shows how to register your custom options interface with `PipelineOptionsFactory`:

PipelineOptionsFactory.register(Options.class);
Options options = PipelineOptionsFactory.fromArgs(args)
.withValidation()
.as(Options.class);

3. To access a command-line parameter in code, simply call the parameter’s get function:

String myCustomOption = option.getMyCustomOption();

4. To complete this task, first add the following import statements and then add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name and update the pipeline code to access those parameters instead of constants.

import org.apache.beam.sdk.options.Default;
import org.apache.beam.sdk.options.Description;

## Task 5. Add NULLABLE fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then a resulting BigQuery table with a schema that reflects this.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `3efe9caf404cbb68` | Provenance: `extracted_page`

Javax notations can be added to your Class definition, which are then incorporated into the Apache Beam schema like this:

@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
@javax.annotation.Nullable String field2;
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the class definition.

## Task 6. Run your pipeline from the command line

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}"

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `5ef536162b4d7a59` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click *Check my progress* to verify the objective.
Run your pipeline from the command line

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607638
ID: `3b5197945027c26d` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `d5392fd35a54fd05` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Implement a pipeline that has branches.
- Filter data before writing.
- Add custom command-line parameters to a pipeline.

Prerequisites:

- Basic familiarity with Python.

In the previous lab, you created a basic Extract-Transform-Load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure, though. In this lab, you build a more sophisticated, non-sequential pipeline.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `8dc0fd7fbbb7ca09` | Provenance: `extracted_page`

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery. In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very low-cost, highly durable storage service: Coldline storage in Google Cloud Storage.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `96ea476dc6635516` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `91622373ddcdff9d` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Multiple transforms process the same PCollection

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `6f1ca1236197ebc0` | Provenance: `extracted_page`

One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections:

[PCollection1] = [Initial Input PCollection] | [A Transform]
[PCollection2] = [Initial Input PCollection] | [A Different Transform]

## Implementing a branching pipeline

If you get stuck in this or later sections, the solution is available from the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- In the terminal in your IDE environment, and run the following commands:

# Change directory into the lab
cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal in your IDE environment, run the commands below create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `7d34df30ae20d5e5` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

1. Open up `my_pipeline.py` in your IDE, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/labs/`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

(p
| 'ReadFromGCS' >> beam.io.ReadFromText(input)
| 'ParseJson' >> beam.Map(parse\_json)
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
output,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
)

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [`textio.WriteToText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.WriteToText) before each element is converted from `json` to `dict`.

If you get stuck in this or later sections, refer to the solution, which can be found on the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Filter data by field

At the moment, the new pipeline doesn’t actually consume fewer resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `4f190682734c9e6a` | Provenance: `extracted_page`

The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data necessarily need to be sent to BigQuery.

1. Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary. Since we have parsed the JSON elements into dictionaries, we can easily use the `pop` method to drop a field from within a Python callable:

def drop\_field(element):
element.pop('field\_name')
return element

2. To complete this task, use a Python callable with `beam.Map` to drop the field `user_agent`, which our analysts will not be using in BigQuery.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. Since we are working with a PCollection of Python dictionaries, the easiest manner will be to leverage a lambda (anonymous) function as our filter, a function returning a boolean value, with `beam.Filter`. For example:

purchases | beam.Filter(lambda element : element['cost\_cents'] > 20\*100)

- To complete this task, add a `beam.Filter` transform to the pipeline. You may filter on whatever criteria you wish, but as a suggestion, try eliminating rows where `num_bytes` is greater than or equal to 120.

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* JSON file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `194e1fcd8e67d231` | Provenance: `extracted_page`

Currently, we use an `ArgumentParser` to read in and parse command-line arguments. We then pass these arguments into the `PipelineOptions()` object we specify when creating our pipeline:

parser = argparse.ArgumentParser(description='...')
# Define and parse arguments
options = PipelineOptions()
# Set options values from options
p = beam.Pipeline(options=options)

The [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) is used to interpret the options being read by the `ArgumentParser`. To add a new command-line argument to the parser, we can use the syntax:

parser.add\_argument('--argument\_name', required=True, help='Argument description')

To access a command-line parameter in code, parse the arguments and refer to the field in the resulting dictionary:

opts = parser.parse\_args()
arg\_value = opts.arg\_name

- To complete this task, add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name, and update the pipeline code to access those parameters instead of constants.

## Task 5. Add nullable fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then for the resulting BigQuery table.

We can update the JSON BigQuery schema by adding a new property `mode` for a field we wish to be nullable:

{
"name": "field\_name",
"type": "STRING",
"mode": "NULLABLE"
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the BigQuery schema.

## Task 6. Run your pipeline from the command line

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `47ff242a666f342e` | Provenance: `extracted_page`

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline/pipeline\_output
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}
**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607639
ID: `d0a6529480133f09` | Provenance: `extracted_page`

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right-hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once the pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click **Check my progress** to verify the objective.
Run your pipeline from the command line

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `a534fa54864ff3ed` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654

#### Checkpoints

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
  1. Writing a composite transform for more modular code.
  2. Writing a transform that emits multiple outputs of different types.
  3. Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `55368056166b644c` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `be617f4fc4037976` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `f56061bcc9329555` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Lab part 1. Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

commonLogs
.apply("WindowCommonLogs",
Window.into(
FixedWindows.of(
Duration.standardMinutes(
options.getWindowDuration()))))
.apply("CountEventsPerWindow",
Combine.globally(
Count.<CommonLog>combineFn()).withoutDefaults());

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `2b72d42cbb7f2640` | Provenance: `extracted_page`

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `751d30d7d12412a8` | Provenance: `extracted_page`

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrive after this horizon are simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before.

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In your IDE, open `StreamingMinuteTrafficPipeline.java` which is located in `7_Advanced_Streaming_Analytics/labs/src/main/java/com/mypackage/pipeline`.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `d5a799232038800e` | Provenance: `extracted_page`

In Apache Beam, allowed lateness is set using the [withAllowedLateness()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Window.html) method, as in the example below:

PCollection<String> items = ...;
PCollection<String> windowed\_items = items.apply(
Window.<String>into(FixedWindows.of(Duration.standardMinutes(1)))
.withAllowedLateness(Duration.standardDays(1)));

2. To complete this task, examine the windowing transform and add a call to `.withAllowedLateness()`, passing in a valid `Duration` constructed from the appropriate command-line parameter. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

Pipeline designers also have discretion over when to emit preliminary results. For example, say that the watermark for the end of a window has not yet been reached but 75% of the expected data have already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when a trigger's conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `4c955a08372bc923` | Provenance: `extracted_page`

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a `PCollection` by invoking the method `.triggering()` on the result of your `Window.into()` transform. Window.triggering() accepts a [trigger](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Trigger.html) as its argument. Apache Beam comes with a number of provided triggers:

- [AfterWatermark](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterWatermark.html) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterProcessingTime.html) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterPane](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterPane.html) for firing off a property of the elements in the current pane, such as the number of elements that have been assigned to the current pane.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `13f73ed187f4c042` | Provenance: `extracted_page`

This code sample sets a time-based trigger for a `PCollection` which emits results one minute after the first element in that window has been processed. The last line in the code sample, `.discardingFiredPanes()`, sets the window’s accumulation mode:

PCollection<String> pc = ...;
pc.apply(Window.<String>into(FixedWindows.of(1, TimeUnit.MINUTES))
.triggering(AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardMinutes(1))
.discardingFiredPanes());

- To complete this task, add a call to `Window.triggering()` inside the windowing transform, passing in a valid `Trigger`. When designing your trigger, keep in mind this use case, in which data are windowed into one-minute windows and data can arrive late.

If you want an example of a trigger, take a look at the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/7_Advanced_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java).

## Lab part 2. Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the prior lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `30808606107cfc1e` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input for multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `73ac8d7bc8620c7e` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called [`PCollectionTuple`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html). A PCollectionTuple is an immutable tuple of heterogeneously typed [`PCollection`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html), "keyed" by [`TupleTag`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/TupleTag.html).

Here is an example of a `PCollectionTuple` being instantiated with two different types of PCollections. Then, those `PCollection` are retrieved using the [`PCollectionTuple.get()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html#get-org.apache.beam.sdk.values.TupleTag) method:

PCollection<String> pc1 = ...;
PCollection<Integer> pc2 = ...;
TupleTag<String> tag1 = new TupleTag<>();
TupleTag<Integer> tag2 = new TupleTag<>();
PCollectionTuple pcs =
PCollectionTuple.of(tag1, pc1)
.and(tag2, pc2);
PCollection<Integer> pcX = pcs.get(tag1);
PCollection<String> pcY = pcs.get(tag2);

To use this method in the context of a `PTransform,` you can write code like the following example, which assigns a `TupleTag` to an element based on its contents:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `de481c02134c5f5e` | Provenance: `extracted_page`

final TupleTag<String> aTag = new TupleTag<String>(){};
final TupleTag<String> bTag = new TupleTag<String>(){};
PCollectionTuple mixedCollection =
input.apply(ParDo
.of(new DoFn<String, String>() {
@ProcessElement
public void processElement(ProcessContext c) {
if (c.element().startsWith("A")) {
// Emit to main output, which is the output with tag aTag.
c.output(c.element());
} else if(c.element().startsWith("B")) {
// Emit to output with tag bTag.
c.output(bTag, c.element());
}
}
})
// Specify main output. In this example, it is the output
// with tag startsWithATag.
.withOutputTags(aTag,
// Specify the output with tag bTag, as a TupleTagList.
TupleTagList.of(bTag)));
// Get subset of the output with tag bTag.
mixedCollection.get(aTag).apply(...);
// Get subset of the output with tag startsWithBTag.
mixedCollection.get(bTag).apply(...);

- To complete this task, declare two `TupleTag` constants at the top of the class, and change the `JsonToCommonLog` transform so that it returns a `PCollectionTuple` and tags unparsed elements with one tag and parsed elements with the other. Instead of an `if/then/else` block, use a `try/catch` statement.

## Task 2. Make code more modular with a composite transform

Transforms can have a nested structure, where a complex transform performs multiple simpler transforms (such as more than one `ParDo`, `Combine`, `GroupByKey`, or even other composite transforms). These transforms are called composite transforms. Nesting multiple transforms inside a single composite transform can make your code more modular and easier to understand.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `7e8a3348aca26b1e` | Provenance: `extracted_page`

1. To create your own composite transform, create a subclass of the `PTransform` class and override the expand method to specify the actual processing logic. For the `PTransform` class type parameters, you pass the `PCollection` types that your transform takes as input, and produces as output.

The following code sample shows how to declare a `PTransform` that accepts a `PCollection` of strings for input, and outputs a `PCollection` of integers:

#TODO: JsonToRow

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
...
}

2. Within your `PTransform` subclass, you’ll need to override the expand method. The expand method is where you add the processing logic for the `PTransform`. Your override of the expand method must accept the appropriate type of input `PCollection` as a parameter, and specify the output `PCollection` as the return value.

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
@Override
public PCollection<Integer> expand(PCollection<String>) {
...
// transform logic goes here
...
}
}

3. To invoke your transform, use [`PCollection.apply()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html#apply-java.lang.String-org.apache.beam.sdk.transforms.PTransform-) on the `PCollection` and pass an instance of the composite transform:

PCollection<Integer> i = stringPColl.apply("CompositeTransform", new MyCompositeTransform());

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `8f595cda958e77f0` | Provenance: `extracted_page`

4. To complete this task, take the `JsonToCommonLog` transform that you just modified and convert it into a composite transform. Note that this will cause an issue with the current write transform, which expects instances of `CommonLog`. Save the results of the composite transform in a new `PCollectionTuple` and use `.get()` to retrieve the `PCollection` that the write transform expects.

## Task 3. Write malformed data for later analysis

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using [`TextIO.write()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html). However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `594be279ae3a9d1d` | Provenance: `extracted_page`

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pCollection.apply("FireEvery10s",
Window.<String>configure()
.triggering(Repeatedly.forever(
AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardSeconds(10))))
.discardingFiredPanes())

Once you’ve set a `Trigger`, you need to modify the call to `TextIO.write()` to perform the writes. When writing downstream of a windowing transform, chain a call to [`withWindowedWrites()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html#withWindowedWrites) and specify a number of shards so that writing can be done in parallel:

fixedWindowedItems.apply(
"WriteWindowedPCollection",
TextIO
.write()
.to("gs://path/to/somewhere")
.withWindowedWrites()
.withNumShards(NUM\_SHARDS));

- To complete this task, create a new transform using `.get()` on the `PCollectionTuple` to retrieve the malformed data. Use your judgment and knowledge of triggers to set appropriate firing conditions for this trigger.

## Task 4. Run your pipeline

1. To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `3a0362054c65ffe8` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--allowedLateness=${ALLOWED\_LATENESS} \
--outputTableName=${OUTPUT\_TABLE\_NAME} \
--deadletterBucket=${DEADLETTER\_BUCKET}"

The code for this quest includes a script for publishing JSON events using Pub/Sub.

2. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

**Note:** The `true` flag adds late events to the stream.

bash generate\_streaming\_events.sh true

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 5. Test your pipeline

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `8cb255f28980b911` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages** tab and then click on the **Publish Message** button.
4. On the following page, enter a message to be published.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages.

5. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}/deadletter
gsutil ls $BUCKET
gsutil cat $BUCKET/\*/\*

Click *Check my progress* to verify the objective.
Test your pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607654
ID: `953feca86a3ef08b` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `4b0a5b8e6a1539fc` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
- Writing a composite transform for more modular code.
- Writing a transform that emits multiple outputs of different types.
- Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `f8acfa86c20ec6bc` | Provenance: `extracted_page`

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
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
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `b0b71c2c2efdd0ac` | Provenance: `extracted_page`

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

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `543af577411ff7e3` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `382dc831518dc784` | Provenance: `extracted_page`

parsed\_msgs
| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(window\_duration))
| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `bcf09a54b7201f0d` | Provenance: `extracted_page`

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrives after this horizon is simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `ca1e68feadba8a8e` | Provenance: `extracted_page`

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Install required dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../../
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In the file explorer, navigate to `training-data-analyst/quests/dataflow_python/7_Advanced_Streaming_Analytics/lab` and open the `streaming_minute_traffic_pipeline.py` file.

In Apache Beam, allowed lateness is set using the `allowed_lateness` keyword argument with the `AfterWatermark()` trigger within the `WindowInto` PTransform, as in the example below:

items = p | ...
Windowed\_items = items | beam.WindowInto(beam.window.FixedWindows(60), # 1 minute
trigger=AfterWatermark(),
allowed\_lateness=60\*60\*24) # 1 day

2. To complete this task, examine the windowing transform and allowed lateness defined by the command-line argument `allowed_lateness`. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `1a65ced98364becb` | Provenance: `extracted_page`

Pipeline designers also have discretion over when to emit preliminary results. In the previous step we used the AfterWatermark() trigger with a specified allowed lateness. For example, say that the watermark for the end of a window has not yet been reached, but 75% of the expected data has already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when the trigger’s conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a PCollection by setting the `trigger` keyword argument of your `WindowInto` PTransform. Apache Beam comes with a number of provided triggers:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `3d0594bc48fd3a70` | Provenance: `extracted_page`

- [AfterWatermark](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterWatermark) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/pydoc/2.2.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterCount](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing when the number of elements in the window reaches a certain count.

This code sample sets a time-based trigger for a PCollection that emits results one minute after the first element in that window has been processed. In the last line of the code sample, we set the window’s accumulation mode by defining the keyword argument `accumulation_mode` to `AccumulationMode.DISCARDING`:

items = p | ...
windowed\_items = items | beam.WindowInto(FixedWindows(60), # 1 minute
trigger=AfterProcessingTime(60),
accumulation\_mode=AccumulationMode.DISCARDING)

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `8e44a8b2cdc3270d` | Provenance: `extracted_page`

1. To complete this task, add the keyword argument `trigger` to `WindowInto` passing in the `AfterWatermark` trigger. When designing your trigger, keep in mind this use case, in which data is windowed into one-minute windows and data can arrive late. Also, as an argument to the AfterWatermark trigger, add a late trigger for every late element (within the allowed lateness).
   If you are stuck, take a look at the [solution](https://github.com/GoogleCloudPlatform//training-data-analyst/tree/master/quests/dataflow_python/7_Advanced_Streaming_Analytics/solution).
2. Fill out the following `#TODO` near line 113 to set trigger and accumulation mode:

trigger=AfterProcessingTime(120),
accumulation\_mode=AccumulationMode.DISCARDING)

3. Fill out the following `#TODO` near line 119 to set allowed lateness, trigger, and accumulation mode:

trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=int(allowed\_lateness),
accumulation\_mode=AccumulationMode.ACCUMULATING)

## Lab part 2: Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the previous lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `a77f5397864eb7c0` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input the multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `7b5fb29892e396cd` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called `TaggedOutput` to key the outputs of the DoFn with multiple (possibly heterogeneous) outputs.

Here is an example of `TaggedOutput` being used to tag different outputs from a DoFn. Those PCollections are then recovered using the `with_outputs()` method and referenced with the tag name specified in the `TaggedOutput`.

class ConvertToCommonLogFn(beam.DoFn):
def process(self, element):
try:
row = json.loads(element.decode('utf-8'))
yield beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))
except:
yield beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))
…
rows = (p | 'ReadFromPubSub' >> beam.io.ReadFromPubSub(input\_topic)
| 'ParseJson' >> beam.ParDo(ConvertToCommonLogFn()).with\_outputs('parsed\_row', 'unparsed\_row')
.with\_output\_types(CommonLog))
(rows.unparsed\_row | …
(rows.parsed\_row | …

To complete this task, declare two TaggedOutput returns in the `ConvertToCommonLogFn` class as above. In the `try` statement, return the parsed row as an instance of the `CommonLog` class, and in the `catch` statement return the unparsed (decoded) row.

1. Fill out the first `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))

2. Fill out the second `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))

## Task 2. Write malformed data for later analysis

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `af9c2182751da06d` | Provenance: `extracted_page`

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using `beam.io.WriteToText()`. However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pcollection | “FireEvery10s” >> WindowInto(FixedWindows(10)
trigger=AfterProcessingTime(10))
accumulation\_mode=AccumulationMode.DISCARDING

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `5599a0ae803ca5d2` | Provenance: `extracted_page`

Once you’ve set a Trigger, we will need to change the sink from `beam.io.WriteToText()` (which does not support streaming) to `beam.io.fileio.WriteToFiles()` to perform the writes. When writing downstream of a windowing transform, we specify a number of shards so that writing can be done in parallel:

windowed\_items = p | 'WriteWindowedPCollection' >> fileio.WriteToFiles("gs://path/to/somewhere",
shards=int(num\_shards),
max\_writers\_per\_bundle=0)

1. To complete this task, create a new transform using `rows.unparsed_row` as the input to retrieve the malformed data. Use a processing time trigger of 120 seconds for your fixed window of length 120 seconds with accumulation mode set to `AccumulationMode.DISCARDING`.
2. Fill out the `#TODO` to use `beam.fileio.WriteToFiles` to write out to GCS:

fileio.WriteToFiles(output\_path,shards=1,max\_writers\_per\_bundle=0)

## Task 3. Run your pipeline

To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `88adcd3aa938deb1` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export ZONE={{{project\_0.startup\_script.lab\_zone|Zone}}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--allowed\_lateness=${ALLOWED\_LATENESS} \
--table\_name=${OUTPUT\_TABLE\_NAME} \
--dead\_letter\_bucket=${DEADLETTER\_BUCKET} \
--worker\_disk\_type="compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard" \
--worker\_machine\_type=e2-standard-2 \
--allow\_unsafe\_triggers \
--setup\_file=./setup.py

The code for this quest includes a script for publishing JSON events using Pub/Sub. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

**Note:** The `true` flag adds late events to the stream.

cd /home/jupyter/training-data-analyst/quests/dataflow\_python/
bash generate\_streaming\_events.sh true

Click **Check my progress** to verify the objective.
Run your pipeline

## Task 4. Test your pipeline

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `5f05d33b8468c35a` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages**.
4. Click **Select a Cloud Pub/Sub Subscription to pull messages from\*** and select the my topic subscription from the dropdown.

**Note:** You may need to click refresh to see the subscription.

5. Click the **Publish Message** button.
6. On the following page, enter a message to be published, and then click **Publish**.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
gcloud storage ls $BUCKET/deadletter
gcloud storage cat $BUCKET/deadletter/\*

Click **Check my progress** to verify the objective.
Test your pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967652/labs/607655
ID: `943939dba508d41b` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `e0137f0b9bd1ea80` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234

#### Checkpoints

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

Create Alerting Policy

Check my progress

/ 10

Failure starting the pipeline on Dataflow

Check my progress

/ 10

Invalid Bigquery table

Check my progress

/ 10

Too Much Logging

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Create an alerting policy.
- Perform simple troubleshooting for pipelines.
- See how the Diagnostic and BQ tabs work.
- Explore the Error Reporting page.

### Prerequisites

Basic familiarity with Python.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `ea6e232d1de8f92e` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `84fb95aae5ba4e7b` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

## Task 1. Create virtual environment and install dependencies

1. Create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

## Task 2. Create alerting policy

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `6a3c6904597f945b` | Provenance: `extracted_page`

In this section, you will create an alert policy that gets triggered when the condition is met.

1. From the left navigation pane, navigate to **Monitoring** > **Alerting**.
2. On the Alerting page, click on **+ CREATE POLICY**.
3. Click on **Select a metric** dropdown and deselect **Active**.

a. Type **Dataflow Job** in filter by resource and metric name and click on **Dataflow Job > Job**. Select `Failed` and click **Apply**.

b. Set **Rolling windows** to 2 mins and **Rolling windows function** to `Sum`.

c. Click **Next**. Set **0** as your **Threshold value**.
4. Click on the **NEXT** button to go to the **Configure notifications and finalize alert** step.
5. On the form that loads, click on the **Notification Channels** drop-down menu, and click on **MANAGE NOTIFICATION CHANNELS**.

This opens a new window that lists the supported notification channel types.

6. Scroll down to the row that says **Email** and click on **ADD NEW** on the far right.

a. For **Email Address**, enter your personal email address.

**Note:** 
   The Google Skills student account email will not work as it is a temporary account.

b. For **Display Name**, enter `Qwiklabs Student`.

c. Click on **Save**. You can now close this window and go back to the previous **Create alerting policy** window.
7. Click on the refresh icon to the left of **MANAGE NOTIFICATION CHANNELS**.
8. Next, click on the **Notification Channels** drop-down menu again. This time you should see the display name of the student account you just added.
9. Check the checkbox to the left of the name **Qwiklabs Student** and click **OK**.
10. Enter `Failed Dataflow Job` as the **Alert Name** in the textbox.
11. Click **Next** again.
12. Review the alert and click **Create Policy**.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `bba8c05be200f0a5` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Create Alerting Policy

## Task 3. Failure starting the pipeline on Dataflow

1. Review the code for your pipeline below:

import argparse
import logging
import argparse, logging, os
import apache\_beam as beam
from apache\_beam.io import WriteToText
from apache\_beam.options.pipeline\_options import PipelineOptions
class ReadGBK(beam.DoFn):
def process(self, e):
k, elems = e
for v in elems:
logging.info(f"the element is {v}")
yield v
def run(argv=None):
parser = argparse.ArgumentParser()
parser.add\_argument(
'--output', dest='output', help='Output file to write results to.')
known\_args, pipeline\_args = parser.parse\_known\_args(argv)
read\_query = """(
SELECT
version,
block\_hash,
block\_number
FROM
`bugquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 1
LIMIT
1000000 )
UNION ALL (
SELECT
version,
block\_hash,
block\_number
FROM
`bigquery-public-data.crypto\_bitcoin.transactions`
WHERE
version = 2
LIMIT
1000 ) ;"""
p = beam.Pipeline(options=PipelineOptions(pipeline\_args))
(p
| 'Read from BigQuery' >> beam.io.ReadFromBigQuery(query=read\_query, use\_standard\_sql=True)
| "Add Hotkey" >> beam.Map(lambda elem: (elem["version"], elem))
| "Groupby" >> beam.GroupByKey()
| 'Print' >> beam.ParDo(ReadGBK())
| 'Sink' >> WriteToText(known\_args.output))
result = p.run()
if \_\_name\_\_ == '\_\_main\_\_':
logger = logging.getLogger().setLevel(logging.INFO)
run()

2. In **Cloud Shell**, open a new file named `my_pipeline.py`. Copy and paste the code from above into this file and save it, using your preferred text editor (the example below refers to Vim):

vi my\_pipeline.py

3. After you paste the code into the file, be sure to save it.
4. Run the command below to create a storage bucket:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `fbf5f6025f3a6cd2` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

5. Next, you will attempt to launch the pipeline using the command below (note that the command will fail):

# Attempt to launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

The above command to launch the pipeline will fail with a stacktrace similar to the one shown in the screenshot below:

This failure is on the Beam end. In the code, we specify `WriteToText(known_args.output)`.
Since we did not pass in the --output flag, the code did not pass Beam validation, and was not able to launch in Dataflow. As this did not reach Dataflow, no job ID is associated with this launch operation. This means you should not get any alert email in your inbox.

Click *Check my progress* to verify the objective.
Failure starting the pipeline on Dataflow

## Task 4. Invalid BigQuery table

In this section, you try to launch the pipeline again with the required **--output** flag. While this does succeed in launching the Dataflow pipeline, the job will fail after a few minutes because we intentionally add an invalid BigQuery table. This should trigger the alerting policy and result in an alert email being sent.

1. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner \
--worker\_machine\_type=e2-standard-2

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `dce7f10842da5cc5` | Provenance: `extracted_page`

**Note:** Sometimes, the region your lab is in might have limited resource availability. If running the above script returns a `ZONE_RESOURCE_POOL_EXHAUSTED` error try changing the request by adding this line to change your resource request to a configuration that often has less demand:
`--worker_disk_type=compute.googleapis.com/projects/${PROJECT_ID}/zones/<YOUR-CURRENT-ZONE>/diskTypes/pd-standard`

2. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
3. Click **Jobs**.
4. Click on the Dataflow job listed on that page.

If you wait for about four minutes, you will see that the job fails. This triggers the alerting policy and you can look in your email inbox to view the alert email.

5. Below the Dataflow pipeline job graph, you will see the **Logs** panel. Click **Show**. This will expose the following tabs: **Jobs logs**, **Worker logs**, **Diagnostics**, **BigQuery jobs** and **Data Sampling**.
6. Click on the **Job logs** tab and explore the log entries.
7. Next, click on the **Worker logs** tab and explore those logs as well.

**Note:** 
You will notice that the logs can be expanded when you click on them.
Logs that get repeated can appear in the **Diagnostics** tab.

8. When you click on the **Diagnostics** tab, you will see a clickable link.
9. Click on it and this takes you to the Error Reporting page. This shows us an expanded view of the error. Looking at the stack trace, you will see the issue: a typo in the pipeline code!

In the code, **bigquery** is intentionally misspelled as **bugquery**, so this fails the Dataflow job and triggers the alerting policy to send an email. In the next section, you will fix the code and relaunch the pipeline.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `15ffb2a27eb78571` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Invalid BigQuery table

## Task 5. Too much logging

1. Using a text editor (such as Vim or your preferred editor), open the `my_pipeline.py` file and fix the code by replacing `bugquery` with `bigquery`.

**Note:** 
   In the code, you will find the misspelled **bugquery** in the **SELECT** statement as `bugquery-public-data.crypto_bitcoin.transactions`. Change it to `bigquery-public-data.crypto_bitcoin.transactions`.
2. In the terminal, execute the following command to launch the pipeline:

# Launch the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.default\_region | Region}}} \
--output gs://$PROJECT\_ID/results/prefix \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--max\_num\_workers=5 \
--runner=DataflowRunner

The pipeline will take about seven minutes to complete.

3. On the Google Cloud console title bar, in the **Search** field, type **Dataflow** , click **Search**, and then click **Dataflow**.
4. Click **Jobs**. When you click on this new job, in the job graph page on the far right you should see **Job status** as `succeeded`. If the job is not complete, please wait for it to complete and succeed.
5. Expand on the **Logs** at the bottom and review the logs in the **Worker logs** tab.

In the **Worker logs** tab, you will see log entries with the format `the element is {'version' : ....... }`, as shown in the screenshot below:

These entries are being logged because of the following line in the pipeline code:

logging.info(f"the element is {v}")

6. Click on the **Diagnostics** tab and you will see a message about throttling logs.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `f142f4c9ed7d39a5` | Provenance: `extracted_page`

7. Click on it and navigate to the **Error Reporting** page. Excessive logging is raised as a job insight, with a public doc link showing what the issue is.

The simple fix to this issue would be to remove the logging line of code from your pipeline code and rerun the dataflow pipeline. Upon completion, you should no longer see the same message in the **Diagnostics** tab.

**Note:** You are not required to rerun this pipeline in order to complete this lab.

8. Go back to the Dataflow Jobs page by clicking the back button on your browser.
9. Under the expanded logs panel, click on the **BigQuery jobs** tab. From the **Data Location** drop-down menu, select us (multiple regions in United States) and click on **Load BigQuery jobs**. Then click **Confirm**.

You will see two jobs listed that were part of the pipeline.

10. Click on **Command line** on the far right of the first job, and, on the pop-up, click on **Run in Cloud Shell**.

This will paste the command in your Cloud Shell. Make sure to run the command.

11. The output of the command shows the file locations used to read/write to BigQuery, their size, and how long the job took. If a BigQuery job has failed, this would be the place to look for the cause of failure.

Click *Check my progress* to verify the objective.
Too much logging

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614234
ID: `26d94dfdb4ca818f` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `18374b9d20145120` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248

#### Checkpoints

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

Perform Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Test Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/package-summary.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `ff4c7288d9763f1f` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `6fd4e4424787b204` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `3d6e81ab72fc67e8` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

## Lab part 1. Performing unit tests for DoFns and PTransforms

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/transforms/Create.html) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic.

- When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object:

TestPipeline p = TestPipeline.create();

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `6a6b7bcc5c8542c0` | Provenance: `extracted_page`

The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

List<String> input = Arrays.asList(testInput);
// Some code to create a TestPipeline p
outputPColl = p.apply(Create.of(input).apply(...);

Finally, we want to check that the output PCollection matches the expected output. We use the `PAssert` class to verify this. For example, we can use the `containsInAnyOrder` method to verify that the output PCollection has the correct elements:

PAssert.that(outputPColl).containsInAnyOrder(expectedOutput);

## Task 1. Explore the main pipeline code

1. Navigate to **8a\_Batch\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherRecord.java**.

This file contains the definition of the `WeatherRecord` class we will use in our pipeline. The `WeatherRecord` class has an associated schema, and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar. However, note that we must override the `equals` method in defining the class.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `30778caf0fb04c87` | Provenance: `extracted_page`

@Override
public boolean equals(final Object obj){
if(obj instanceof WeatherRecord){
final WeatherRecord other = (WeatherRecord) obj;
return (locId.equals(other.locId))
&& (Double.compare(lat, other.lat) == 0)
&& (Double.compare(lng, other.lng) == 0)
&& (date.equals(other.date))
&& (Double.compare(lowTemp, other.lowTemp) == 0)
&& (Double.compare(highTemp, other.highTemp) == 0)
&& (Double.compare(precip, other.precip) == 0);
} else{
return false;
}
}

Why is this? `PAssert` will use the `equals` method to verify membership in the output `PCollection`. However, the default equals method for a POJO (Plain Old Java Object) only compares the addresses of the objects. We want to be sure that we are instead comparing the contents of the objects. This is simple to do as shown above.

3. Now open **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 65) and `ConvertTempUnits` (starting on line 81). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 103). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 123. This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `a9a7bcb87d111583` | Provenance: `extracted_page`

If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 2. Add dependencies for testing

1. Now open **8a\_Batch\_Testing\_Pipeline/lab/pom.xml**.

We need to add a few dependecies for testing. Any Beam Java code for testing must link in `JUnit` and `Hamcrest`. In Maven, we simply need to update the `pom.xml` file.

2. To complete this task, copy and paste the following XML into the `pom.xml` file where noted in a comment:

<dependency>
<groupId>junit</groupId>
<artifactId>junit</artifactId>
<version>4.13.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-core</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>
<dependency>
<groupId>org.hamcrest</groupId>
<artifactId>hamcrest-library</artifactId>
<version>2.1</version>
<scope>test</scope>
</dependency>

Note that the scope for these dependencies is "test". We will need these packages when we run a test with `mvn test`, but not when executing the main pipeline.

## Task 3. Write first DoFn unit test in Apache Beam

1. Now navigate to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java**.

This file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43).

2. First we create a class for testing our pipeline and create a `TestPipeline` object:

@RunWith(JUnit4.class)
public class WeatherStatisticsPipelineTest {
@Rule
public final transient TestPipeline p = TestPipeline.create();

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `75a708c3faae5048` | Provenance: `extracted_page`

We will use this `TestPipeline` object in all of the following tests, though we will not need to worry about side effects of reusing the same object due to the `transient` keyword when creating the object.

3. Now look at the (incomplete) code for our first test:

@Test
@Category(NeedsRunner.class)
public void testConvertCsvToWeatherRecord() throws Exception {
String testInput = "x,31.4,-39.2,2/2/21,4.0,7.5,0.1";
List<String> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(/\* Create PCollection from in-memory object \*/)
.apply(ParDo.of(new ConvertCsvToWeatherRecord()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
// Include PAssert statement to check for correct results
p.run().waitUntilFinish();
}

We annotate the method we will use to test our pipeline with the `@Test` annotation. We create a single test input (`testInput`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a `List` object `input`.

There are a couple of pieces missing in the rest of the code for the test.

4. To complete this task, first add the `Create` transform to convert `input` into a `PCollection`.
5. Second, include a `PAssert` statement using the `containsInAnyOrder` method to compare `input` with `testOutput`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 4. Run first DoFn unit test

1. Create a new terminal in your IDE environment, if you have not already, and paste the following command:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `8bc048c546bbc7b5` | Provenance: `extracted_page`

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

Now we're ready to run our test.

2. To do so, simply run the following command in your terminal:

mvn test

If you correctly completed the previous task, you should see the following in your terminal after the test completes (the exact time elapsed will differ):

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 5.479 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]

## Task 5. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the second unit test (around lines 67-80). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

@Test
@Category(NeedsRunner.class)
public void testConvertTempUnits() throws Exception {
WeatherRecord testInput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 4.0, 7.5, 0.1);
List<WeatherRecord> input = Arrays.asList(testInput);
PCollection<WeatherRecord> output =
p.apply(Create.of(input))
.apply(ParDo.of(new ConvertTempUnits()));
WeatherRecord testOutput = new WeatherRecord("x", 31.4, -39.2, "2/2/21", 39.2, 45.5, 0.1);
PAssert.that(output).containsInAnyOrder(testOutput);
p.run().waitUntilFinish();
}

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `979b9b11883a27c1` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended.

2. Save `WeatherStatisticsPipelineTest.java` and return to your terminal.
3. Once again, execute the follow command to run the tests:

mvn test

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

[ERROR] Failures:
[ERROR] WeatherStatisticsPipelineTest.testConvertTempUnits:76 ParDo(ConvertTempUnits)/ParMultiDo(ConvertTempUnits).output:
Expected: iterable with items [] in any order
but: not matched:

At first glance, this may not seem like the most useful error message. However, we can see that the expected `WeatherRecord` in `testOutput` was not matched. Maybe there is something wrong with how we performed the temperature conversion.

4. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > WeatherStatisticsPipeline.java** and scroll down to the definition of `ConvertTempUnits` (around line 81).
5. To complete this task, find the error in the `DoFn` processing logic and rerun the `mvn test` command to confirm that the test now succeeds. As a reminder, the formula for converting degrees Celsius to Farenheit is given below:

tempF = tempC \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8a_Batch_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/WeatherStatisticsPipelineTest.java).

## Task 6. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > WeatherStatisticsPipelineTest.java** and uncomment the code for the final two tests (starting around line 84).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `1385fbf88e761e12` | Provenance: `extracted_page`

The first test we just uncommented is testing the composit `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

@Test
@Category(NeedsRunner.class)
public void testComputeStatistics() throws Exception {
WeatherRecord[] testInputs = new WeatherRecord[3];
//Define Testing Inputs (Omitted here)
List<WeatherRecord> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new ComputeStatistics());
String testOutputs[] = new String[]{"[\"x\",34.2,45.5,0.4]",
"[\"y\",72.5,82.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `ParDo(new DoFn())`.

The final test is for the end-to-end pipeline. In the pipeline code (**WeatherStatisticsPipeline.java**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`.

2. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead:

@Test
@Category(NeedsRunner.class)
public void testWeatherStatsTransform() throws Exception {
String[] testInputs = new String[] //Define Testing Inputs (Omitted here)
List<String> input = Arrays.asList(testInputs);
PCollection<String> output =
p.apply(Create.of(input))
.apply(new WeatherStatsTransform());
String testOutputs[] = new String[]{"[\"x\",38.3,45.5,0.4]",
"[\"y\",54.5,63.5,0.5]"};
PAssert.that(output).containsInAnyOrder(testOutputs);
p.run().waitUntilFinish();
}

3. Now return to your terminal and execute the follow command to run the tests one more time:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `0f2e62e5bd01e5a2` | Provenance: `extracted_page`

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

[INFO] -------------------------------------------------------
[INFO] T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 13.602 s - in com.mypackage.pipeline.WeatherStatisticsPipelineTest
[INFO]
[INFO] Results:
[INFO]
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0
[INFO]

Click **Check my progress** to verify the objective.
Perform unit tests for DoFns and PTransforms

## Lab part 2. Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestPipeline.html).
- Use the [`TestStream`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/TestStream.html) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use [`PAssert`](https://beam.apache.org/releases/javadoc/2.29.0/org/apache/beam/sdk/testing/PAssert.html) and its subclasses to verify that the output `PCollection` contains the elements that you expect in specific windows.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `67c46484c4818449` | Provenance: `extracted_page`

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. Navigate to **8b\_Stream\_Testing\_Pipeline/lab** in your IDE.

This directory contains a `pom.xml` file for defining dependecies, and the `src` folder, which contains two subdirectories. The `src/main` folder contains the pipeline package code and the `src/test` folder will contain our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiRide.java**.

This file contains the definition of the `TaxiRide` class we will use in our pipeline. The `TaxiRide` class has an associated schema and the steps for defining the schema using the `@DefaultSchema` annotation should be familiar.

3. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > main > java > com > mypackage > pipeline > TaxiStreamingPipeline.java**.

This is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 94) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 113). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `d6e3f5b5910bc6f1` | Provenance: `extracted_page`

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.).

4. We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

.apply("FilterForPickups", Filter.<TaxiRide>create().whereFieldName("ride\_status", status -> "pickup".equals(status)))

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

.apply("WindowByMinute", Window.<TaxiRide>into(FixedWindows.of(Duration.standardSeconds(60)))
.triggering(AfterWatermark.pastEndOfWindow()
.withLateFirings(AfterProcessingTime.pastFirstElementInPane()))
.withAllowedLateness(Duration.standardMinutes(1))
.accumulatingFiredPanes())

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 1 minute. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline > lab > src > test > java > com > mypackage > pipeline > TaxiStreamingPipelineTest.java**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark.

The code from the first test (starting on line 66) is included below:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `7c58bd78ddcfc1bf` | Provenance: `extracted_page`

TestStream<String> createEvents = TestStream.create(StringUtf8Coder.of())
.advanceWatermarkTo(startTime)
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime),
TimestampedValue.of(json.format(json, "enroute"),
startTime),
TimestampedValue.of(json.format(json, "pickup"),
startTime))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(1))))
.advanceWatermarkTo(startTime.plus(Duration.standardMinutes(1)))
.addElements(
TimestampedValue.of(json.format(json, "pickup"),
startTime.plus(Duration.standardMinutes(2))))
.advanceWatermarkToInfinity();

We create a new `TestStream` using the `create` method while also specifying the coder. We will pass in the JSON message as a string, so we can use the `StringUtf8Coder`. What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

- Set the initial watermark to the variable `startTime` (`Instant(0)`).
- Add three elements to the string with an event timestamp of `startTime`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp of one minute after `startTime`.
- Advance the watermark to one minute past `startTime`, triggering the first window.
- Add another "pickup" event, but with an event timestamp of two minutes after `startTime`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

2. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `bb2812dee9c5e7b6` | Provenance: `extracted_page`

PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
IntervalWindow window2 = new IntervalWindow(startTime.plus(Duration.standardMinutes(1)),
startTime.plus(Duration.standardMinutes(2)));
IntervalWindow window3 = new IntervalWindow(startTime.plus(Duration.standardMinutes(2)),
startTime.plus(Duration.standardMinutes(3)));
PAssert.that(outputCount).inWindow(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inWindow(window2).containsInAnyOrder(1L);
PAssert.that(outputCount).inWindow(window3).containsInAnyOrder(1L);
p.run().waitUntilFinish();

In the above code, we define out output `PCollection` (`outputCount`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `PAssert` with the `inWindow` method to verify results per window.

3. Now return to the termnial in your IDE (or open a new terminal) and run the following commands to relocate to the correct directory and install dependencies:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

4. Now run the test above by executing the following command:

mvn test

You should see the following output after the test (though the elapsed time may differ):

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `f811e8cb217807db` | Provenance: `extracted_page`

[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 31.629 s
[INFO] Finished at: 2021-05-13T12:24:20-04:00
[INFO] ------------------------------------------------------------------------

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java** and scroll down to where the `testTaxiRideLateData` method is commented out (around line 104).
2. Uncomment the code for this test, as we will be completing the code for this task:

@Test
@Category(NeedsRunner.class)
public void testTaxiRideLateData() throws Exception {
Instant startTime = new Instant(0);
String json = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,"
+ "\"longitude\":0.0,\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,"
+ "\"meter\_increment\":0.1,\"ride\_status\":\"%s\",\"passenger\_count\":1}";
TestStream<String> createEvents = /\* CreateTestStream \*/
PCollection<Long> outputCount = p
.apply(createEvents)
.apply(new TaxiCountTransform());
IntervalWindow window1 = new IntervalWindow(startTime,
startTime.plus(Duration.standardMinutes(1)));
PAssert.that(outputCount).inOnTimePane(window1).containsInAnyOrder(2L);
PAssert.that(outputCount).inFinalPane(window1).containsInAnyOrder(3L);
p.run().waitUntilFinish();
}

The code for the test is complete outside of the creating of the `TestStream`.

3. To complete this task, create a `TestStream` object that performs the following tasks:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `b54efabfada050c6` | Provenance: `extracted_page`

- Advances the watermark to `startTime`.
- Adds two `TimestampedValue`s with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to one minute after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to two minutes after the `startTime`.
- Adds another `TimestamedValue`with value `json.format(json, "pickup")` and timestame `startTime`.
- Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included. We can check this by using the `inOnTimePane` and `inFinalPane` methods of the `PAssert` class.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/8b_Stream_Testing_Pipeline/solution/src/test/java/com/mypackage/pipeline/TaxiStreamingPipelineTest.java).

## Task 4. Run test for late data handling

- Now return to your terminal and execute the following command to run the tests one more time:

mvn test

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614248
ID: `314d47bb8a61da06` | Provenance: `extracted_page`

[INFO] Results:
[INFO]
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0
[INFO]
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time: 24.849 s
[INFO] Finished at: 2021-05-13T13:10:32-04:00
[INFO] ------------------------------------------------------------------------

Click **Check my progress** to verify the objective.
Test stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `9dc69107820eca61` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Prepare Environment

Check my progress

/ 10

Performing Unit Tests for DoFns and PTransforms

Check my progress

/ 10

Testing Stream Processing Logic with TestStream

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write unit tests for `DoFns` and `PTransforms` using testing tools in Apache Beam.
- Perform a pipeline integration test.
- Use the `TestStream` class to test windowing behavior for a streaming pipeline.

Testing your pipeline is a particularly important step in developing an effective data-processing solution. The indirect nature of the Beam model can make debugging failed runs a non-trivial task.

In this lab, we will explore how to perform unit tests locally with tools in the [testing](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.html) package of the Beam SDK, using the `DirectRunner`.

## Setup and requirements

#### Before you click the Start Lab button

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `320d8715ccf14b8a` | Provenance: `extracted_page`

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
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
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `9c8cb6a53a4e46f4` | Provenance: `extracted_page`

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

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `978064a27e2f5fee` | Provenance: `extracted_page`

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

The lab code is split between two folders: **8a\_Batch\_Testing\_Pipeline/lab** and **8b\_Stream\_Testing\_Pipeline/lab**. If you get stuck at any point, the solution can be found in the corresponding **solution** folders.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Performing unit tests for DoFns and PTransforms

## Task 1. Prepare environment

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c32bfdb818425cce` | Provenance: `extracted_page`

In this part of the lab, we will perform unit testing on DoFns and PTransforms for a batch pipeline computing statistics from weather sensors. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Create some test input data and use the [`Create`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.transforms.core.html#apache_beam.transforms.core.Create) transform to create a `PCollection` of your input data.
- Apply your transform to the input `PCollection` and save the resulting `PCollection`.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

`TestPipeline` is a special class included in the Beam SDK specifically for testing your transforms and pipeline logic. When testing, use `TestPipeline` instead of `Pipeline` when you create the pipeline object. The `Create` transfrom takes an in-memory collection of objects (a Java iterable) and creates a `PCollection` from this collection. The goal is to have a small set of test input data, for which we know the expected output `PCollection`, from our `PTransforms`.

with TestPipeline() as p:
INPUTS = [fake\_input\_1, fake\_input\_2]
test\_output = p | beam.Create(INPUTS) | # Transforms to be tested

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `5438705f8aecab8e` | Provenance: `extracted_page`

Finally, we want to check that the output PCollection matches the expected output. We use the `assert_that` method to verify this. For example, we can use the `equal_to` method to verify that the output PCollection has the correct elements:

assert\_that(test\_output, equal\_to(EXPECTED\_OUTPUTS))

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 8a\_Batch\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

4. Finally, create a storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage buckets create gs://$PROJECT\_ID --location=US

Click **Check my progress** to verify the objective.
Prepare environment

## Task 2. Explore the main pipeline code

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `b3c0e9712b14c02c` | Provenance: `extracted_page`

1. In the file explorer, navigate to **8a\_Batch\_Testing\_Pipeline/lab**. This directory contains two files: `weather_statistics_pipeline.py` containing our main pipeline code, and `weather_statistics_pipeline_test.py` containing our testing code.
2. First, open **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py**.

We will explore our pipeline code briefly before working on our unit tests. First we see the `WeatherRecord` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class WeatherRecord(typing.NamedTuple):
loc\_id: str
lat: float
lng: float
date: str
low\_temp: float
high\_temp: float
precip: float

3. Now scroll down to where we start defining our `DoFns` and `PTransforms` (line 17).

The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFns` `ConvertCsvToWeatherRecord` (starting on line 17) and `ConvertTempUnits` (starting on line 27). We will be performing unit testing on these `DoFns` later.
- The `PTransform` `ComputeStatistics` (starting on line 41). This is an example of a composite transform that we will be able to test in the same manner as a `DoFn`.
- The `PTransform` `WeatherStatsTransform` (starting on line 55). This `PTransform` contains the processing logic for our entire pipeline (minus the source and sink transforms) so that we can perform a small pipeline integration test on synthetic data created by a `Create` transform.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `ab562f29b18eb912` | Provenance: `extracted_page`

**Note:** If you notice a logical error in the processing code, do not fix it yet! Later we will see how to narrow down the error via testing.

## Task 3. Add dependencies for testing

1. Now open the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** in your file explorer.

We need to add a few dependecies for testing. We will be taking advantage of testing utilities included in Apache Beam and the `unittest` package in Python.

2. To complete this task, add the following import statements where prompted at the top of **weather\_statistics\_pipeline\_test.py**:

from apache\_beam.testing.test\_pipeline import TestPipeline
from apache\_beam.testing.util import BeamAssertException
from apache\_beam.testing.util import assert\_that, equal\_to

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 4. Write first DoFn unit test in Apache Beam

Notice that the **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** file contains the code for our `DoFn` and `PTransform` unit tests. The code is mostly commented out now, but we will be uncommenting the code as we go along.

Before exploring our Beam code, note that we have defined a custom `main` method to manage running our tests and writing the test output to a text file. This way we have a record of the tests to refer to after the current terminal session has ended. This could also be managed using the `logging` module, for example.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c9a93cc9518dd2d3` | Provenance: `extracted_page`

def main(out = sys.stderr, verbosity = 2):
loader = unittest.TestLoader()
suite = loader.loadTestsFromModule(sys.modules[\_\_name\_\_])
unittest.TextTestRunner(out, verbosity = verbosity).run(suite)
# Testing code omitted
if \_\_name\_\_ == '\_\_main\_\_':
with open('testing.out', 'w') as f:
main(f)

1. We will start by exploring a `DoFn` unit test for our `ConvertCsvToWeatherRecord DoFn` (starting on line 43). First we create a class for testing our pipeline and create a `TestPipeline` object:

class ConvertToWeatherRecordTest(unittest.TestCase):
def test\_convert\_to\_csv(self):
with TestPipeline() as p:
...

2. Now look at the (incomplete) code for our first test:

LINES = ['x,0.0,0.0,2/2/2021,1.0,2.0,0.1']
EXPECTED\_OUTPUT = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1)]
input\_lines = p | # TASK 4: Create PCollection from LINES
output = input\_lines | beam.ParDo(ConvertCsvToWeatherRecord())
# TASK 4: Write assert\_that statement

We create a single test input (`LINES`) representing a line of a CSV file (the expected input format for our pipeline) and put it into a list. We also define the expected output (`EXPECTED_OUTPUT`) as a list of `WeatherRecords`.

There are a couple of pieces missing in the rest of the code for the test.

3. To complete this task, first add the `Create` transform to convert `LINES` into a `PCollection`.
4. Second, include an `assert_that` statement using the `equal_to` method to compare `output` with `EXPECTED_OUTPUT`.

If you get stuck, you can refer to later commented tests or the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 5. Run first DoFn unit test

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `22464c7d398b9fc3` | Provenance: `extracted_page`

- Return to your terminal and run the following command:

python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The output from the tests will be written to the `testing.out` file. We can view the contents of this file by executing `cat testing.out` in our terminal. If the previous task was completed correctly, the contents of the `testing.out` file should be the following (the time elapsed may differ):

test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 0.918s
OK
**Note:** The test above could have been run using the command "python3 -m unittest test\_script.py" instead. We ran the python script directly to access the main method, but the approach mentioned here tends to be more common in practice.

## Task 6. Run second DoFn unit test and debug pipeline

1. Go back to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the second unit test (around lines 33-50). You can do this by highlighting the code and pressing **Ctrl + /** (or **Cmd + /** on MacOS). The code is shown below for reference:

class ConvertTempUnitsTest(unittest.TestCase):
def test\_convert\_temp\_units(self):
with TestPipeline() as p:
RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 1.0, 2.0, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', -3.0, -1.0, 0.3)]
EXPECTED\_RECORDS = [WeatherRecord('x', 0.0, 0.0, '2/2/2021', 33.8, 35.6, 0.1),
WeatherRecord('y', 0.0, 0.0, '2/2/2021', 26.6, 30.2, 0.3)]
input\_records = p | beam.Create(RECORDS)
output = input\_records | beam.ParDo(ConvertTempUnits())
assert\_that(output, equal\_to(EXPECTED\_RECORDS))

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `3f617bc018ac0088` | Provenance: `extracted_page`

This test ensures that the `ConvertTempUnits()` `DoFn` is working as intended. Save **weather\_statistics\_pipeline\_test.py** and return to your terminal.

2. Execute the follow commands to run the tests and view the output:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

The test fails this time! If we scroll through the output, we can find the following information about the test failure:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ERROR
...
apache\_beam.testing.util.BeamAssertException: Failed assert: [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] == [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], unexpected elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=32.8, high\_temp=34.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=25.6, high\_temp=29.2, precip=0.3)], missing elements [WeatherRecord(loc\_id='x', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=33.8, high\_temp=35.6, precip=0.1), WeatherRecord(loc\_id='y', lat=0.0, lng=0.0, date='2/2/2021', low\_temp=26.6, high\_temp=30.2, precip=0.3)] [while running 'assert\_that/Match']

Looking a little more closely at the `BeamAssertException`, we can see that the values for `low_temp` and `high_temp` are incorrect. Something is wrong in the processing logic of the `ConvertTempUnits` `DoFn`!

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `dc349a326544499b` | Provenance: `extracted_page`

3. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline.py** and scroll down to the definition of `ConvertTempUnits` (around line 32). To complete this task, find the error in the `DoFn` processing logic and rerun the following commands to confirm that the test now succeeds:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

As a reminder, the formula for converting degrees Celsius to degrees Farenheit is given below:

temp\_f = temp\_c \* 1.8 + 32.0

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8a_Batch_Testing_Pipeline/solution/weather_statistics_pipeline_test.py).

## Task 7. Run PTransform unit test and test end-to-end pipeline

1. Return to **8a\_Batch\_Testing\_Pipeline/lab/weather\_statistics\_pipeline\_test.py** and uncomment the code for the final two tests (starting around line 53).

The first test we just uncommented is testing the composite `PTransform` `ComputeStatistics`. A truncated form of the code is presented below for reference:

def test\_compute\_statistics(self):
with TestPipeline() as p:
INPUT\_RECORDS = # Test input omitted here
EXPECTED\_STATS = # Expected output omitted here
inputs = p | beam.Create(INPUT\_RECORDS)
output = inputs | ComputeStatistics()
assert\_that(output, equal\_to(EXPECTED\_STATS))

Notice that this looks very similar to our earlier `DoFn` unit tests! The only real difference (other than different test inputs and outputs) is that we are applying the `PTransform` rather than `beam.ParDo(DoFn())`.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `6ee4b0e3b1d4ad15` | Provenance: `extracted_page`

The final test is for the end-to-end pipeline. In the pipeline code (**weather\_statistics\_pipeline.py**) the entire end-to-end pipeline minus the source and sink has been included in a single `PTransform` `WeatherStatsTransform`. To test the end-to-end pipeline, we can repeat something similar to what we did above, but using that `PTransform` instead.

2. Now return to your terminal and execute the follow command to run the tests one more time:

rm testing.out
python3 weather\_statistics\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_compute\_statistics (\_\_main\_\_.ComputeStatsTest) ... ok
test\_convert\_temp\_units (\_\_main\_\_.ConvertTempUnitsTest) ... ok
test\_convert\_to\_csv (\_\_main\_\_.ConvertToWeatherRecordTest) ... ok
test\_weather\_stats\_transform (\_\_main\_\_.WeatherStatsTransformTest) ... ok
----------------------------------------------------------------------
Ran 4 tests in 2.295s
OK

3. Now, copy the `testing.out` file to the storage bucket:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8a\_Batch\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Performing unit tests for DoFns and PTransforms

## Lab part 2: Testing stream processing logic with TestStream

In this part of the lab, we will perform unit testing for a streaming pipeline computing windowed counts of taxi rides. To test transforms that you have created, you can use the following pattern and transforms provided by Beam:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `222770b5c5c2a783` | Provenance: `extracted_page`

- Create a [`TestPipeline`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_pipeline.html#apache_beam.testing.test_pipeline.TestPipeline).
- Use the [`TestStream`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.test_stream.html#apache_beam.testing.test_stream.TestStream) class to generate streaming data. This includes generating a series of events, advancing the watermark, and advancing the processing time.
- Use the [`assert_that`](https://beam.apache.org/releases/pydoc/2.29.0/apache_beam.testing.util.html#apache_beam.testing.util.assert_that) method from the `testing.util` module and its other methods to verify that the output `PCollection` contains the elements that you expect.

When executing a pipeline that reads from a `TestStream`, the read waits for all of the consequences of each event to complete before moving on to the next event, including when processing time advances and the appropriate triggers fire. `TestStream` allows for the effect of triggering and allowed lateness to be observed and tested on a pipeline. This includes logic around late triggers and dropped data due to lateness.

## Task 1. Explore the main pipeline code

1. In file explorer, navigate to **8b\_Stream\_Testing\_Pipeline/lab**.

This directory contains two files: `taxi_streaming_pipeline.py` containing our main pipeline code, and `taxi_streaming_pipeline_test.py` containing our testing code.

2. First, open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline.py**.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `51315561331e89af` | Provenance: `extracted_page`

We will explore our pipeline code briefly before working on our unit tests. First we see the `TaxiRide` class (starting at line 6). This is a subclass of `typing.NamedTuple`, so we can use schema-aware transforms to work with objects of this class. We will also be defining in-memory collections of objects of this class for our tests later.

class TaxiRide(typing.NamedTuple):
ride\_id: str
point\_idx: int
latitude: float
longitude: float
timestamp: str
meter\_reading: float
meter\_increment: float
ride\_status: str
passenger\_count: int

Next is the main code for our pipeline. The concepts in this pipeline have mostly been covered in previous labs, but be sure to explore the following pieces more carefully:

- The `DoFn` `JsonToTaxiRide` (starting on line 22) used to convert the incoming Pub/Sub messages into objects of the `TaxiRide` class.
- The `PTransform` `TaxiCountTransform` (starting on line 36). This `PTransform` contains the main counting and windowing logic of the pipeline. Our tests will focus on this `PTransform`.

The output of the `TaxiCountTransform` should be a count of all of the recorded taxi rides per window. However, we will have multiple events per ride (pickup, dropoff, etc.). We will filter on the `ride_status` property to ensure that we only count each ride once. We will do this by only keeping elements with `ride_status` equal to "pickup":

... | "FilterForPickups" >> beam.Filter(lambda x : x.ride\_status == 'pickup')

Zooming in a bit more, the windowing logic being used in our pipeline is included below:

... | "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60),
trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=60,
accumulation\_mode=AccumulationMode.ACCUMULATING)

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `c20ec96919db7528` | Provenance: `extracted_page`

We will window into fixed windows of 60 seconds' length. We do not have an early trigger, but will emit results after the watermark passes the end of the window. We include late firings with every new element that comes in, but will only do so with an allowed lateness of 60 seconds. Finally, we will accumulate state in windows until the allowed lateness has passed.

## Task 2. Explore TestStream usage and run first test

1. Now open **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py**.

The first goal will be to understand the usage of `TestStream` in our testing code. Recall that the `TestStream` class allows us to simulate a real-time stream of message while having control over the progression of processing time and the watermark. The code from the first test (starting on line 66) is included below:

test\_stream = TestStream().advance\_watermark\_to(0).add\_elements([
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_pickup, 0),
TimestampedValue(base\_json\_enroute, 0),
TimestampedValue(base\_json\_pickup, 60)
]).advance\_watermark\_to(60).advance\_processing\_time(60).add\_elements([
TimestampedValue(base\_json\_pickup, 120)
]).advance\_watermark\_to\_infinity()

2. We create a new `TestStream` object, and then we will pass in the JSON message as a string (named `base_json_pickup` or `base_json_enroute`, depending on the ride status). What is the above `TestStream` doing?

The `TestStream` is performing the following tasks:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `29a7e207b45dcd03` | Provenance: `extracted_page`

- Set the initial watermark to time `0` (all timestamps are in seconds).
- Add three elements to the stream via the `add_elements` method with an event timestamp of `0`. Two of these events will be counted (`ride_status = "pickup"`) and the other will not.
- Add another "pickup" event, but with an event timestamp `60`.
- Advance the watermark and processing time to `60`, triggering the first window.
- Add another "pickup" event, but with an event timestamp `120`.
- Advance the watermark to "infinity". This means that all windows will now be closed and any new data will be beyond any allowed lateness.

3. The rest of the code for the first test is similar to the previous batch example, but we now use the `TestStream` instead of the `Create` transform:

taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
EXPECTED\_WINDOW\_COUNTS = {IntervalWindow(0,60): [3],
IntervalWindow(60,120): [1],
IntervalWindow(120,180): [1]}
assert\_that(taxi\_counts, equal\_to\_per\_window(EXPECTED\_WINDOW\_COUNTS),
reify\_windows=True)

In the above code, we define our output `PCollection` (`taxi_counts`) by creating the `TestStream` and applying the `TaxiCountTransform` `PTransform`. We use the `InvervalWindow` class to define the windows we wish to check, and then use `assert_that` with the `equal_to_per_window` method to verify results per window.

4. Save the file, return to your terminal and run the following commands to relocate to the correct directory:

# Change directory into the lab
cd $BASE\_DIR/../../8b\_Stream\_Testing\_Pipeline/lab
export BASE\_DIR=$(pwd)

5. Now run the test above and view the output by executing the following commands:

python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `d8504515b3fb43aa` | Provenance: `extracted_page`

You should see the following output after the test (though the elapsed time may differ):

test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 1 test in 1.113s
OK

## Task 3. Create TestStream to test late data handling

In this task you will write code for a `TestStream` to test logic around handling late data.

1. Return to **8b\_Stream\_Testing\_Pipeline/lab/taxi\_streaming\_pipeline\_test.py** and scroll down to where the `test_late_data_behavior` method is commented out (around line 60). Uncomment the code for this test, as we will be completing the code for this task.

class TaxiLateDataTest(unittest.TestCase):
def test\_late\_data\_behavior(self):
options = PipelineOptions()
options.view\_as(StandardOptions).streaming = True
with TestPipeline(options=options) as p:
base\_json\_pickup = "{\"ride\_id\":\"x\",\"point\_idx\":1,\"latitude\":0.0,\"longitude\":0.0," \
"\"timestamp\":\"00:00:00\",\"meter\_reading\":1.0,\"meter\_increment\":0.1," \
"\"ride\_status\":\"pickup\",\"passenger\_count\":1}"
test\_stream = # TASK 3: Create TestStream Object
EXPECTED\_RESULTS = {IntervalWindow(0,60): [2,3]} #On Time and Late Result
taxi\_counts = (p | test\_stream
| TaxiCountTransform()
)
assert\_that(taxi\_counts, equal\_to(EXPECTED\_RESULTS))

Note that `EXPECTED_RESULTS` contains two results for `IntervalWindow(0,60)`. These represent the results from on-time and late triggers for this window.

The code for the test is complete outside of the creating of the `TestStream`.

2. To complete this task, create a `TestStream` object that performs the following tasks:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `fb55b486cde879e3` | Provenance: `extracted_page`

1. Advances the watermark to `0` (all timestamps are in seconds).
   2. Adds two `TimestampedValues` with value `base_json_pickup` and timestamp `0`.
   3. Advances the watermark and processing time to `60`.
   4. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   5. Advances the watermark and processing time to `300`.
   6. Adds another `TimestampedValue` with value `base_json_pickup` and timestamp `0`.
   7. Advances the watermark to infinity.

This will create a `TestStream` with four elements belonging to our first window. The first two elements are on-time, the second element is late (but within the allowed lateness), and the final element is late and beyond the allowed lateness. Since we are accumulating fired panes, the first trigger should count two events and the final trigger should count three events. The fourth event should not be included.

If you get stuck, you can refer to the [solutions](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/8b_Stream_Testing_Pipeline/solution/taxi_streaming_pipeline_test.py).

## Task 4. Run test for late data handling

1. Now return to your terminal and execute the following command to run the tests one more time:

rm testing.out
python3 taxi\_streaming\_pipeline\_test.py
cat testing.out

If you have completed the previous tasks successfully, you should see the following in the terminal after the tests complete:

test\_late\_data\_behavior (\_\_main\_\_.TaxiLateDataTest) ... ok
test\_windowing\_behavior (\_\_main\_\_.TaxiWindowingTest) ... ok
----------------------------------------------------------------------
Ran 2 tests in 2.225s
OK

2. Now, copy the `testing.out` file to the storage bucket:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614249
ID: `534932ac399a1a9e` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp testing.out gs://$PROJECT\_ID/8b\_Stream\_Testing\_Pipeline/

Click **Check my progress** to verify the objective.
Testing stream processing logic with TestStream

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `08f57fd33c0e77b0` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

There are many Dataflow templates that have already been created as part of Google Cloud Platform, which you can explore in the [Get started with Google documentation](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates). But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `453b70cf3c20ad68` | Provenance: `extracted_page`

Converting a pipeline into a custom Dataflow Flex Template requires the use of an Uber JAR to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

### Prerequisites

Basic familiarity with Java.

### What you learn

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `e40382089db3c58c` | Provenance: `extracted_page`

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `d7aba945ef5854c8` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `5135cf4c35e21dcd` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Set up the data environment

### Update your pipeline code

- Update the `MyPipeline.java` in your IDE by using the solution file, which can be found in `2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline`:

cp /home/project/training-data-analyst/quests/dataflow/2\_Branching\_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java $BASE\_DIR/src/main/java/com/mypackage/pipeline/

## Task 2. Create a custom Dataflow Flex Template container image

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `690dd11ed29973ee` | Provenance: `extracted_page`

1. To complete this task, first add the following [plugin](https://maven.apache.org/plugins/maven-shade-plugin/) in your `pom.xml` file to enable building an Uber JAR. First add this in the properties tag:

<maven-shade-plugin.version>3.2.3</maven-shade-plugin.version>

2. Then add this in the build plugins tag:

<plugin>
<groupId>org.apache.maven.plugins</groupId>
<artifactId>maven-shade-plugin</artifactId>
<version>${maven-shade-plugin.version}</version>
<executions>
<execution>
<phase>package</phase>
<goals>
<goal>shade</goal>
</goals>
<configuration>
<transformers>
<transformer implementation="org.apache.maven.plugins.shade.resource.ServicesResourceTransformer"/>
</transformers>
<filters>
<filter>
<artifact>\*:\*</artifact>
<excludes>
<exclude>META-INF/\*.SF</exclude>
<exclude>META-INF/\*.DSA</exclude>
<exclude>META-INF/\*.RSA</exclude>
</excludes>
</filter>
</filters>
</configuration>
</execution>
</executions>
</plugin>

3. Now you can build an Uber JAR file using this command:

cd $BASE\_DIR
mvn clean package

Note the size. This Uber JAR file has all the dependencies embedded in it.

4. You can run this file as a standalone application with no external dependencies on other libraries:

ls -lh target/\*.jar

5. In the same directory as your `pom.xml` file, create a file named `Dockerfile` with the following text. Be sure to set `FLEX_TEMPLATE_JAVA_MAIN_CLASS` to your full class name and `YOUR_JAR_HERE` to the Uber JAR that you've created.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `053028950920616f` | Provenance: `extracted_page`

FROM gcr.io/dataflow-templates-base/java11-template-launcher-base:latest
# Define the Java command options required by Dataflow Flex Templates.
ENV FLEX\_TEMPLATE\_JAVA\_MAIN\_CLASS="YOUR-CLASS-HERE"
ENV FLEX\_TEMPLATE\_JAVA\_CLASSPATH="/template/pipeline.jar"
# Make sure to package as an uber-jar including all dependencies.
COPY target/YOUR-JAR-HERE.jar ${FLEX\_TEMPLATE\_JAVA\_CLASSPATH}

6. You will then use [Cloud Build](https://cloud.google.com/cloud-build/docs/quickstart-build) to offload the building of this container for you, rather than building it locally. First, turn the caching on to speed up future builds:

gcloud config set builds/use\_kaniko True

7. Then execute the actual build. This will `tar` up the entire directory including the `Dockerfile` with instructions on what to actually build, upload it to the service, build a container, and push that container to Artifact Registry in your project for future use.

export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/my-pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

You can also monitor the build status from the [Cloud Build UI](https://console.cloud.google.com/cloud-build/builds). You can also see that the resulting container has been uploaded to [Artifact Registry](https://console.cloud.google.com/artifacts).

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the Flex Template

To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

1. To complete this task, create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `93573ab8a1001ad5` | Provenance: `extracted_page`

Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputSubscription",
"label": "Pub/Sub input subscription.",
"helpText": "Pub/Sub subscription to read from.",
"regexes": [
"[-\_.a-zA-Z0-9]+"
]
},
{
"name": "outputTable",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "JAVA" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `27a7151e79daacf6` | Provenance: `extracted_page`

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **Create job from template**.
3. Enter a valid job name in the **Job name** field.
4. Select **Custom template** from the **Dataflow template** drop-down menu.
5. Enter the Cloud Storage path to your template file in the template Cloud Storage path field.
6. Input the appropriate items under **Required parameters**.
7. Click **Run job**.

**Note:** You don't need to specify a staging bucket; DataFlow will create a private one in your project using your project number, similar to `gs://dataflow-staging--/staging`.

8. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614263
ID: `318778e09b33c8db` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.default\_region | Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `d23eb840a069dbd3` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Create a custom Dataflow Flex Template container image

Check my progress

/ 15

Create and stage the flex template

Check my progress

/ 10

Execute the template from the UI and using gcloud commands

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Convert a custom pipeline into a custom Dataflow Flex Template.
- Run a Dataflow Flex Template.

Prerequisites:

- Basic familiarity with Python.

A pipeline that accepts command-line parameters is vastly more useful than one with those parameters hard-coded. However, running it requires creating a development environment. An even better option for pipelines that are expected to be rerun by a variety of different users or in a variety of different contexts would be to use a Dataflow template.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `7392a3aae629eaa7` | Provenance: `extracted_page`

There are many Dataflow templates that have already been created as part of Google Cloud Platform, to learn more, explore the [Get started with Google-provided templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates) guide. But none of them perform the same function as the pipeline in this lab. Instead, in this part of the lab, you convert the pipeline into a newer custom [Dataflow Flex Template](https://cloud.google.com/dataflow/docs/guides/templates/using-flex-templates) (as opposed to a custom traditional template).

Converting a pipeline into a custom Dataflow Flex Template requires the use of a Docker container to package up your code and the dependencies, a Dockerfile to describe what code to build, Cloud Build to build the underlying container that will be executed at runtime to create the actual job, and a metadata file to describe the job parameters.

## Setup and requirements

### Lab setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `0c00d2b3ce149d99` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Launch Vertex AI Workbench instance

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `91fbed5dcd22e974` | Provenance: `extracted_page`

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `e29c20f560886467` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Set up your pipeline

For this lab, we will leverage the existing pipeline code from the Branching Pipelines lab (solutions folder).

### Open the appropriate lab

- In the terminal in your jupyterlab environment, run the following commands:

cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Go back to the terminal you previously opened in your IDE environment, then create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

- Set up the data environment:

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

### Update your pipeline code

- Update the `my_pipeline.py` file in your IDE by using the solution file, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/solution/`:

cp /home/jupyter/training-data-analyst/quests/dataflow\_python/2\_Branching\_Pipelines/solution/my\_pipeline.py $BASE\_DIR

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `3f6612ba5c8b9b3c` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Create a custom Dataflow Flex Template container image

1. First, enable Kaniko cache use by default. Kaniko caches container build artifacts, so using this option speeds up subsequent builds. We will also use `pip3 freeze` to record the packages and their versions being used in our environment.

gcloud config set builds/use\_kaniko True

2. Next, we will create our **Dockerfile**. This will specify the code and the dependencies we need to use.

a. To complete this task, create a New File in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create New File, click on **File >> New >> Text File**.

c. Rename the file name as `Dockerfile`, to rename the file name right click on it.

d. Open `Dockerfile` file in the editor panel, click on the file to open it.

e. Copy the below code to the `Dockerfile` file and save it:

FROM gcr.io/dataflow-templates-base/python3-template-launcher-base
ARG WORKDIR=/dataflow/template
RUN mkdir -p ${WORKDIR}
WORKDIR ${WORKDIR}
RUN apt-get update && apt-get install -y libffi-dev && rm -rf /var/lib/apt/lists/\*
COPY my\_pipeline.py .
ENV FLEX\_TEMPLATE\_PYTHON\_PY\_FILE="${WORKDIR}/my\_pipeline.py"
RUN python3 -m pip install apache-beam[gcp]==2.60.0

3. Finally, use Cloud Build to build the container image:

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_IMAGE="gcr.io/$PROJECT\_ID/dataflow/my\_pipeline:latest"
gcloud builds submit --tag $TEMPLATE\_IMAGE .

This will take a few minutes to build and push the container.

Click **Check my progress** to verify the objective.
Create a custom Dataflow Flex Template container image

## Task 3. Create and stage the flex template

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `72148c74ecede44a` | Provenance: `extracted_page`

1. To run a template, you need to create a template spec file in a Cloud Storage containing all of the necessary information to run the job, such as the SDK information and metadata.

a. Create a **New File** in the `dataflow_python/2_Branching_Pipelines/lab` folder in the file explorer of your IDE.

b. To create **New File**, click on **File >> New >> Text File**.

c. Rename the file name as `metadata.json`, to rename the file name right click on it.

d. Open `metadata.json` file in the editor panel. To open the file right click on the `metadata.json` file then select **open With >> Editor**.

e. To complete this task, we need to create a `metadata.json` file in the following format that accounts for all of the input parameters your pipeline expects. Refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/2_Branching_Pipelines/solution/metadata.json) if you need. This does require you to write your own parameter regex checking. While not best practice, `".*"` will match on any input.

{
"name": "Your pipeline name",
"description": "Your pipeline description",
"parameters": [
{
"name": "inputPath",
"label": "Input file path.",
"helpText": "Path to events.json file.",
"regexes": [
".\*\\.json"
]
},
{
"name": "outputPath",
"label": "Output file location",
"helpText": "GCS Coldline Bucket location for raw data",
"regexes": [
"gs:\\/\\/[a-zA-z0-9\\-\\\_\\/]+"
]
},
{
"name": "tableName",
"label": "BigQuery output table",
"helpText": "BigQuery table spec to write to, in the form 'project:dataset.table'.",
"is\_optional": true,
"regexes": [
"[^:]+:[^.]+[.].+"
]
}
]
}

2. Then build and stage the actual template:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `bfc9da5a588ec7ce` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export TEMPLATE\_PATH="gs://${PROJECT\_ID}/templates/mytemplate.json"
# Will build and upload the template to GCS
gcloud dataflow flex-template build $TEMPLATE\_PATH \
--image "$TEMPLATE\_IMAGE" \
--sdk-language "PYTHON" \
--metadata-file "metadata.json"

3. Verify that the file has been uploaded to the template location in [Cloud Storage](https://console.cloud.google.com/storage/browser).

Click **Check my progress** to verify the objective.
Create and stage the Flex Template

## Task 4. Execute the template from the UI

To complete this task, follow the instructions below:

1. Go to the [Dataflow page](https://console.cloud.google.com/dataflow) in the Google Cloud console.
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a valid job name in the **Job name** field.
4. Set the **Regional endpoint** to .
5. Select **Custom template** from the **Dataflow template** drop-down menu.
6. Enter the Cloud Storage path to your **template file** in the template Cloud Storage path field.
7. Input the appropriate items under **Required parameter**

a. For **Input file path**, enter

b. For **Output file location**, enter

c. For **BigQuery output table**, enter
8. Scroll down to the **Worker region** field and set it to the lab specified region.
9. Uncheck the **Use default machine type** checkbox.
10. Under the machine configurations that appear, update the following:

- **Series**: Select **E2**.
    - **Machine type**: Select **e2-standard-2**.
11. Click **Run job**.

**Note:** You don't need to specify a staging bucket; Dataflow will create a private one in your project using your project number, similar to

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `38cc507b83969e6a` | Provenance: `extracted_page`

12. Examine the [Compute Engine](http://console.cloud.google.com/compute) console and you will see a temporary launcher VM that is created to execute your container and initiate your pipeline with the provided parameters.

## Task 5. Execute the template using gcloud

One of the benefits of using Dataflow templates is the ability to execute them from a wider variety of contexts, other than a development environment. To demonstrate this, use gcloud to execute a Dataflow template from the command line.

1. To complete this task, execute the following command in your terminal, modifying the parameters as appropriate:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export JOB\_NAME=mytemplate-$(date +%Y%m%H%M$S)
export TEMPLATE\_LOC=gs://${PROJECT\_ID}/templates/mytemplate.json
export INPUT\_PATH=gs://${PROJECT\_ID}/events.json
export OUTPUT\_PATH=gs://${PROJECT\_ID}-coldline/template\_output/
export BQ\_TABLE=${PROJECT\_ID}:logs.logs\_filtered
gcloud dataflow flex-template run ${JOB\_NAME} \
--region=$REGION \
--worker-machine-type e2-standard-2 \
--template-file-gcs-location ${TEMPLATE\_LOC} \
--parameters "inputPath=${INPUT\_PATH},outputPath=${OUTPUT\_PATH},tableName=${BQ\_TABLE}"

2. Ensure that your pipeline completes successfully.

Click **Check my progress** to verify the objective.
Execute the template from the UI and using gcloud

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

## [page] Overview
Source: https://www.skills.google/paths/16/course_sessions/46967774/labs/614264
ID: `23ca0c74cd11def0` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

