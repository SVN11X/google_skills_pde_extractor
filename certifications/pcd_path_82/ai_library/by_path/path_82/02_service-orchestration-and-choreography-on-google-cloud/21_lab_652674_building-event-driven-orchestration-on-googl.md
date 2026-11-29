# Building Event-Driven Orchestration on Google Cloud

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `lab_652674` (kind: `lab`, order: 21)
- Chunks: 30 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/465/labs/652674

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `dbd2b7ecee0fc37c` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/465/labs/652674

#### Checkpoints

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `f52a41583cf01d34` | Provenance: `extracted_page`

[Serverless computing](https://cloud.google.com/serverless) on Google Cloud lets you develop and deploy highly scalable applications on a fully managed serverless platform. Services are automatically scaled up and down depending on traffic.

[Service integration](https://cloud.google.com/service-integration) lets you easily integrate your services in an asynchronous, loosely coupled manner, allowing rapid innovation. [Eventarc](https://cloud.google.com/eventarc) lets you build event-driven architectures without requiring infrastructure management. [Workflows](https://cloud.google.com/workflows) lets you easily build reliable applications by orchestrating services and APIs. [Cloud Scheduler](https://cloud.google.com/scheduler) is a fully managed cron job service for scheduling your workloads. [Cloud Tasks](https://cloud.google.com/tasks) is a fully managed service for creating distributed task queues. Eventarc, Workflows, Cloud Scheduler, and Cloud Tasks help you integrate your services while maintaining observability, reliability, and security.

In this lab, you use [Workflows](https://cloud.google.com/workflows) to create a workflow that manages the process of creating thumbnails and extracting metadata from incoming images. [Eventarc](https://cloud.google.com/eventarc) detects when an image is uploaded to a [Cloud Storage](https://cloud.google.com/storage) bucket and starts an execution of your workflow.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `411db81be177252d` | Provenance: `extracted_page`

The workflow calls the [Cloud Vision](https://cloud.google.com/vision) API to analyze the uploaded photo. Cloud Vision determines whether the image is safe, detects text in the image, and provides labels for the image content. The vision data is extracted using a custom function created in [Cloud Run functions](https://cloud.google.com/functions). The extracted data is saved in [Firestore](https://cloud.google.com/firestore), Google Cloud's fully managed serverless document database. The workflow also uses Cloud Tasks to queue a task for creating a thumbnail.

[Cloud Build](https://cloud.google.com/build) is used to build three services that are deployed in [Cloud Run](https://cloud.google.com/run), a serverless platform for running containerized services. One of these services creates a thumbnail in response to the task created by the workflow.

The second service creates a photo collage of the most recent images. The collage service runs on a schedule created in Cloud Scheduler.

The third service is triggered by Eventarc when an image is deleted from the Cloud Storage bucket. This service will remove the metadata and thumbnail image for the deleted image.

### What you will learn

In this lab, you will learn to:

- Asynchronously trigger services and workflows using Eventarc.
- Orchestrate services and APIs using Workflows.
- Manage a distributed task queue using Cloud Tasks.
- Execute services on a schedule using Cloud Scheduler.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2e544a3eb724acca` | Provenance: `extracted_page`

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

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `e2506ed958631f71` | Provenance: `extracted_page`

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

## Task 1. Enable APIs and create Cloud Storage buckets

In this task, you enable required APIs. You also create two buckets in Cloud Storage: one for uploading images, and one to store images generated by your application.

### Enable APIs

1. To enable the required APIs, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `e0cfeb88e90790c3` | Provenance: `extracted_page`

gcloud services enable \
   workflows.googleapis.com \
   workflowexecutions.googleapis.com \
   eventarc.googleapis.com \
   tasks.googleapis.com \
   cloudscheduler.googleapis.com \
   storage.googleapis.com \
   vision.googleapis.com \
   run.googleapis.com \
   cloudfunctions.googleapis.com \
   firestore.googleapis.com \
   appengine.googleapis.com \
   cloudbuild.googleapis.com \
   artifactregistry.googleapis.com

This application uses several Google Cloud services, and you must enable each of the APIs for these services.

The APIs being enabled:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2f60a64fc41bf11e` | Provenance: `extracted_page`

- The [Workflows API](https://cloud.google.com/workflows/docs/reference/rest) manages the definitions of workflows. A workflow will run the primary process when a new image is uploaded.
   - The [Workflows Executions API](https://cloud.google.com/workflows/docs/reference/executions/rest) manages executions of workflows.
   - The [Eventarc API](https://cloud.google.com/eventarc/docs/reference/rest) manages Eventarc configuration. Eventarc will be used to detect images added to and deleted from a Cloud Storage bucket.
   - The [Cloud Tasks API](https://cloud.google.com/tasks/docs/reference/rest) creates and manages distributed tasks. A task will be created by the workflow to cause a thumbnail to be created.
   - The [Cloud Scheduler API](https://cloud.google.com/scheduler/docs/reference/rest) creates and manages scheduled cron jobs. A scheduled job will be used to create a collage for the latest images.
   - The [Cloud Storage API](https://cloud.google.com/storage/docs/json_api) creates and manages Cloud Storage buckets and objects.
   - The [Cloud Vision API](https://cloud.google.com/vision/docs/reference/rest) enables access to Google's machine learning vision features.
   - The [Cloud Run API](https://cloud.google.com/run/docs/reference/rest) creates and manages Cloud Run services. Cloud Run services are provided to create a thumbnail, delete an image, and create a collage.
   - The [Cloud Functions API](https://cloud.google.com/functions/docs/reference/rest) creates and manages functions. A function is used to extract information from the Cloud Vision response.
   - The [Firestore API](https://cloud.google.com/firestore/docs/reference/rest) creates and manages Firestore databases.
   - The [App Engine

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `4661dda1b1060d8b` | Provenance: `extracted_page`

API](https://cloud.google.com/appengine/docs/admin-api/reference/rest) creates and manages App Engine applications. The App Engine API is required to enable Firestore.
   - The [Cloud Build API](https://cloud.google.com/build/docs/api/reference/rest) manages application builds.
   - The [Artifact Registry API](https://cloud.google.com/artifact-registry/docs/reference/rest) manages build artifacts and registries.

### Create Cloud Storage buckets

1. In Cloud Shell, create a Cloud Storage bucket for uploading images:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${UPLOAD\_BUCKET}
   gcloud storage buckets update \
   gs://${UPLOAD\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${UPLOAD\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer

These commands create a public regional bucket with uniform access. Each time an image is copied to the bucket, a workflow will be started to analyze the photo and store the metadata and a thumbnail image.
2. Create a second Cloud Storage bucket for images generated by the image applications:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${GENERATED\_BUCKET}
   gcloud storage buckets update \
   gs://${GENERATED\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${GENERATED\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer
3. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Storage > Buckets**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `1434c6aab82c3681` | Provenance: `extracted_page`

The two buckets that you created are shown.

Click *Check my progress* to verify the objective.
   Create Cloud Storage buckets

## Task 2. Create the Firestore database

In this task, you create the [Firestore](https://cloud.google.com/firestore) database that will store image metadata.

### Create the database

1. To create the Firestore database, in Cloud Shell, run the following command:

export FIRESTORE\_LOCATION={{{project\_0.default\_region|set at lab start}}}
   gcloud firestore databases create \
   --location=${FIRESTORE\_LOCATION} \
   --type=firestore-native

A Firestore collection named **images** will be used to store image metadata. The collage service will search the database to find the most recent images with thumbnails to create the collage.

After the database is created, you must create an index to support this search.

### Create the Firestore composite index

A [Firestore composite index](https://cloud.google.com/firestore/docs/concepts/index-overview?&_ga=2.264316239.-1547465231.1659479797#composite_indexes) is used when you need a single query to reference multiple fields.

1. To create the composite index, run the following command:

gcloud firestore indexes composite create \
   --collection-group=images \
   --field-config field-path=thumbnail,order=descending \
   --field-config field-path=created,order=descending \
   --async

This index will let the collage service find the most recent images that have thumbnails.

The *--async* parameter indicates that you do not want to wait for the operation to complete.
2. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
3. Click on your database id `(default)` and from the left pane click **Indexes**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b7b6185a006af430` | Provenance: `extracted_page`

You should see that the index on the *images* collection is being created.

**Note:** Creating the search index may take several minutes. You can continue with the lab before the index creation is completed.

Click *Check my progress* to verify the objective.
   Create the Firestore database and composite index

## Task 3. Create the thumbnail task queue

In this task, you create a [Cloud Tasks](https://cloud.google.com/tasks) queue for requesting thumbnail creation by the create-thumbnail service.

1. To create the task queue, in Cloud Shell, enter the following command:

export QUEUE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud tasks queues create thumbnail-task-queue \
   --location=${QUEUE\_REGION}
2. On the Google Cloud console title bar, in the **Search** field, type **Cloud Tasks**, click **Search**, and then click **Cloud Tasks**.

The queue named *thumbnail-task-queue* has been created.

Click *Check my progress* to verify the objective.
   Create the Cloud Tasks queue

## Task 4. Deploy the Cloud Run services

In this task, you build and deploy the Cloud Run services that will be used by the image application.

### Clone the source code repository

1. In Cloud Shell, clone the git repository:

git clone --depth=1 https://github.com/GoogleCloudPlatform/training-data-analyst
2. Create a soft link shortcut to the root directory for this lab:

ln -s ~/training-data-analyst/courses/orchestration-and-choreography/lab1 ~/code

### Create a repository in Artifact Registry

[Artifact Registry](https://cloud.google.com/artifact-registry) is the next generation of *Container Registry*. You can store build artifacts inside an Artifact Registry repository.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `06edd2d37938da91` | Provenance: `extracted_page`

1. To create an Artifact Registry repository for [Docker](https://www.docker.com/) images, in Cloud Shell, run the following command:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud artifacts repositories create ${REPO\_NAME} \
   --location=${REPO\_REGION} --repository-format=docker

### Build and deploy the create-thumbnail service

The thumbnail service creates a thumbnail for an uploaded image and stores it in the generated-images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, Navigate to `~/code/cloud-run/create-thumbnail` and examine the files for the *create-thumbnail* service.

The directory contains three files:

- ***package.json*** holds metadata relevant to building your [Node.js](https://nodejs.org/) application. It defines the command that starts the application (*node index.js*) and specifies the versions of packages used by the code.
   - **Dockerfile** specifies the starting image () and contains the list of commands that are run to build the container image that will host our service. The installation includes installing [Imagemagick](https://imagemagick.org/), which will be used to create thumbnail images from uploaded images.
   - **index.js** contains the code for the service.
3. Click **Open Terminal**.
4. To build the create-thumbnail service Docker image using [Cloud Build](https://cloud.google.com/build), in Cloud Shell, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `38c48d995ed87ce1` | Provenance: `extracted_page`

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   cd ~/code/cloud-run/create-thumbnail
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME}

The service is built and stored in the Artifact Registry repository.
5. To deploy the service using [Cloud Run](https://cloud.google.com/run), in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-thumbnail
   gcloud config set run/region ${THUMBNAIL\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${THUMBNAIL\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

The *generated-images* bucket name is passed to the application using an environment variable.

### Build and deploy the collage service

The collage service combines the most recently uploaded images into a collage and stores the collage in the generated images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/create-collage` and examine the files for the *create-collage* service.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `4c4ede5da8d7b7fe` | Provenance: `extracted_page`

This directory contains three files: *package.json*, *index.js*, and *Dockerfile*.
3. Click **Open Terminal**.
4. To build and deploy the create-collage service Docker image, in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_NAME=create-collage
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-collage
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME}
   gcloud config set run/region ${COLLAGE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${COLLAGE\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

### Build and deploy the delete image service

The delete image service removes the thumbnail image from the generated images bucket and deletes the image metadata from the database.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/delete-image` and examine the files for the *delete-image* service.

This directory only contains two files: *package.json* and *index.js*. There's no *Dockerfile*.

Instead of building and publishing the container manually, this lab relies on [Google Cloud Buildpacks](https://github.com/GoogleCloudPlatform/buildpacks) to automatically build the container.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `aaa3a2776f2d2a78` | Provenance: `extracted_page`

Also note that the service parses the request as a [CloudEvent](https://cloud.google.com/eventarc/docs/cloudevents). Eventarc sends events using the standard CloudEvent format.
3. Click **Open Terminal**.
4. To build and deploy the *delete-image* service to *Cloud Run* using *Google Cloud Buildpacks*, in Cloud Shell, run the following commands:

export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE\_NAME=delete-image
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/delete-image
   npm install
   gcloud config set run/region ${DELETE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${DELETE\_SERVICE\_NAME} \
   --source . \
   --no-allow-unauthenticated \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

*gcloud run deploy* warns that an *Artifact Registry* Docker repository must be created for images created by *Google Cloud Buildpacks*.
5. When asked if you want to continue, enter `Y`.

### Examine the artifact repositories and Cloud Run services

1. On the Google Cloud console title bar, in the **Search** field, type **Artifact Registry**, click **Search**, and then click **Artifact Registry**.

The repository you created (*image-app-repo*) and the repository created by Google Cloud Buildpacks (*cloud-run-source-deploy*) are in the Artifact Registry.
2. Click **image-app-repo**.

Stored in *image-app-repo* are the Docker images you just built for the *create-collage* and *create-thumbnail* services.
3. Return to **Artifact Registry > Repositories**, and then click **cloud-run-source-deploy**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2f0d9ec483885442` | Provenance: `extracted_page`

The repository contains the *delete-image* Docker image that was automatically created by Google Cloud Buildpacks.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**.

All three services have been deployed.

Click *Check my progress* to verify the objective.
   Create the repository and deploy the Cloud Run services

## Task 5. Create a function to parse the Cloud Vision response

In this task, you create a [Cloud Run function](https://cloud.google.com/functions) to parse the image data returned by the *Cloud Vision* API.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Editor, navigate to `~/code/cloud-functions/extract-image-metadata` and examine the files for the *extract-image-metadata* function.

The Node.js service contains *index.js* and *package.json* files. Cloud Run functions automatically uses *Buildpacks* to create the container, so no Dockerfile is required.
3. Click **Open Terminal**.
4. To deploy the function, in Cloud Shell, run the following command:

export EXTRACT\_FUNCTION\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   cd ~/code/cloud-functions/${EXTRACT\_FUNCTION\_NAME}
   gcloud config set functions/region ${EXTRACT\_FUNCTION\_REGION}
   gcloud functions deploy ${EXTRACT\_FUNCTION\_NAME} \
   --gen2 \
   --source . \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --entry-point=extract\_image\_metadata \
   --trigger-http \
   --no-allow-unauthenticated

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2ac7b537a4093d3d` | Provenance: `extracted_page`

**Note:** If the deploy indicates that repository metadata could not be retrieved, try a few more times until the function deployment works.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.

The *extract-image-metadata* function has been deployed.

Click *Check my progress* to verify the objective.
   Create the function to parse the Cloud Vision response

## Task 6. Create the workflow

In this task, you create a workflow to orchestrate your service and API calls.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/workflows` and examine the *image-add-workflow.yaml* [YAML](https://yaml.org/) file.

The workflow specifies a series of steps to be performed when the workflow is initiated. Here are the non-logging steps:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `52582d763ede7b1e` | Provenance: `extracted_page`

- *init* assigns variables that will be used in the workflow. *bucket* and *filename* are populated with values passed by Eventarc when the workflow is called. *projectId* gets the project ID value from an environment variable that is automatically populated for a workflow.
   - *imageAnalysisCall* calls the Cloud Vision API to analyze the uploaded image.
   - *extractImageMetadata* calls a Cloud Run function to extract the important information out of the Cloud Vision API call response.
   - *checkSafety* exits the workflow when the Cloud Vision API determines that the image is unsafe.
   - *storeMetadata* calls the Firestore API to store the image metadata.
   - *getThumbnailService* calls a [Cloud Run connector](https://cloud.google.com/workflows/docs/reference/googleapis/run/v2/projects.locations.services/get) to find the URL of the create-thumbnail Cloud Run service.
   - *queueThumbnail* uses a [Cloud Tasks connector](https://cloud.google.com/workflows/docs/reference/googleapis/cloudtasks/v2/projects.locations.queues.tasks/create) to create a task to asynchronously call the thumbnail service.
   - *completed* ends the workflow, returning the identifier of the workflow execution.
3. Click **Open Terminal**.
4. The `workflows-sa` service account and its **roles/iam.serviceAccountUser** self-impersonation permission (so *Cloud Tasks* can send requests using the workflow service account identity) are pre-configured for this lab. To add the remaining workflow permissions, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `221db6393cd32ba7` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/datastore.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudtasks.enqueuer" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/logging.logWriter" \
   --condition=None

The roles permit the following functionality:

- **roles/datastore.user** lets the workflow write documents to Firestore.
   - **roles/cloudtasks.enqueuer** lets the workflow create a Cloud Task.
   - **roles/logging.logWriter** lets the workflow log variables to Cloud Logging.
5. To add permissions to call the function and Cloud Run service, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `57603a4d2ed2fca5` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   gcloud functions add-iam-policy-binding ${EXTRACT\_FUNCTION\_NAME} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudfunctions.invoker"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.viewer"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

If asked, Would you like to run this command and additionally grant permission to invoke function [extract-image-metadata] (Y/n)?, enter `Y`.

These additional roles permit the following functionality:

- **roles/cloudfunctions.invoker** lets the workflow call the function that extracts the metadata from the Cloud Vision response.
   - **roles/run.viewer** lets the workflow query the thumbnail service details.
   - **roles/run.invoker** lets the workflow service account call the thumbnail service. The service account will be used by *Cloud Tasks* when calling the service.
6. To deploy the workflow, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `0de7cae836eec9c5` | Provenance: `extracted_page`

export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOWS\_SA=workflows-sa
   cd ~/code/workflows
   gcloud workflows deploy ${WORKFLOW\_NAME} \
   --source=${WORKFLOW\_NAME}.yaml \
   --location=${WORKFLOW\_REGION} \
   --service-account="${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

**Note:** If the command fails with Workflows service agent does not exist. Re-deploy the workflow.
7. On the Google Cloud console title bar, in the **Search** field, type **Workflows**, click **Search**, and then click **Workflows**.
8. Click the **Pin** icon next to **Workflows**.
9. Click **image-add-workflow**, and then click the **Source** tab.

The left pane displays the code for the workflow, and the right pane displays a flow visualization for the steps of the workflow.

Click *Check my progress* to verify the objective.
   Create the workflow

## Task 7. Create an Eventarc trigger to start the workflow

In this task, you will create an [Eventarc](https://cloud.google.com/eventarc) trigger that runs the workflow when a file is added to the *uploaded-images* bucket.

1. The `workflow-trigger-sa` service account is pre-configured for this lab. To grant it the necessary permissions, in Cloud Shell, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `680ac60df69741a5` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/workflows.invoker" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None

These commands grant the *workflow-trigger-sa* service account roles to receive events and invoke workflows.
2. To grant the Cloud Storage service account permission to create events, run the following commands:

export PROJECT\_NUMBER=$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)")
   gcloud beta services identity create --service=storage.googleapis.com --project=$GOOGLE\_CLOUD\_PROJECT
   gcloud projects add-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role='roles/pubsub.publisher' \
   --condition=None

These commands retrieve the Cloud Storage service account and add the permission to publish Pub/Sub events.
3. To create the trigger, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `703a261d32f9383c` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud eventarc triggers create image-add-trigger \
   --location=${WORKFLOW\_TRIGGER\_REGION} \
   --destination-workflow=${WORKFLOW\_NAME} \
   --destination-workflow-location=${WORKFLOW\_REGION} \
   --event-filters="type=google.cloud.storage.object.v1.finalized" \
   --event-filters="bucket=${UPLOAD\_BUCKET}" \
   --service-account="${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

This trigger will call the workflow whenever a file is written to the *uploaded-images* bucket.

**Note:** If you receive a permissions propagation error when creating the trigger, a permission may not have been propagated to Eventarc yet. Retrying the trigger creation once or twice should work.

Click *Check my progress* to verify the objective.
   Create the Eventarc trigger to start the workflow

## Task 8. Test the add image workflow

In this task, you test the steps that occur when an image is added to the *uploaded-images* bucket.

1. To upload an image to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=neon.jpg
   gcloud storage cp ~/code/images/${IMAGE\_NAME} gs://${UPLOAD\_BUCKET}

When the upload finishes, Eventarc detects the upload and starts the workflow.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Workflows > Workflows**.
3. Click **image-add-workflow**, and then click the **Executions** tab.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b6718f7e4b63fd27` | Provenance: `extracted_page`

You should soon see a workflow execution.

**Note:** It may take a minute or two for the execution to start.
4. Click the **execution ID** to open the **Execution Details** page.

This page shows the details of the workflow execution.

The Input pane shows the contents of the Cloud Storage event that was sent by the Eventarc trigger.

The Output pane shows the values that were returned at the end of the workflow.

The Logs pane shows log entries created by the workflow.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.
6. Click **extract-image-metadata**.

This dashboard shows details about the function used to extract the information from the Cloud Vision response.
7. Click the **Logs** tab.

Logged data from the function execution is found here. The labels and text for the image were logged.
8. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
9. Click **(default)**.

The images collection should show a document named **neon.jpg** that was written by the workflow. The labels attached to the image and the text found within the image are shown.
10. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **create-thumbnail**.

This dashboard shows information about the *create-thumbnail* service.
11. Click the **Logs** tab.

Data logged from the service execution is found here.
12. In Cloud Shell, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b08d091d9320320f` | Provenance: `extracted_page`

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
    export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
    export IMAGE\_NAME=neon.jpg
    echo "uploaded image: https://storage.googleapis.com/${UPLOAD\_BUCKET}/${IMAGE\_NAME}"
    echo "generated image: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
    echo "Listing of generated-images bucket:"
    gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should have a thumbnail created by the *create-thumbnail* service. You can click the links within Cloud Shell to open a new tab and see the uploaded and generated images.

**Note:** It may take a short time before the generated image shows up in the bucket and listing.

Click *Check my progress* to verify the objective.
    Test the add image workflow

## Task 9. Add a scheduled job to create a collage

In this task, you will create a [Cloud Scheduler](https://cloud.google.com/scheduler) job to periodically create a collage of the most recently uploaded photos.

### Upload images

1. To upload more images to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage cp ~/code/images/alley.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/desktop.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/rainbow.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/vegas.jpg \
   gs://${UPLOAD\_BUCKET}

The workflow will run for each image, resulting in a thumbnail for each image.
2. The `collage-schedule-sa` service account is pre-configured for this lab. To grant it permission to call the `create-collage` service, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `40bfb93c274ff089` | Provenance: `extracted_page`

export COLLAGE\_SCHED\_SA=collage-schedule-sa
   export COLLAGE\_SERVICE=create-collage
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud run services add-iam-policy-binding ${COLLAGE\_SERVICE} \
   --region=${COLLAGE\_SERVICE\_REGION} \
   --member="serviceAccount:${COLLAGE\_SCHED\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"
3. To retrieve the service URL for the *create-collage* service, in Cloud Shell, run the following command:

export SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export SERVICE\_NAME=create-collage
   gcloud run services describe ${SERVICE\_NAME} \
   --platform managed \
   --region ${SERVICE\_REGION} \
   --format 'value(status.url)'

Copy the URL into the clipboard. You will need this URL when creating the scheduled job.
4. On the Google Cloud console title bar, in the **Search** field, type **Cloud Scheduler**, click **Search**, and then click **Cloud Scheduler**.
5. Click **+Create Job**.
6. Specify the following schedule settings:

| Property | Value |
   | --- | --- |
   | Name | **collage-schedule** |
   | Region | *select* |
   | Frequency | **\* \* \* \* \*** |
   | Timezone | search for **UTC** and then select **Coordinated Universal Time (UTC)** |

The frequency specifies the schedule in **unix-cron** format. **\* \* \* \* \*** specifies that the job will run once a minute.

The frequency of once a minute is chosen for ease of testing.
7. Click **Continue**, and then select the **Target type** of **HTTP**.
8. Specify the following execution settings:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `27e04d4d5538720e` | Provenance: `extracted_page`

| Property | Value |
   | --- | --- |
   | URL | *paste the create-collage service URL* |
   | HTTP method | select **POST** |
   | Auth header | select **Add OIDC token** |
   | Service account | select **collage-schedule-sa** |
   | Audience | *paste the create-collage service URL* |
9. Click **Continue**, and then click **Create**.

The *collage-schedule* job is displayed on the Cloud Scheduler Jobs page.

The job should run within a minute.
10. Click **Refresh** until the *collage-schedule* job shows a check mark, indicating success.

Click *Check my progress* to verify the objective.
Add a scheduled job to create the collage

1. In Cloud Shell, run the following commands:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=collage.png
   echo "generated collage: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
   echo "Listing of generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should now include the *collage.png* file. You can click the "generated collage" link within Cloud Shell to open a new tab and see the collage.

A file copied into Cloud Storage is available immediately after the file upload process completes, so the link should work immediately after the scheduled job completes. When you list the bucket contents, the file may not show up until a short time later.

## Task 10. Trigger a service to delete image files and metadata

In this task, you will create an Eventarc trigger to remove the associated thumbnail image and remove the Firestore document when an image is deleted from the *uploaded-images* bucket.

### Create service account and manage roles

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `8bdb39cd4c2b959f` | Provenance: `extracted_page`

1. The `delete-image-trigger-sa` service account is pre-configured for this lab. To grant the *delete-image* trigger the necessary permissions, in Cloud Shell, run the following command:

export DELETE\_TRIGGER\_SA=delete-image-trigger-sa
   export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE=delete-image
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None
   gcloud run services add-iam-policy-binding ${DELETE\_SERVICE} \
   --region=${DELETE\_SERVICE\_REGION} \
   --member="serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

These commands grant the *delete-image-trigger-sa* service account permissions to receive events and invoke the *delete-image* service.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run**, and then click **delete-image**.
3. On the Service details page, click the the **Triggers** tab.
4. Click **+ Add Trigger**, and then select **Cloud Storage trigger**.
5. Specify the following trigger settings:

| Property | Value |
   | --- | --- |
   | Trigger name | **image-delete-trigger** |
   | Event type | select **google.cloud.storage.object.v1.deleted** |
   | Bucket | click **Browse**, then select the **uploaded-images** bucket, and then click **Select** |
   | Service account | select the **delete-image-trigger-sa** service account |
   | Service URL path | **/** |
6. The required Pub/Sub role is pre-configured for this lab (click **Grant** only if prompted).
7. Click **Save Trigger**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `0ed30b31bb21bd72` | Provenance: `extracted_page`

This trigger will call the *delete-image* service whenever a file is deleted from the *uploaded-images* bucket.

**Note:** If you get an error message indicating that a region violates a constraint on the trigger resource, it is possible that you have selected the incorrect Cloud Storage bucket. Try the creation process again, and confirm the selection of the uploaded-images bucket.

Click *Check my progress* to verify the objective.
Trigger a service to delete image files and metadata

### Test image deletion

1. To list an image in the Cloud Storage buckets and the corresponding document in Firestore, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

These commands display the Cloud Storage and Firestore details for a single image. Next, we remove that image.
2. To delete an image in the *uploaded-images* bucket, run the following command:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   gcloud storage rm gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `edaf5c9c5ebfd98a` | Provenance: `extracted_page`

Eventarc will detect the removed file and call the *image-delete* service, which removes the thumbnail and Firestore document.
3. To check whether the thumbnail and Firestore document have been removed, run the same commands you ran earlier:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

The items have been removed.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **delete-image**.
5. Click **Logs**.

The logs for the *delete-image* service show that the thumbnail was deleted from the *generated-images* bucket, and the Firestore document was deleted from the database.

## Congratulations!

You successfully used Eventarc to trigger services and workflows. You orchestrated services and APIs using Workflows. You created and used a distributed task queue using Cloud Tasks. Finally, you created a job to run a service using Cloud Scheduler.

### Next Steps/Learn More

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `fedc4cb63de0576d` | Provenance: `extracted_page`

- Learn how you can use [Cloud Run](https://cloud.google.com/run) to build your own applications in our [Application Development with Cloud Run](https://skills.google/course_templates/371) course.
- Find out more about how Google Cloud enables serverless architectures with videos from the [Serverless Expeditions](http://goo.gle/ServerlessExpeditions) team!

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

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

