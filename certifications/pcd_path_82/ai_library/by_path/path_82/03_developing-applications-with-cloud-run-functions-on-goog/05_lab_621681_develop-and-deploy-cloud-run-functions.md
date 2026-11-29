# Develop and Deploy Cloud Run Functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `lab_621681` (kind: `lab`, order: 5)
- Chunks: 16 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/505/labs/621681

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `6f0bcee982f2ff05` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/505/labs/621681

#### Checkpoints

Create an HTTP function

Check my progress

/ 35

Create a Cloud Storage function

Check my progress

/ 35

Create function revisions

Check my progress

/ 30

Create an HTTP function

Check my progress

/ 35

Create a Cloud Storage function

Check my progress

/ 35

Create function revisions

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions is the latest version of [Google Cloud Run functions](https://cloud.google.com/functions), Google Cloud's Functions-as-a-Service offering. This version comes with an advanced feature set and is powered by [Cloud Run](https://cloud.google.com/run) and [Eventarc](https://cloud.google.com/eventarc/docs), giving you more advanced control over performance and scalability, and more control around the functions runtime and triggers from over 90+ event sources.

In this lab, you create Cloud Run functions that respond to HTTP requests, and event-driven functions that are triggered by Cloud Storage events. You will also deploy multiple revisions of a Cloud Run function and explore new settings.

### What's New?

This new version of Cloud Run functions provides an enhanced FaaS experience powered by Cloud Run, Cloud Build, Artifact Registry, and Eventarc.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `840b27869d4683d2` | Provenance: `extracted_page`

- **Longer request processing:** Run your Cloud Run functions longer than the 5-minute default, making it easier to run longer request workloads such as processing large streams of data from Cloud Storage or BigQuery. For HTTP functions, this is up to 60 minutes. For event-driven functions, this is up to 10 minutes.
- **Larger instances:** Take advantage of up to 16 GB of RAM and 4 vCPUs on Cloud Run functions allowing larger in-memory, compute-intensive, and more parallel workloads.
- **Concurrency:** Process up to 1000 concurrent requests with a single function instance, minimizing cold starts and improving latency when scaling.
- **Minimum instances:** Provide for pre-warmed instances to cut your cold starts and make sure the bootstrap time of your application does not affect application performance.
- **Traffic splitting:** Support multiple versions of your functions, split traffic between different versions and roll your function back to a prior version.

## Objectives

In this lab, you:

- Write a function that responds to HTTP requests, and deploy the function using Google Cloud console.
- Write a function that responds to Cloud Storage events, and deploy the function from your local Cloud Shell environment.
- Write unit tests for your function and test your function locally.
- Deploy multiple revisions of a Cloud Run function using the Google Cloud console.
- Test the latest revision of your function and verify it works as expected.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `125cfc34c983aa3c` | Provenance: `extracted_page`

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
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `49ad15927ee08623` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Enable APIs

Before you create Cloud Run functions, you must enable the relevant APIs.

1. Sign in to the Google Cloud console with your lab credentials, and open the Cloud Shell terminal window.
2. Run the following commands in Cloud Shell to set your Project ID and Region environment variables:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
3. Run the following command to enable all necessary service APIs.

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   storage.googleapis.com \
   pubsub.googleapis.com
4. If prompted, click **Authorize**.

## Task 2. Create an HTTP function

For the first function, you create an authenticated Node.js function that responds to HTTP requests to convert a temperature value from Fahrenheit to Celsius, and respond with the converted temperature value.

### Create the function

1. To access Cloud Run functions, on the **Navigation menu** (), click **Cloud Run > Services**.

**Note:** If Cloud Run is not listed in the navigation menu, click View All Products. Scroll to the section on Serverless, click the favorite next to Cloud Run, and then click Cloud Run.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `460c5a67c17b1610` | Provenance: `extracted_page`

You are redirected to **Cloud Run** in the console.
2. Click **Write a Function**.
3. For **Service name**, type `temperature-converter`.
4. For **Region**, select the  region.
5. For **Runtine**, select the latest version of the Node.js language runtime.
6. For **Authentication**, select **Require authentication**.
7. Scroll to the bottom and expand **Containers, Networking, Security**.
8. For **Revision scaling**, for **Maximum number of instances**, enter 1.
9. Leave the remaining settings as their defaults, and click **Create**.
10. For **Function entry point**, type `convertTemp`.
11. In the Inline Editor, replace any existing sample code with the following code in the `index.js` file:

const functions = require('@google-cloud/functions-framework');
    functions.http('convertTemp', (req, res) => {
    var dirn = req.query.convert;
    var ctemp = (req.query.temp - 32) \* 5/9;
    var target\_unit = 'Celsius';
    if (req.query.temp === undefined) {
    res.status(400);
    res.send('Temperature value not supplied in request.');
    }
    if (dirn === undefined)
    dirn = process.env.TEMP\_CONVERT\_TO;
    if (dirn === 'ctof') {
    ctemp = (req.query.temp \* 9/5) + 32;
    target\_unit = 'Fahrenheit';
    }
    res.send(`Temperature in ${target\_unit} is: ${ctemp.toFixed(2)}.`);
    });

This is a simple HTTP function in Node.js that converts a temperature value in Fahrenheit or Celsius passed in the request and responds with the converted value.
12. In the Inline Editor, replace any existing sample code with the following code in the `package.json` file:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `d23d31025facf7d1` | Provenance: `extracted_page`

{
    "name": "temperature-converter",
    "version": "1.0.0",
    "dependencies": {
    "@google-cloud/functions-framework": "^3.0.0"
    }
    }
    Functions framework is an open source FaaS (function as a service) framework and library that lets you write lightweight functions that run in different environments that include Cloud Run functions, your local development machine, and Cloud Run.

For more information, view the [functions framework documentation](https://cloud.google.com/functions/docs/functions-framework).

### Deploy and test the function

1. To deploy the function, click **Save and redeploy**. Wait until the Cloud Build and underlying Cloud Run service is created.

After the function is deployed, a green check mark is displayed next to the function name in the Cloud Run Services page.
2. In Cloud Shell, retrieve the HTTP URI of the function and store it in an environment variable:

FUNCTION\_URI=$(gcloud run services describe temperature-converter --region $REGION --format 'value(status.url)'); echo $FUNCTION\_URI
3. In Cloud Shell, test the function with the following command:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=70"

You should see the following message as a response:

Temperature in Celsius is: 21.11.
4. Rerun the command passing in the temperature value in Celsius and the conversion unit:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=21.11&convert=ctof"

You should see the following message as a response:

Temperature in Fahrenheit is: 70.00.

Click **Check my progress** to verify the objective.
Create an HTTP function

## Task 3. Create a Cloud Storage function

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `321d5935361edeb3` | Provenance: `extracted_page`

In this task, you create an event-driven function in Node.js that responds to events from a Cloud Storage bucket.

### Setup

To use Cloud Storage triggers with Cloud Run functions, the Cloud Storage service agent must have the Pub/Sub Publisher (`roles/pubsub.publisher`) IAM role on your project.

Cloud Storage functions are based on Pub/Sub notifications from Cloud Storage, and support the `finalize`, `delete`, `archive`, and `metadata update` event types.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')
2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver"
3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role='roles/pubsub.publisher'
4. To trigger the function in a later task, you will upload a file to Cloud Storage. Copy this file that contains sample temperature data to your Cloud Shell environment:

gcloud storage cp gs://cloud-training/CBL491/data/average-temps.csv .

### Create the function

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `d437ba2c2eed1a94` | Provenance: `extracted_page`

1. In this subtask, you develop a function locally in Cloud Shell. Create a directory and navigate to it:

mkdir ~/temp-data-checker && cd $\_
2. Create the `index.js` and `package.json` files for your Node.js function:

touch index.js && touch package.json
3. In the Cloud Shell toolbar, click **Open Editor**.

You can switch between Cloud Shell and the code editor using **Open Editor** and **Open Terminal**, or click **Open in new window** to leave the editor open in a separate tab.
4. In the editor **Explorer**, expand the `temp-data-checker` folder.
5. Add the following code to the `temp-data-checker/index.js` file:

const functions = require('@google-cloud/functions-framework');
   // Register a CloudEvent callback with the Functions Framework that will
   // be triggered by Cloud Storage events.
   functions.cloudEvent('checkTempData', cloudEvent => {
   console.log(`Event ID: ${cloudEvent.id}`);
   console.log(`Event Type: ${cloudEvent.type}`);
   const file = cloudEvent.data;
   console.log(`Bucket: ${file.bucket}`);
   console.log(`File: ${file.name}`);
   console.log(`Created: ${file.timeCreated}`);
   });
   The function uses `console.log` statements to log messages to stdout. Cloud Run functions includes simple runtime logging by default. Log messages are picked up and parsed by Cloud Run functions and sent to Cloud Logging, where they can be viewed in the Cloud console.
6. To specify dependencies and other package information for your Node.js function, add the following content to the `temp-data-checker/package.json` file:

{
   "name": "temperature-data-checker",
   "version": "0.0.1",
   "main": "index.js",
   "dependencies": {
   "@google-cloud/functions-framework": "^2.1.0"
   }
   }

### Deploy the function

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `3e4d16b7382578d7` | Provenance: `extracted_page`

1. Return to the Cloud Shell terminal window, and then set an environment variable for the bucket name:

BUCKET="gs://gcf-temperature-data-$PROJECT\_ID"
2. Create a Cloud Storage bucket to store our temperature data file:

gcloud storage buckets create -l $REGION $BUCKET
3. Granted the required role to the Eventarc service agent:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role="roles/eventarc.serviceAgent"
4. To deploy the function, execute the following command in Cloud Shell:

gcloud functions deploy temperature-data-checker \
   --gen2 \
   --runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --entry-point checkTempData \
   --source . \
   --region $REGION \
   --trigger-bucket $BUCKET \
   --trigger-location $REGION \
   --max-instances 1

By specifying the `trigger-bucket`, every change to the files in this bucket will trigger function execution.

**Note:** If you see a permissions error, please wait a few minutes, and try the deployment again. It takes some time for the APIs to be enabled.
5. Verify that the function was deployed successfully.

### Test the function

1. Test the function by uploading the temperature data file to the Cloud Storage bucket:

gcloud storage cp ~/average-temps.csv $BUCKET/average-temps.csv
2. Run the following command. You should see information from the received CloudEvent in the logs:

gcloud functions logs read temperature-data-checker \
   --region $REGION --gen2 --limit=100 --format "value(log)"
   **Note:** It may take a minute for the logs to generate.

You should see output similar to the following:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `65eb8151371b815e` | Provenance: `extracted_page`

Created: 2024-08-28T13:18:34.980Z
   File: average-temps.csv
   Bucket: gcf-temperature-data-cf-project
   Event Type: google.cloud.storage.object.v1.finalized
   Event ID: 5834307012388233
   The Cloud Storage function created in this lab extracts metadata about the bucket and resource that was created. To extract and process the data with downstream services, use the [Cloud Storage client libraries](https://cloud.google.com/storage/docs/reference/libraries) for your language runtime.

Click **Check my progress** to verify the objective.
Create a Cloud Storage function

## Task 4. Local development and testing

Cloud Run functions supports several methods of running your functions outside of Cloud Run functions itself. This is useful during iterative development, pre-deployment testing in local environments, data locality compliance, and multi-cloud deployments.

In this task, you modify an existing HTTP function, develop unit and integration tests, and test the function locally before deploying the function to Cloud Run functions.

### Download the function source code

1. To access Cloud Run functions, in the **Navigation menu** (), click **Cloud Run > Overview**.
2. To view the details of the **temperature-converter** function, select it's name.
3. To view the function source code, click the **SOURCE** tab.
4. Click **Download archive**, and save the zip file in a folder on your computer renaming it to `function-source.zip`.
5. In the Cloud Shell toolbar, click the **More** menu (), and select **Upload**.
6. In the **Upload** dialog, click **Choose Files**.
7. Select the zip file from the folder that you downloaded previously, click **Open**, and then click **Upload** in the dialog.
8. After the file is uploaded, in Cloud Shell, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `96991c7d1996fcea` | Provenance: `extracted_page`

mkdir ~/temp-data-converter && cd $\_
9. Extract the contents of the .zip file:

unzip ../function-source.zip

### Add unit tests to the function code

Let's first add some unit tests to the temperature-convert function.

1. Create a directory that will contain all the function tests, and the unit test source file:

mkdir tests && touch tests/unit.http.test.js
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the editor, add the following code to the `temp-data-converter/tests/unit.http.test.js` file. The test code creates a mock that wraps HTTP requests and responses and uses Sinon stubs to interpret the responses received from the function.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `91f6ee4036d75a33` | Provenance: `extracted_page`

const {getFunction} = require('@google-cloud/functions-framework/testing');
   describe('functions\_convert\_temperature\_http', () => {
   // Sinon is a testing framework that is used to create mocks for Node.js applications written in Express.
   // Express is Node.js web application framework used to implement HTTP functions.
   const sinon = require('sinon');
   const assert = require('assert');
   require('../');
   const getMocks = () => {
   const req = {body: {}, query: {}};
   return {
   req: req,
   res: {
   send: sinon.stub().returnsThis(),
   status: sinon.stub().returnsThis()
   },
   };
   };
   let envOrig;
   before(() => {
   envOrig = JSON.stringify(process.env);
   });
   after(() => {
   process.env = JSON.parse(envOrig);
   });
   it('convertTemp: should convert a Fahrenheit temp value by default', () => {
   const mocks = getMocks();
   mocks.req.query = {temp: 70};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Celsius is: 21.11.'), true);
   });
   it('convertTemp: should convert a Celsius temp value', () => {
   const mocks = getMocks();
   mocks.req.query = {temp: 21.11, convert: 'ctof'};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Fahrenheit is: 70.00.'), true);
   });
   it('convertTemp: should convert a Celsius temp value by default', () => {
   process.env.TEMP\_CONVERT\_TO = 'ctof';
   const mocks = getMocks();
   mocks.req.query = {temp: 21.11};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Fahrenheit is:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `76ad9b3c1aff9587` | Provenance: `extracted_page`

70.00.'), true);
   });
   it('convertTemp: should return an error message', () => {
   const mocks = getMocks();
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.status.calledOnce, true);
   assert.strictEqual(mocks.res.status.firstCall.args[0], 400);
   });
   });
   **Note:** We have four unit tests, of which three are positive tests that expect a certain temperature value in the response from the function.

The fourth test is a negative test that expects the function to return a response status code of 400 (Bad Request), since there is no temperature value passed in the request object.
4. In the `temp-data-converter/package.json` file, update the dependencies for your Node.js function to include the `scripts`, and `devDependencies` sections:

{
   "name": "temperature-converter",
   "version": "0.0.1",
   "main": "index.js",
   "scripts": {
   "unit-test": "mocha tests/unit\*test.js --timeout=6000 --exit",
   "test": "npm -- run unit-test"
   },
   "devDependencies": {
   "mocha": "^9.0.0",
   "sinon": "^14.0.0"
   },
   "dependencies": {
   "@google-cloud/functions-framework": "^2.1.0"
   }
   }

### Run the unit tests

1. In the Cloud Shell terminal window, run the following command to first install the function's dependencies:

npm install
   This commands runs the Node package manager that downloads any dependencies defined in the package.json file.
2. Execute the unit test:

npm test
3. From the command output, verify that all of the tests passed.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `9796a61a4075d1b4` | Provenance: `extracted_page`

> temperature-converter@0.0.1 test
   > npm -- run unit-test
   > temperature-converter@0.0.1 unit-test
   > mocha tests/unit\*test.js --timeout=6000 --exit
   functions\_convert\_temperature\_http
   ✔ convertTemp: should convert a Fahrenheit temp value by default
   ✔ convertTemp: should convert a Celsius temp value
   ✔ convertTemp: should convert a Celsius temp value by default
   ✔ convertTemp: should return an error message
   4 passing (10ms)
   Mocha is a JavaScript test framework that runs on Node.js an enables asynchronous testing in a simple, flexible manner.
   You should also consider implementing unit, integration, and system tests for your HTTP and event-driven Cloud Run functions. To learn more about implementing pre-deployment testing, see the links in the **Learn More** section at the end of this lab.

## Task 5. Create function revisions

Cloud Run functions supports multiple revisions of a function, enabling you to split traffic between different revisions or roll your function back to a prior revision.

Each time you deploy or redeploy a function, a new revision of the underlying Cloud Run service is automatically created. Revisions are immutable and cannot be modified once they are created. To make changes to a function, you must redeploy it.

In this task, you deploy the HTTP function that you created in the previous task with an environment variable, and use the Google Cloud console to manage traffic between two revisions of the function.

### Redeploy the function

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `a4f081f3323c4a66` | Provenance: `extracted_page`

1. In the Google Cloud console, navigate to the **Function details** page of the `temperature-converter` function.
2. Click **Edit and deploy new revision**.
3. In the **Container** tab, select the **Variables and secrets** tab.
4. To add an environment variable, in the **Environment variables** section, click **Add Variable**.
5. For **Name 1**, type **TEMP\_CONVERT\_TO**
6. To provide a value for the environment variable, for **Value 1**, type **ctof**
7. Click **Deploy**.
8. Wait for the deploy process to complete. After the process is completed, you will have two revisions of the function displayed.

By default, the latest deployed revision receives 100% of traffic to the function. This revision is deployed with an environment variable that instructs the function to convert all temperature values from Celsius to Fahrenheit by default.

### Test the latest function revision

1. In Cloud Shell, to test the function, run the following `curl` command with the `temp` query parameter value in Celsius:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=21.11"

You should see the following response message from the function:

Temperature in Fahrenheit is: 70.00.

Click **Check my progress** to verify the objective.
Create function revisions

## Congratulations!

In this lab, you deployed Cloud Run functions that responded to HTTP requests and Cloud Storage Events. You implemented pre-deployment testing with unit tests for an HTTP function and executed them to verify positive and negative scenarios when calling the function. You also deployed multiple revisions of a function and tested the latest revision to verify the function behavior.

### Next Steps / Learn More

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `c34b6b62a3a1a287` | Provenance: `extracted_page`

For more information about Cloud Run functions, view the documentation:

- [Cloud Run functions](https://cloud.google.com/functions)
- [Testing Cloud Run functions](https://cloud.google.com/functions/docs/testing/test-overview)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

