# Use Serverless for Apache Spark to Load BigQuery

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `lab_650808` (kind: `lab`, order: 40)
- Chunks: 7 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650808

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `63a142b55a4865e7` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650808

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `dd6dd735541c5691` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `83c10a46066e6b53` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `4f040b6870dbce60` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `217cfe6434f986d8` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `a6a7e380b6513837` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `2dcc50faaf96e50b` | Provenance: `extracted_page`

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

