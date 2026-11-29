# Serverless Data Processing with Dataflow - Monitoring, Logging and Error Reporting for Dataflow Jobs

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `lab_614234` (kind: `lab`, order: 16)
- Chunks: 10 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/264/labs/614234

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `a2b6f9a1c11e92c3` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614234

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `993093399914a8ea` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `840cbaaac46254ab` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `3b47025b84a750a9` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `6678f73669322d72` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `90ef53f8aa3d7eb8` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `bfc2a7dbf218511c` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `46c0e36f93e0074e` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `5ced98247e1d2733` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614234
ID: `d0f5bf0376b5d813` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

