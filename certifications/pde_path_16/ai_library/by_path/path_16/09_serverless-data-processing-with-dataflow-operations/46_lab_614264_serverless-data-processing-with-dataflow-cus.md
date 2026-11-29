# Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Python)

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `lab_614264` (kind: `lab`, order: 46)
- Chunks: 10 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/264/labs/614264

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `b675ada1f9f77072` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614264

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `ad91fa42c08353b5` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `aa0062a6bb8a73a3` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `b6cf10d1d4d46a4f` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `30f7b0252be425fb` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `4a7747f5ed84a369` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `2e83d60e66eb2903` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `5a4254ab4479252a` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `e3218fac2b5bc0f3` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614264
ID: `8a26e20536621b6c` | Provenance: `extracted_page`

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

