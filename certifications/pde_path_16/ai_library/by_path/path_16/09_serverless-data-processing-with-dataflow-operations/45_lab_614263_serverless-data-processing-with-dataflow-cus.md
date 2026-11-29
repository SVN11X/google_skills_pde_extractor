# Serverless Data Processing with Dataflow - Custom Dataflow Flex Templates (Java)

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `lab_614263` (kind: `lab`, order: 45)
- Chunks: 10 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/264/labs/614263

## [page] Overview
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `accc41ed669ee30f` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/264/labs/614263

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `69357a996f439048` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `10581c67c691f502` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `34d40082ef0e7f06` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `84a75af7d5251533` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `18e2c00b9b046ab1` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `bba13cea8c84b0d6` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `e9c1b25fff4963cc` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `4a9ac1ecb5d5b939` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/264/labs/614263
ID: `a3a35473f2a1a953` | Provenance: `extracted_page`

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

