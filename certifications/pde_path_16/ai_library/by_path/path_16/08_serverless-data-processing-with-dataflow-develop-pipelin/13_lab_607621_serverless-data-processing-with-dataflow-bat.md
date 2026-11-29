# Serverless Data Processing with Dataflow - Batch Analytics Pipelines with Dataflow (Python)

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `lab_607621` (kind: `lab`, order: 13)
- Chunks: 12 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/229/labs/607621

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `3ea6502dc084da46` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607621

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `56b6fb4e16dafdb5` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `c49491f17ebabf32` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `569cb340208287c0` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `ea11bdf5aec977ea` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `e0ee9d2f6e539b3b` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `31c20bda35547d07` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `0e223f86b4192230` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `8f95aa97e7e91604` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `473ede6b8420b49b` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `10f063c6fc3bbcc6` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `78706b0e7a2c0183` | Provenance: `extracted_page`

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

