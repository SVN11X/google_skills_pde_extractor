# Connect Cloud Run Functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `lab_621687` (kind: `lab`, order: 11)
- Chunks: 14 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/505/labs/621687

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `ea034c0e58ef68bb` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/505/labs/621687

#### Checkpoints

Set up a Memorystore for Redis instance

Check my progress

/ 20

Set up Serverless VPC Access

Check my progress

/ 20

Create an event-driven function for PubSub

Check my progress

/ 20

Create an HTTP function

Check my progress

/ 20

Connect to a VM instance from an HTTP function

Check my progress

/ 20

Set up a Memorystore for Redis instance

Check my progress

/ 20

Set up Serverless VPC Access

Check my progress

/ 20

Create an event-driven function for PubSub

Check my progress

/ 20

Create an HTTP function

Check my progress

/ 20

Connect to a VM instance from an HTTP function

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions let you connect directly to your VPC network enabling your functions to access Compute Engine VM instances, Memorystore instances, and other resources with an internal IP address.

In this lab, you will use Serverless VPC Access to connect a Cloud Run function to your VPC network and access data in a Memorystore instance running in your network.
You will also use the connector to access a web server running on a VM instance in your network.

## Objectives

In this lab, you will:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `a8b0e7cb90f8ebc1` | Provenance: `extracted_page`

- Set up a Memorystore for Redis instance.
- Create a Serverless VPC Access Connector to enable Serverless VPC Access.
- Write a Pub/Sub event-driven function that uses the connector to store the message content in the Redis database.
- Write an HTTP function to fetch data from the Redis database using the connector, and return the message data in an HTTP response.
- Write an HTTP function to access a web server running on a VM instance in your VPC network.

Here's a high-level overview of the resources that you create in this lab:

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `6d1b665c2dc7c0f2` | Provenance: `extracted_page`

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

## Task 1. Enable APIs

Before you create Cloud Run functions, you must enable the relevant APIs.

1. To set your `Project ID` and `Region` environment variables, activate Cloud Shell, and then run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
2. Run the following command to enable all necessary services:

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   pubsub.googleapis.com \
   redis.googleapis.com \
   vpcaccess.googleapis.com

## Task 2. Set up a Memorystore for Redis instance

Memorystore is a Google Cloud service that provides a fully managed, highly available, scalable, and secure in-memory cache solution for Redis and Memcached.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `d342c537da4ee46c` | Provenance: `extracted_page`

In this task, you set up a Memorystore for Redis instance in your Google Cloud project. This instance is used by the Cloud Run function to store data which you will develop in a later task of the lab.

### Create the Memorystore instance

1. Set an environment variable for the Memorystore instance name:

REDIS\_INSTANCE=customerdb
2. To create a 2GiB Memorystore for Redis instance, run the following command:

gcloud redis instances create $REDIS\_INSTANCE \
   --size=2 --region=$REGION \
   --redis-version=redis\_6\_x
   It will take a few minutes to create the Memorystore for Redis instance. You can proceed and complete Task 3 to set up Serverless VPC Access, and then return to complete the remaining steps in this task after the Redis instance is created.
3. To view the instance details after it is successfully created, run the following command:

gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION

### Create environment variables

1. Save the host IP address of Memorystore instance in an environment variable

REDIS\_IP=$(gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION --format="value(host)"); echo $REDIS\_IP
2. Save the port of the Memorystore instance in an environment variable:

REDIS\_PORT=$(gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION --format="value(port)"); echo $REDIS\_PORT
   You'll use the host and port values in a subsequent task to connect to the instance.

Click **Check my progress** to verify the objective.
Set up a Memorystore for Redis instance

## Task 3. Set up Serverless VPC Access

To send requests from Cloud Run functions to resources in your VPC network and receive the corresponding responses without using the public internet, you must set up Serverless VPC Access.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `d30b26060c9e5519` | Provenance: `extracted_page`

### Set up a Serverless VPC Access connector

1. In the Google Cloud console **Navigation menu** (), under **Networking**, click **VPC network**, and then select **Serverless VPC access**.
2. To create a Serverless VPC Access connector, click **Create Connector**.
3. For the connector **Name**, type **test-connector**
4. For **Region**, select
5. For **Subnet**, select **Custom IP range**.
6. For the **IP range**, type **10.8.0.0**

**Note:** The IP range must be an unreserved internal /28 subnet specified in CIDR notation. This IP range must not overlap with any existing IP address reservations in your VPC network. This IP address range is used when scaling to create additional connector instances.

The Region specified for the connector must be the same region where your Cloud Run functions are hosted.
7. Leave the other settings as their defaults, and Click **Create**.

A green check mark will appear next to the connector's name when it's ready to use.
8. To verify the connector details, in Cloud Shell, run the following command:

gcloud compute networks vpc-access connectors \
   describe test-connector \
   --region $REGION

Click **Check my progress** to verify the objective.
Set up Serverless VPC Access

If you skipped ahead to complete this task while the Redis instance is being created, go back to complete the remaining steps in Task 2.

## Task 4. Create an event-driven function for Pub/Sub

Now that the Serverless VPC Access connector is created, you can develop a Cloud Run function to access data in the Memorystore Redis instance using the connector.

In this task, you create a Pub/Sub event-driven function in Python to store and fetch data to and from the Memorystore instance.

### Create a Pub/Sub topic

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `8bc845d8a1c10333` | Provenance: `extracted_page`

1. You must first create a topic that the function will listen for messages. Set an environment variable for the topic name:

TOPIC=add\_redis
2. To create a topic, run the following command:

gcloud pubsub topics create $TOPIC

### Write the function code

1. Run the following command to create the folder and files for the function and navigate to the folder:

mkdir ~/redis-pubsub && cd $\_
   touch main.py && touch requirements.txt
2. Click the **Open Editor** button on the toolbar of Cloud Shell. (You can switch between Cloud Shell and the code editor by using the **Open Editor** and **Open Terminal** icons as required).
3. In the Cloud Shell Editor, select the `redis-pubsub` folder.
4. In the Editor, add the following code to the `redis-pubsub/main.py` file:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `33c32cc4b3ee30b2` | Provenance: `extracted_page`

import os
   import base64
   import json
   import redis
   import functions\_framework
   redis\_host = os.environ.get('REDISHOST', 'localhost')
   redis\_port = int(os.environ.get('REDISPORT', 6379))
   redis\_client = redis.StrictRedis(host=redis\_host, port=redis\_port)
   # Triggered from a message on a Pub/Sub topic.
   @functions\_framework.cloud\_event
   def addToRedis(cloud\_event):
   # The Pub/Sub message data is stored as a base64-encoded string in the cloud\_event.data property
   # The expected value should be a JSON string.
   json\_data\_str = base64.b64decode(cloud\_event.data["message"]["data"]).decode()
   json\_payload = json.loads(json\_data\_str)
   response\_data = ""
   if json\_payload and 'id' in json\_payload:
   id = json\_payload['id']
   data = redis\_client.set(id, json\_data\_str)
   response\_data = redis\_client.get(id)
   print(f"Added data to Redis: {response\_data}")
   else:
   print("Message is invalid, or missing an 'id' attribute")
5. To specify the function code dependencies, add the following content to the `redis-pubsub/requirements.txt` file.

functions-framework==3.2.0
   redis==4.3.4

### Deploy and test the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy python-pubsub-function \
   --runtime=python313 \
   --region=$REGION \
   --source=. \
   --entry-point=addToRedis \
   --trigger-topic=$TOPIC \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector \
   --set-env-vars REDISHOST=$REDIS\_IP,REDISPORT=$REDIS\_PORT
2. For the pop-up **Bind the role to service account** enter `n`.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `e4af20df05c469c3` | Provenance: `extracted_page`

The Cloud Run function is deployed with a Pub/Sub trigger topic, the Serverless VPC Access connector, and environment variables that provide the function with the host IP address and port of the Memorystore Redis instance.
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
3. To test the function, publish a message to the topic:

gcloud pubsub topics publish $TOPIC --message='{"id": 1234, "firstName": "Lucas" ,"lastName": "Sherman", "Phone": "555-555-5555"}'

### View the function logs

1. In Google Cloud console, navigate to the Cloud Run functions overview page, and click the `python-pubsub-function` name.
2. Click **Logs**.
3. Verify the log entry that indicates that the JSON data payload sent in the Pub/Sub message is added to Redis.

Click **Check my progress** to verify the objective.
Create an event-driven function for Pub/Sub

## Task 5. Create an HTTP function

In this task, you create an HTTP function in Python to query the Memorystore for Redis instance and return data based on an identifier that is passed in the request.

### Write the function code

1. Run the following command to create a folder and files for the HTTP function and navigate to the folder:

mkdir ~/redis-http && cd $\_
   touch main.py && touch requirements.txt
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the Cloud Shell Editor, select the `redis-http` folder.
4. In the editor, add the following code to the `redis-http/main.py` file:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `2ed03915f9490f50` | Provenance: `extracted_page`

import os
   import redis
   from flask import request
   import functions\_framework
   redis\_host = os.environ.get('REDISHOST', 'localhost')
   redis\_port = int(os.environ.get('REDISPORT', 6379))
   redis\_client = redis.StrictRedis(host=redis\_host, port=redis\_port)
   @functions\_framework.http
   def getFromRedis(request):
   response\_data = ""
   if request.method == 'GET':
   id = request.args.get('id')
   try:
   response\_data = redis\_client.get(id)
   except RuntimeError:
   response\_data = ""
   if response\_data is None:
   response\_data = ""
   return response\_data
5. To specify the function code dependencies, add the following lines to the `redis-http/requirements.txt` file:

functions-framework==3.2.0
   redis==4.3.4
   It's a good idea to separate your function's dependencies for each function so that only modules needed for your function are loaded at function instance startup time. This reduces function latency during cold starts.

### Deploy and test the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy http-get-redis \
   --gen2 \
   --runtime python313 \
   --entry-point getFromRedis \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 600s \
   --max-instances 1 \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector \
   --set-env-vars REDISHOST=$REDIS\_IP,REDISPORT=$REDIS\_PORT \
   --no-allow-unauthenticated
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
2. After the function is deployed, retrieve the HTTP URI of the function and store it in an environment variable:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `2ddc7f1adcd80c06` | Provenance: `extracted_page`

FUNCTION\_URI=$(gcloud functions describe http-get-redis --gen2 --region $REGION --format "value(serviceConfig.uri)"); echo $FUNCTION\_URI
3. To test the function, run the following `curl` command:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?id=1234"
   **Note:** Pass the same *id* parameter value that was used when testing the Pub/Sub function trigger in the previous task.
4. Verify that the response from the HTTP function matches the JSON data that was previously stored in the Redis instance:

{"id": 1234, "firstName": "Lucas" ,"lastName": "Sherman", "Phone": "555-555-5555"}

Click **Check my progress** to verify the objective.
Create an HTTP function

## Task 6. Connect to a VM instance from an HTTP function

Connecting to resources in your VPC network from Cloud Run functions requires the use of a Serverless VPC Access connector.
In this task, you create a VM, and an HTTP function to connect to the VM instance.

### Create a VM startup script

1. Before creating a VM, in Cloud Shell, download a startup script that installs and runs a simple web server:

gcloud storage cp gs://cloud-training/CBL492/startup.sh .
2. To view the contents of the VM startup script, run:

cat startup.sh

### Create a VM

1. Set an environment variable for the zone in which the VM will be created:

ZONE={{{project\_0.default\_zone|set at lab start}}}
2. To create a VM with the startup script, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `f6377969495783f5` | Provenance: `extracted_page`

gcloud compute instances create webserver-vm \
   --image-project={{{project\_0.startup\_script.debian\_image\_project | debian\_image\_project}}} \
   --image-family={{{project\_0.startup\_script.debian\_image\_id\_short | debian\_image\_id\_short}}} \
   --metadata-from-file=startup-script=./startup.sh \
   --machine-type e2-standard-2 \
   --tags=http-server \
   --scopes=https://www.googleapis.com/auth/cloud-platform \
   --zone $ZONE
3. Add a firewall rule to the VPC network to enable HTTP traffic to reach the VM:

gcloud compute --project=$PROJECT\_ID \
   firewall-rules create default-allow-http \
   --direction=INGRESS \
   --priority=1000 \
   --network=default \
   --action=ALLOW \
   --rules=tcp:80 \
   --source-ranges=0.0.0.0/0 \
   --target-tags=http-server
4. To verify that the VM is created and running, in Google Cloud console, navigate to **Compute Engine**, and click **VM instances**.

There should be one VM listed with a green check to indicate that it is running:
5. Save the internal and external IP addresses of the VM in environment variables. These variables will be used later when testing the function.

VM\_INT\_IP=$(gcloud compute instances describe webserver-vm --format='get(networkInterfaces[0].networkIP)' --zone $ZONE); echo $VM\_INT\_IP

VM\_EXT\_IP=$(gcloud compute instances describe webserver-vm --format='get(networkInterfaces[0].accessConfigs[0].natIP)' --zone $ZONE); echo $VM\_EXT\_IP

### Write the function code

In this subtask, you write the HTTP function which when triggered connects to the VM that you created.

1. Run the following command to create a folder and files for the HTTP function code and navigate to the folder:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `3bff9fb7fb0260a7` | Provenance: `extracted_page`

mkdir ~/vm-http && cd $\_
   touch main.py && touch requirements.txt
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the Cloud Shell Editor, select the `vm-http` folder.
4. In the editor, add the following code to the `vm-http/main.py` file:

import functions\_framework
   import requests
   @functions\_framework.http
   def connectVM(request):
   resp\_text = ""
   if request.method == 'GET':
   ip = request.args.get('ip')
   try:
   response\_data = requests.get(f"http://{ip}")
   resp\_text = response\_data.text
   except RuntimeError:
   print ("Error while connecting to VM")
   return resp\_text
   The function makes a GET HTTP request to the web server running on the VM. The web server's endpoint IP address is passed to the function as a query parameter in the function URL.
5. In the editor, add the following to the `vm-http/requirements.txt` file:

functions-framework==3.2.0
   Werkzeug==2.3.7
   flask==2.1.3
   requests==2.28.1

### Deploy the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy vm-connector \
   --runtime python313 \
   --entry-point connectVM \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 10s \
   --max-instances 1 \
   --no-allow-unauthenticated
2. After the function is deployed successfully, to extract the function's URL, run the following command:

FUNCTION\_URI=$(gcloud functions describe vm-connector --region $REGION --format='value(url)'); echo $FUNCTION\_URI

### Test the Cloud Run function

1. Test the function by providing the VM's external IP address in the function URL:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_EXT\_IP"

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `e18cfeeac5b3ef9c` | Provenance: `extracted_page`

The command should return the HTML response from the web server running on the VM:

<html><body><p>Linux startup script from a local file.</p></body></html>
   By default, Cloud Run functions can access public external IPs or URLs. You can change this behavior by modifying the function's egress settings to route traffic from your function through your VPC network using a connector.
2. Repeat the test, providing the VM's internal IP address to the function URL:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_INT\_IP"

The function times out after approximately 10 seconds since by default your function cannot access the VM on its internal IP address.

An error is reported:

upstream request timeout

### Use the VPC connector

To access the VM or other internal resources in your VPC network from your Cloud Run function, you must use a Serverless VPC Access connector.

1. Re-enable the Cloud Function API:

gcloud services disable cloudfunctions.googleapis.com

gcloud services enable cloudfunctions.googleapis.com
2. Redeploy the HTTP function setting the VPC connector that you created earlier in this lab:

gcloud functions deploy vm-connector \
   --runtime python313\
   --entry-point connectVM \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 10s \
   --max-instances 1 \
   --no-allow-unauthenticated \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
3. After the function is redeployed, test the internal connection to the VM:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_INT\_IP"

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621687
ID: `32068a35c72a5c6a` | Provenance: `extracted_page`

The function now returns the HTML response from the web server running on the VM:

<html><body><p>Linux startup script from a local file.</p></body></html>

Click **Check my progress** to verify the objective.
Connect to a VM instance from an HTTP function

## Congratulations!

In this lab, you created a Memorystore for Redis instance and set up Serverless VPC Access to connect Cloud Run functions to the instance in your VPC network. You then created a Pub/Sub event-driven function to connect to the Redis instance and store the contents of the message. You also created an HTTP function to connect to the Redis instance and fetch the data from the instance based on an identifier passed in the request to the function. Finally, you created a VM and used a Serverless VPC Access connector to connect an HTTP function to the VM through its internal IP address.

### Next Steps / Learn More

For more information about Memorystore, view the documentation:

- [Memorystore](https://cloud.google.com/memorystore)

For more information on Serverless VPC Access view the documentation:

- [Reading - Configuring Serverless VPC Access](https://storage.googleapis.com/cloud-training/T-DVFUNC-I/v1.0.0/readings/Configuring%20Serverless%20VPC%20Access%20for%20Cloud%20Functions%20_%20Reading.pdf)
- [Serverless VPC Access](https://cloud.google.com/vpc/docs/serverless-vpc-access)

**Lab Last Tested November 11, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

