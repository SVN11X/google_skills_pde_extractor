# Serverless Data Processing with Dataflow - Branching Pipelines (Python)

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `lab_607639` (kind: `lab`, order: 31)
- Chunks: 10 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/229/labs/607639

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `30343087fb35acd6` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607639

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `f52dc2cec30e9db3` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `8a0ff4c5e6dc78cb` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `e27d9aa8d4999298` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `6ce891d98d92468a` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `a5180f3a5c936fda` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `022d766f54e42a6f` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `59aaf328437c2d35` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `159dbd33edb2056f` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `164db6ce0dac2d0f` | Provenance: `extracted_page`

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

