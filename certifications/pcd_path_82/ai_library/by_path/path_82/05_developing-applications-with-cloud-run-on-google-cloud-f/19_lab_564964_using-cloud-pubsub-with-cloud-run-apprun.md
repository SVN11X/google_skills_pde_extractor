# Using Cloud PubSub with Cloud Run [APPRUN]

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `lab_564964` (kind: `lab`, order: 19)
- Chunks: 17 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/559/labs/564964, https://www.youtube.com/watch?v=s2TIWIzCftM

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `9968685ea6da1f40` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/559/labs/564964

#### Checkpoints

Public Cloud Run service

Check my progress

/ 20

Private Cloud Run service

Check my progress

/ 20

PubSub Topic

Check my progress

/ 20

Service account

Check my progress

/ 20

PubSub Subscription

Check my progress

/ 20

Public Cloud Run service

Check my progress

/ 20

Private Cloud Run service

Check my progress

/ 20

PubSub Topic

Check my progress

/ 20

Service account

Check my progress

/ 20

PubSub Subscription

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Pub/Sub enables applications to take advantage of efficient message queues.
The service is compatible with a range of Google Cloud services, and in this lab, you learn how to integrate it with Cloud Run.

This lab is based on resolving a customer use case by using serverless infrastructure. The lab features three high level sections that resolve a technical problem:

- Situational Overview
- Requirements Gathering
- Developing a minimal viable product

### Objectives

In this lab, you learn to:

- Deploy microservices to Cloud Run.
- Create a Pub/Sub topic.
- Invoke a Cloud Run service from a Pub/Sub subscription.

### Prerequisites

These labs are based on intermediate knowledge of Google Cloud. While the steps required are covered in the content, it would be helpful to have familiarity with any of the following products:

- Pub/Sub
- Cloud Run

## Setup and requirements

#### Before you click the Start Lab button

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `d1351eaba97fc66f` | Provenance: `extracted_page`

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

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

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `5cab57503a18ed3b` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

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

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `95829be4644b1471` | Provenance: `extracted_page`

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

## Situational overview

In this lab, you will help the development team at Critter Junction investigate the use of Pub/Sub for their requirements.
The team would like to explore how to perform efficient queue processing within their applications.

### Requirements gathering

The team at Critter Junction has a public web application and several microservices built on Google Cloud.
Communication between the microservices is critical and needs a resilient form of messaging to be established between each application component.

The development team's previous attempts were unsuccessful due to the microservices needing to know a lot about each other ( [High Coupling](https://en.wikipedia.org/wiki/Coupling_(computer_programming))). In addition, if a service was temporarily unavailable, messages would be lost.

The team needs a solution that includes a level of resilience without introducing additional service dependencies (Low Coupling) into their systems. Now that you know a bit more about Critter Junction and the issues they face, try to prioritize the key criteria for a solution.

### Defining Critter Junction priorities

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `4ae300e7a5001e1f` | Provenance: `extracted_page`

To ascertain the key use cases and priorities, initial discussions are held with the Critter Junction stakeholders.
The results of the discussions are shown below:

|  |  |
| --- | --- |
| **Ref** | **User Story** |
| 1 | As a lead developer, I want to ensure that messaging is resilient, so service operations will be restored without needing manual intervention. |
| 2 | As a program manager, I want services to be capable of scaling seamlessly so additional transactional load does not lead to system instability. |
| 3 | As an operations lead, I want services to be managed so staff does not need to be reassigned from important maintenance work. |

From a discussion with the team leads, the following high level tasks are defined:

|  |  |
| --- | --- |
| **Ref** | **Definition of Done** |
| 1 | Establish an asynchronous component for inter-service communication. |
| 2 | Implement the proven scalability of the solution. |
| 3 | Services must run unsupervised. |

The team at Critter Junction is keen to define a solution that can be implemented quickly. In consideration of the requirements, the development team narrows their options down to:

- Pub/Sub
- Cloud Tasks

See [Pub/Sub versus Cloud Tasks](https://cloud.google.com/pubsub/docs/tasks-vs-pubsub) to learn more.

|  |  |  |
| --- | --- | --- |
| **Product** | **Use case** | **Choice** |
| ***Pub/Sub*** | ***"Optimal for more general event data ingestion and distribution patterns where some degree of control over execution can be sacrificed."*** |  |
| Cloud Tasks | "Appropriate for use cases where a task producer needs to defer or control the execution timing of a specific webhook or remote procedure call." |  |

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `4d5aba111ff178c1` | Provenance: `extracted_page`

After considering the requirements, the development team chooses Pub/Sub because they only require a push based distribution pattern. The following high level architecture diagram summarizes the minimal viable product (MVP) that they need to investigate.

In the proposed solution, Pub/Sub will be used to handle asynchronous messages between services.

## Task 1. Developing a minimal viable product (MVP)

Critter Junction has multiple Cloud Run services that they would like integrated with Pub/Sub.
To build an MVP, the following tasks are required:

- Deploy a producer service
- Deploy a consumer service
- Create a service account
- Create a Pub/Sub topic

### Deploy a producer service

Critter Junction specifies that the externally facing *store* service should be configured as a public endpoint, indicating these requirements:

|  |  |  |
| --- | --- | --- |
| **Type** | **Permission** | **Description** |
| URL Access | --allow-unauthenticated | Make the service PUBLIC (Unauthenticated users can see it). |
| Invoke Permission | allUsers | Allow the service be invoked/triggered by anyone. |

The producer *store* service accepts public internet based connections for *purchase orders*.
To do this, the service must not require authentication and must be able to be triggered by anyone.

Information collected by this service will be passed to the backend consumer services.

Configure and deploy the **store** service on Cloud Run. Execute the following commands in Cloud Shell.

**Note:** The Cloud Run, Pub/Sub, and IAM APIs are pre-enabled in this lab environment.

1. Create a LOCATION environment variable:

LOCATION={{{project\_0.default\_region|REGION}}}
2. Set the compute region:

gcloud config set compute/region $LOCATION
3. Deploy the **store** service:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `06d5f2157dbb5524` | Provenance: `extracted_page`

gcloud run deploy store-service \
--image gcr.io/qwiklabs-resources/gsp724-store-service \
--region $LOCATION \
--allow-unauthenticated

Click *Check my progress* to verify the objective.
Deploy the Cloud Run store service

Once the store service is deployed, the store service is publicly accessible over the internet.

### Deploy a consumer service

The development team also needs to configure the *order* service that can be accessed at a private endpoint.
Unlike the **store** service, the **order** service is not meant to be publicly accessible over the internet, and should only be invoked by an account with the appropriate permissions.

For Cloud Run based services, this can be achieved by using the following settings:

|  |  |  |
| --- | --- | --- |
| **Type** | **Permission** | **Description** |
| URL Access | --no-allow-unauthenticated | Make the service PRIVATE (Only authenticated users can see it). |
| Invoke Role/Permission | Cloud Run Invoker | Only allow the service to be invoked by an account with the Cloud Run Invoker role. |

Configure and deploy the **order service**:

gcloud run deploy order-service \
--image gcr.io/qwiklabs-resources/gsp724-order-service \
--region $LOCATION \
--no-allow-unauthenticated

Click *Check my progress* to verify the objective.
Deploy the Cloud Run order service

Now only authenticated accounts can access and invoke the service.

## Pub/Sub overview

Pub/Sub is an asynchronous messaging service that decouples services that produce events from services that consume and process events.

Pub/Sub core concepts:

- Topic
- Subscription
- Message
- Message attribute

Pub/Sub requires a couple of options to be completed prior to successful deployment.
In the Google Cloud console, Pub/Sub can be accessed under the Big Data menu option.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `69ab172e52b6cf81` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Field** | **Description** |
| Topic | A named resource to which messages are sent by publishers. |
| Subscription | A named resource representing the stream of messages from a single, specific topic, to be delivered to the subscribing application. For more details about subscriptions and message delivery semantics, see the [Subscriber Guide](https://cloud.google.com/pubsub/subscriber). |
| Message | The combination of data and (optional) attributes that a publisher sends to a topic and is eventually delivered to subscribers. |
| Message attribute | A key-value pair that a publisher can define for a message. For example, key ***iana.org/language\_tag*** and value **en** could be added to messages to mark them as readable by an English-speaking subscriber. |

Pub/Sub can be used in a wide variety of use cases, the most common of which are listed below:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `c3e50b9c58d3308b` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Use Case** | **Example** |
| Balancing workloads in network clusters | For example, a large queue of tasks can be efficiently distributed among multiple workers, such as Compute Engine instances. |
| Implementing asynchronous workflows | For example, an order processing application can place an order on a topic, from which it can be processed by one or more workers. |
| Distributing event notifications | For example, a service that accepts user signups can send notifications whenever a new user registers, and downstream services can subscribe to receive notifications of the event. |
| Refreshing distributed caches | For example, an application can publish invalidation events to update the IDs of objects that have changed. |
| Logging to multiple systems | For example, a Google Compute Engine instance can write logs to the monitoring system, to a database for later querying, and so on. |
| Data streaming from various processes or devices | For example, a residential sensor can stream data to backend servers hosted in the cloud. |
| Reliability improvement | For example, a single-zone Compute Engine service can operate in additional zones by subscribing to a common topic, to recover from failures in a zone or region. |

## Task 2. Deploying Pub/Sub

Now that the producer (`store service`) and consumer (`order service`) services have been successfully deployed, you can focus on the main features of Pub/Sub. Using Pub/Sub requires two activities:

- Create a Topic
- Create a Subscription

### Create a Topic

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `215937f87f8e117b` | Provenance: `extracted_page`

When an asynchronous (push) event is created on a topic, applications that subscribe to the topic will be able to process the associated messages.
[Push event processing with Pub/Sub](http://cloud.google.com/run/docs/events/pubsub-push) provides a scalable way to handle messaging on Google Cloud.

The new Pub/Sub Topic will have following values.

|  |  |
| --- | --- |
| **Field** | **Value** |
| Name | ORDER\_PLACED |
| Encryption | Google-managed key |

1. Create a Topic in Pub/Sub:

gcloud pubsub topics create ORDER\_PLACED
**Note:** Messages that are sent using Pub/Sub are encoded as base64 on transmission, and need to be decoded on receipt.

Click *Check my progress* to verify the objective.
Create a Pub/Sub Topic

By creating the Pub/Sub Topic, messages can now be independently stored and delivered in a resilient manner.

You'll create a subscription in a subsequent task.

## Task 3. Creating a service account

To deliver a Pub/Sub message to a Cloud Run service, you need a Pub/Sub subscription. The subscription must be able to invoke the service using a service account with the appropriate permissions. In this lab, the consumer **order** service will be invoked by a subscription using the service account.

To achieve this functionality, the following activities are required:

- Create a Service Account
- Bind the Invoker Role permissions to the service account

### Verify the service account

**Note:** For least-privilege security, the `pubsub-cloud-run-invoker` (**Order Initiator**) service account is pre-created in this lab environment with scoped permissions.

1. Confirm that the service account is available:

gcloud iam service-accounts list --filter="Order Initiator"

Click *Check my progress* to verify the objective.

Create a Service Account

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `8360d186d231763f` | Provenance: `extracted_page`

At this point, the **Order Initiator** service account is available. However, it does not have a role or permissions assigned.
To assign it IAM permissions, you need to apply or bind role permissions to the service account.

### Bind role permissions

To bind permissions to an account that is used to invoke a service on Cloud Run, you need the following information:

|  |  |
| --- | --- |
| **Category** | **Description** |
| Service Name | The name of the deployed service to be invoked. |
| Member | The account to bestow the role permissions. |
| Region | The region in which the service is deployed. |
| Platform | The platform type (Cloud Run Managed, Cloud Run for Anthos, or Cloud Run for VMWare) |

- Bind the service account with the role `Cloud Run Invoker` on the **order service**:

gcloud run services add-iam-policy-binding order-service --region $LOCATION \
  --member=serviceAccount:pubsub-cloud-run-invoker@$GOOGLE\_CLOUD\_PROJECT.iam.gserviceaccount.com \
  --role=roles/run.invoker --platform managed

The new service account has now been given permissions to invoke a Cloud Run service.

## Task 4. Create a Pub/Sub subscription

In this task, you create the Pub/Sub subscription and configure it to use the new service account.

1. Create an environment variable to store the endpoint of the **order service**:

ORDER\_SERVICE\_URL=$(gcloud run services describe order-service \
   --region $LOCATION \
   --format="value(status.address.url)")
2. Create a subscription and bind it to the **order service**:

gcloud pubsub subscriptions create order-service-sub \
   --topic ORDER\_PLACED \
   --push-endpoint=$ORDER\_SERVICE\_URL \
   --push-auth-service-account=pubsub-cloud-run-invoker@$GOOGLE\_CLOUD\_PROJECT.iam.gserviceaccount.com

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `5baca10ac16633b8` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Create a subscription

## Task 5. Testing the application

To test the application, send a sample JSON payload to the store service.

1. Create a file called `test.json` with the following content. You can use your choice of editor such as `nano`, `vi`, or the Cloud Shell editor.

{
   "billing\_address": {
   "name": "Kylie Scull",
   "address": "6471 Front Street",
   "city": "Mountain View",
   "state\_province": "CA",
   "postal\_code": "94043",
   "country": "US"
   },
   "shipping\_address": {
   "name": "Kylie Scull",
   "address": "9902 Cambridge Grove",
   "city": "Martinville",
   "state\_province": "BC",
   "postal\_code": "V1A",
   "country": "Canada"
   },
   "items": [
   {
   "id": "RW134",
   "quantity": 1,
   "sub-total": 12.95
   },
   {
   "id": "IB541",
   "quantity": 2,
   "sub-total": 24.5
   }
   ]
   }
2. Create an environment variable to store the endpoint of the **store service**:

STORE\_SERVICE\_URL=$(gcloud run services describe store-service \
   --region $LOCATION \
   --format="value(status.address.url)")
3. To test communication between the microservices and generate an order ID, post a message to the **store service**:

curl -X POST -H "Content-Type: application/json" -d @test.json $STORE\_SERVICE\_URL

The output of the command indicates that an order had been successfully created, and should be similar to:

{"status":"success","order\_id":"6pa5mmh"}

### Store service

The *store service* (public endpoint) uses Pub/Sub to transmit information to the **order service** (private endpoint).

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `cc7560999f2e6950` | Provenance: `extracted_page`

1. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
2. Click the link to the **store-service**.
3. To view the service logs, click **Logs**. Check the store service logs to view the order ID that was generated.
4. Add the log filter `ORDER ID` to see the ID generated by the *store service*.

### Order service

The **order service** receives a message from the **store service** passed with Pub/Sub.

1. Check the order service logs to confirm that the JSON data was successfully transferred.
2. Add the log filter `Order Placed` to see the generated order ID that was passed to the **order service**.

Critter Junction have now updated their solution to take advantage of Pub/Sub.
The following high level architecture diagram summaries the solution deployed.

You have successfully deployed Pub/Sub on Google Cloud to asynchronously communicate between Cloud Run services.

## Congratulations!

In this lab, you learned how to integrate Cloud Run services with Pub/Sub in your Google Cloud infrastructure.
You learned how to:

- Deploy services to Cloud Run
- Create a Service Account with the appropriate role and permissions
- Define a Pub/Sub Topic
- Bind a Pub/Sub Subscription to a Service Account

### Next steps / Learn more

Follow the [Serverless Expeditions video series](https://www.youtube.com/watch?v=s2TIWIzCftM&list=PLIivdWyY5sqJwq_pgOxcHzusWjXDVCEiX) to learn more about how to use these products within your project.

- [Cloud Run](https://cloud.google.com/run)
- [Cloud Tasks](https://cloud.google.com/tasks)
- [Cloud Functions](https://cloud.google.com/functions)

**Manual Last Updated November 11, 2026**

**Lab Last Tested November 11, 2026**

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `f35710324e92e91a` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 0.34-115.64s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=0s
ID: `246af773034c719b` | Provenance: `original_transcript`

Hey Martin, how's it going? Hey Abby. Well, I'm having a European wine party with a group of friends soon, and we each want to buy a vintage wine from a small wine store in Paris. The website shows how many euros it is, but it doesn't convert to US dollars. You know, I think we could build you a new tool with Python that'll save you and your friends some conversion time. I'll show you how. Python is one of the most popular programming languages and growing. It's well suited for a number of use cases, including web applications, machine learning and big data. Cloud Run lets you use any runtime you want, making it easy to deploy Python in a serverless way. Cloud Run is also fully managed, meaning you don't have to worry about infrastructure scaling if your server starts getting a ton of traffic. That sounds awesome. Do I have to change my Python code to get it to run on Cloud Run? If you have an existing stateless Python app, all you need to do is add one file to deploy a service to Cloud Run. No code change is needed. We like to use Flask for small services like this because it's a lightweight framework that's easy to set up. Our service has the basics, an HTML file where we create a form to get user input, a simple CSS file, and an app.py file where we set routes and define functions. Okay, that looks exactly like the web apps I've built before. What is that extra file I need for Cloud Run? The last file we need to define is the Dockerfile. This allows us to customize the runtime of our container to suit our needs exactly. Containers are a way to isolate our application to make it run the same no matter where it's deployed. When creating a Dockerfile, we first need to specify a base Docker image with the from command. This is where we set our Python runtime.

## [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 115.64-222.24s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=115s
ID: `d982daf592d5c295` | Provenance: `original_transcript`

The copy command adds files from your docker client's current directory. The run command installs flask, gunicorn, and currency converter dependencies for our service. And finally, cmd is the command to start our application inside the container and binds it to a port. The app app at the end means import our app from the app.py file. What if I want to use a different version of Python? one of the advantages of cloud run is that you can run any python version you want as long as there is a base docker image available for it i can even use the newest version of python version 3.8 if i want to now that we have our docker file we can build our container with cloud build this bundles up our code along with everything we've added in our docker file and pushes it to the container registry a place to store container images and finally we deploy the surface to Cloud Run. It only takes two commands to get this service out to the world. In our terminal, we first build the container using the builds command, and then we deploy the service using the container image we just built. If we check out the Cloud Run section of Google Cloud Console, we now see our Cloud Run service. If we click the service, we can see important info, like metrics and the URL of our service. We can also redirect or split user traffic to previous revisions if we discover our latest revision has breaking change wow this sounds great let me test it out oh wait I think I'm doing something wrong I'm being taken to an error page how can I find out what's going on that's where cloud monitoring comes to the rescue everything that happens within this service is logged in cloud monitoring including errors you can see the logs of our service from the cloud monitoring powered logs tab I

## [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 222.24-277.3s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=222s
ID: `7af626bdf306fdfe` | Provenance: `original_transcript`

I think this is showing a little too much info though. If I head to the metrics tab, I can see the latest errors filtering out all the other noise. Let's take a look. Hmm, looks like an error, a value error was triggered on line 20. Ah, I didn't account for submitting an empty string. Let's fix that, build and deploy one more time. Ah, that should do the trick. Awesome, looks like it's now working. Let me see how much this wine is going to cost me. oh I think I need to take some money out of my savings account oh no I'm sure it'll be worth it though but anyways thanks I can't wait to share this service with my friends I think it'll come in handy if you want to check out the code for this video look in the description below until next time

