# Serverless Data Processing with Dataflow - Using Dataflow for Streaming Analytics (Java)

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `lab_607622` (kind: `lab`, order: 14)
- Chunks: 14 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/229/labs/607622

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `40ed85a6b247ecdf` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607622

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `6179b7b693552143` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `b1779ff2b4f9bf69` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `51c552a783c1ee34` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `a2465ce965d769f5` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In previous labs, you used [TextIO.read()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.html) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `80f332984ca4a9cd` | Provenance: `extracted_page`

To read from Pub/Sub using Apache Beam’s IO connectors, open the file `StreamingMinuteTrafficPipeline.java` and add a transform to the pipeline that uses the [PubsubIO.readStrings()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.html#readStrings--) function. This function returns an instance of [PubsubIO.Read](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html), which has a method for specifying the source topic as well as the [timestamp attribute](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html#withTimestampAttribute-java.lang.String-). Note that there is already a command-line option for the Pub/Sub topic name. Set the timestamp attribute to “timestamp”, which corresponds to an attribute that will be added to each Pub/Sub message. In the event that message publication time is sufficient, this step would be unnecessary.

**Note:** Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e. late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload.You can see the client code generating the messages you'll use in [Github](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `675da3f590f353d4` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `ad31ebaafb4669d7` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `07d8e784251fd955` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `1b8291b2f6340f45` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `94b8098389f5cd4f` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `0b7b3f6dce0a8793` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `64801d27227a9ef2` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `8eef95487e36415c` | Provenance: `extracted_page`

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

