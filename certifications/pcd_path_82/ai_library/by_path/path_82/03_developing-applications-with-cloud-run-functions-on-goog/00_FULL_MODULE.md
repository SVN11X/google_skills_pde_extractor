# 03. Developing Applications with Cloud Run Functions on Google Cloud

- Path: `82` | Module ID: `course_templates_505`
- Submodules: 30 | Total chunks: 127

## Tabla de contenidos

- 00. Developing Applications with Cloud Run Functions on Google Cloud (`overview`, 1 chunks)
- 01. Course Introduction (`video`, 2 chunks)
- 02. An introduction to Cloud Run functions (`video`, 8 chunks)
- 03. Deploying Cloud Run functions (`video`, 4 chunks)
- 04. Lab Intro: Develop and Deploy Cloud Run Functions (`video`, 2 chunks)
- 05. Develop and Deploy Cloud Run Functions (`lab`, 16 chunks)
- 06. Quiz (`quiz`, 1 chunks)
- 07. Module review (`video`, 2 chunks)
- 08. Triggering functions (`video`, 4 chunks)
- 09. Connecting Cloud Run functions with workflows (`video`, 4 chunks)
- 10. Lab Intro: Connect Cloud Run Functions (`video`, 2 chunks)
- 11. Connect Cloud Run Functions (`lab`, 14 chunks)
- 12. Configuring Serverless VPC Access for Cloud Run Functions (`document`, 7 chunks)
- 13. Quiz (`quiz`, 1 chunks)
- 14. Module review (`video`, 2 chunks)
- 15. Accessing and authenticating to functions (`video`, 6 chunks)
- 16. Protecting functions and data (`video`, 3 chunks)
- 17. Quiz (`quiz`, 1 chunks)
- 18. Module review (`video`, 2 chunks)
- 19. Integrating functions with cloud databases (`video`, 6 chunks)
- 20. Lab Intro: Integrate Cloud Run Functions with Firestore (`video`, 2 chunks)
- 21. Integrate Cloud Run Functions with Firestore (`lab`, 15 chunks)
- 22. BigQuery Remote Functions (`document`, 4 chunks)
- 23. Quiz (`quiz`, 1 chunks)
- 24. Module review (`video`, 2 chunks)
- 25. Best practices for functions (`video`, 8 chunks)
- 26. Quiz (`quiz`, 1 chunks)
- 27. Module review (`video`, 2 chunks)
- 28. Course Review (`video`, 2 chunks)
- 29. Course Resources (`document`, 2 chunks)

## 00. Developing Applications with Cloud Run Functions on Google Cloud (`overview`)
Sources: https://partner.skills.google/paths/82/course_templates/505

### [page] Developing Applications with Cloud Run Functions on Google Cloud
Source: https://partner.skills.google/paths/82/course_templates/505
ID: `cab319fb88260b1a` | Provenance: `extracted_page`

# Developing Applications with Cloud Run Functions on Google Cloud

Origen: https://partner.skills.google/paths/82/course_templates/505

Course

# Developing Applications with Cloud Run Functions on Google Cloud

7 hours 15 minutes

Intermediate

Updated 8 months ago

Start

132

In this course, you learn about Cloud Run functions, Google's serverless, fully-managed functions as a service (FaaS) product that lets you implement single-purpose function code that reponds to HTTP requests and events from your cloud infrastructure.

Earn a badge today!

## 01. Course Introduction (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621677, https://www.youtube.com/watch?v=7vbjfXBm45c

### [page] Course introduction - Course Introduction | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621677
ID: `c45bd9f70cf055ea` | Provenance: `extracted_page`

# Course introduction - Course Introduction | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621677

Previous

Mark as completed
Next

### [video_transcript] Video 7vbjfXBm45c
Source: https://www.youtube.com/watch?v=7vbjfXBm45c
Time: 0.94-85.42s | https://www.youtube.com/watch?v=7vbjfXBm45c&t=0s
ID: `65cbc812b1226df6` | Provenance: `whisper_hq`

Cloud Run Functions is an event-driven, serverless compute platform. Learn how to use Cloud Run Functions to create and scale event-driven apps in the Developing Applications with Cloud Run Functions on Google Cloud course. Hi everyone, I am Hansel, a Technical Curriculum Developer at Google Cloud. In this course, you learn about Cloud Run Functions, Google's serverless, fully managed functions as a service product that lets you implement single-purpose function code that responds to HTTP requests and events from your cloud infrastructure. This course is for application developers, cloud architects and cloud developers and other individuals that are looking to learn about cloud run functions and improve the application development skills on Google Cloud. Through a series of video lectures and hands-on labs you learn about cloud run functions and recognize their benefits and use cases in modern application development. Upon completion of the course, you will understand how to build, test, and deploy cloud-run functions. In addition, you will learn how to secure and connect cloud-run functions to resources and cloud databases, and use best practices with functions. Let's get started.

## 02. An introduction to Cloud Run functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621678, https://www.youtube.com/watch?v=cTjrRvdwi74

### [page] Introduction to Cloud Run functions - An introduction to Cloud Run functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621678
ID: `72983f532ea6a4f7` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - An introduction to Cloud Run functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621678

Previous

Mark as completed
Next

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 0.72-120.96s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=0s
ID: `5a1ad85b598c4871` | Provenance: `whisper_hq`

Welcome to the first module of this course on Cloud Run Functions. In this module, we introduce Cloud Run Functions and discuss their features and benefits. We also review some of the use cases for Cloud Run Functions and do a lab to create your first function in the Google Cloud Console. In this module, you learn about Cloud Run Functions, their features and benefits, and their use cases. We'll discuss the supported language runtimes and regions for deploying cloud functions, and how they are built and deployed on Google Cloud. You'll also complete a lab to develop and deploy Cloud Run functions from the Google Cloud Console and the GCloud CLI. Finally, we review what was discussed in this module. Let's start by first discussing what are cloud run functions. Cloud run functions is a fully managed serverless execution environment on Google Cloud for you to build deploy and run functions. It is a scalable functions as a service platform where there is no need to provision any infrastructure or manage individual servers. Depending on your requirements you can connect to other cloud services from Cloud Run Functions. It's fully integrated with Google Cloud Observability for observability and diagnosis. There are two versions of Cloud Run Functions. Cloud Run Functions, formerly known as Cloud Functions Second Generation, which deploys your functions as services on Cloud Run, allowing you to trigger them using Event Arc and PubSub. Cloud Run Functions First Generation, formerly known as Cloud Functions first generation, the original version of Functions with limited event triggers and configurability. See Cloud Run Functions version comparison for more information. Cloud Run is a managed compute platform that lets you run containers directly on top of Google's

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 120.96-242.38s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=120s
ID: `a107d5b0dba3f933` | Provenance: `whisper_hq`

scalable infrastructure. You can deploy code written in any programming language on Cloud Run if you can build a container image from it. You can use the source-based deployment option that builds the container for you when developing your application in Go, Node.js, Python, Java, .NET Core or Ruby. Cloud Run works well with other services on Google Cloud so you can build full-featured applications without spending too much time operating, configuring and scaling your Cloud Run service. A Cloud Function is simple code that you write that serves a single piece of functionality. It's triggered by an event that is generated by cloud infrastructure and other services. Cloud functions execute in a fully managed serverless environment. You can develop cloud functions in any supported language. Cloud run functions provides a connective layer of logic that lets you write code to connect and extend cloud services. For example, a cloud function can respond to a file upload to cloud storage or an incoming message on a PubSub topic. To set up and use Cloud Run functions, you develop the function code or logic in one of the supported programming languages. Deploy the function. You can deploy the function using the Google Cloud Console or the gcloud CLI. set up a trigger for the function to execute in response to HTTP requests or supported cloud events. Let's now discuss the features and benefits of Cloud Run functions and the use cases for deploying them. Here are some of the features and benefits of using Cloud Run functions. Features of Cloud Run functions include local development and testing. You can develop and test functions in a local development environment before deploying to Cloud Run functions.

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 242.38-371.96s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=242s
ID: `6b4e819cb3611e42` | Provenance: `whisper_hq`

• Seamlessly authenticate your cloud functions with other Google Cloud services using service accounts. • HTTP and event-driven – Cloud-run functions execute and respond to cloud events and HTTP requests. • Integration with Cloud SQL, Bigtable, Spanner and Firestore databases. • Portability – A function can run in any standard runtime environment for one of the supported languages. Benefits of cloud-run functions include Augmenting and extending existing cloud services with programming logic Serverless The software and infrastructure are fully managed by Google You don't need to manage servers, update frameworks or patch operating systems Autoscaling Resources are automatically provisioned in response to events A function can scale from a few invocations a day to many millions of invocations without requiring any additional work. Observable Cloud-run functions are integrated with Google Cloud Observability monitoring and logging tools for observability and error diagnosis. Pricing A pay-as-you-go pricing model is used. The cost is based on the number of function invocations, how long the function runs, compute time, and any data transfer fees for outbound network traffic. There are two types of Cloud Run functions. HTTP functions, which handle HTTP requests, and event-driven functions, which handle events from your cloud environment. Use HTTP functions with HTTP triggers when you want to invoke a function with an HTTPS request. When you specify an HTTP trigger for a function, the function is assigned a URL at which it can receive requests. An HTTP trigger enables a function to run in response to HTTPS requests. A good use case for using HTTP functions is to implement a webhook or API that handles HTTP requests from other services.

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 372.96-492.78s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=372s
ID: `d48e6c5d824617e5` | Provenance: `whisper_hq`

By default, requests to HTTP functions require authentication. You can choose to allow unauthenticated requests in function deployment. We discussed securing Cloud Run functions in more detail in a later module of this course. To implement an HTTP function, you write an HTTP handler function and register it with the function's framework for your programming language. The handler accepts the request and response arguments, processes the request based on the request method, and sends back an HTTP response. If the function creates any background tasks, like threads, processes, or promise objects, they must be terminated before the response is sent. Use event-driven functions when you want a function to be invoked automatically in response to an event that occurs in your cloud environment. You implement event-driven functions using cloud event functions or background functions depending on your chosen language runtime and if you are using cloud run functions or or Cloud Run Functions first generation. Event-driven functions use event triggers, which react to events within your Google Cloud project. Event triggers are supported by many Google Cloud services based on if the Cloud Function is from Cloud Run Functions or Cloud Run Functions first generation. You can use event triggers for PubSub, Cloud Storage, Fire App Store, Firebase, and Event Arc sources. You can also integrate Cloud Run functions with any other Google Cloud service that supports PubSub as an event bus. We discuss triggers in more detail in a later module of this course. Event-driven functions are executed in response to an event, like receipt of a new PubSub message or deletion of a file in Cloud Storage. You implement an event-driven function as a Cloud Event function or a background function.

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 492.78-613.36s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=492s
ID: `5b9535b87275006e` | Provenance: `whisper_hq`

Cloud Event functions are based on the Cloud Events industry standard specification for describing event data, registered with the functions framework, an open source library that wraps user functions within a persistent HTTP application, used by Cloud Run functions with all language runtimes, used by Cloud Run functions first generation with .NET, Ruby, and PHP. Background functions are older style event driven functions that receive event data based on the type of event used by Cloud Run functions first generation with Node.js, Python, Go and Java runtimes. Cloud Run functions have the following features. Function instances with up to 32 GB of RAM and four vCPUs. Process up to a thousand concurrent requests with a single function instance. This capability reduces cold starts and improves overall latency when scaling. Runtime limit of up to 60 minutes for HTTP functions and up to 10 minutes for event-driven functions to process longer request workloads. With the new revision created every time you deploy your function, you can split traffic between different revisions or rollback your function to a prior revision. Leverage Cloud Run's scalable container platform to move your function to Cloud Run or to Kubernetes. With Event Arc, event-driven functions can be triggered from more than 90 Google external SAS event sources and custom sources by publishing to PubSub. With the industry standard Cloud events format, you can simplify your event handling code. In Google Cloud Console, configure your functions triggers, track deployments, and test your functions and view function metrics. View the documentation on the comparison between Cloud Run Functions and Cloud Run Functions first generation. Some of the use cases for Cloud Run Functions

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 613.36-727.62s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=613s
ID: `a0a520377cfe06b7` | Provenance: `whisper_hq`

include data processing, where responding to cloud storage events on files and objects, you can validate and transform data, process images, and videos for further downstream processing. Webhooks and APIs. With HTTP functions, you can support webhook and API calls that originate from external systems by processing HTTP requests. Mobile device backend that responds to events triggered by Firebase. With Cloud Run functions, you can develop mobile device backend services that responds to events triggered by Firebase and Firestore. IoT. You can develop IoT, Internet of Things, applications with Cloud Run functions by processing and storing data from devices streamed into PubSub. In this section, we discuss the language runtimes and regions supported by Cloud Run functions. You can develop Cloud Run functions in any of these supported languages. There are specific versions of each language runtime that is supported. Please refer to the Cloud Run functions documentation for the version numbers. The language runtime that you choose and the type of function that you want to write determine the structure of your code and function implementation. For Cloud Run functions to locate your function definition, each language runtime has specific requirements for structuring your source code. Here are the basic directory structures for some of the languages. For Node.js, by default, Cloud Run functions load source code from a file named index.js at the root of your function directory. To specify a different main source file, use the main field in your package.json file. The The package.json file also includes the function's framework for Node.js as a dependency, along with any additional library dependencies needed by a function.

### [video_transcript] Video cTjrRvdwi74
Source: https://www.youtube.com/watch?v=cTjrRvdwi74
Time: 727.62-828.44s | https://www.youtube.com/watch?v=cTjrRvdwi74&t=727s
ID: `f1f83c76177afe6d` | Provenance: `whisper_hq`

For Python, Cloud Run functions load source code from a file named main.py at the root of your function directory. The requirements.txt file also includes the function's framework for Python as a dependency and any additional library dependencies needed by a function. For Go, your function must be in a Go package at the root of your project. The go.mod file includes the function's framework for Go as a dependency and any additional library dependencies needed by a function. For more details on creating your source code directory structure for your preferred language, refer to the Cloud Run function's documentation. The function entry point is the code that is executed when the Cloud Run function is invoked. Your source code must define an entry point for your function, and must be defined in your main file or root package. Depending on the programming language, the entry point is a function or a class. You specify this entry point when you deploy your function. The infrastructure that runs Cloud Run functions is located in a specific region and is managed by Google to be redundantly available across all the zones within that region. When selecting a region to run your Cloud Run Functions, your primary considerations should be latency and availability. You can generally select the region closest to your Cloud Run Functions users, but you should also consider the location of the other Google Cloud products and services that your app uses. Using services across multiple locations can affect your app's latency and pricing. Cloud Run Functions and Cloud Run Functions First Generation have different regional availability.

## 03. Deploying Cloud Run functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621679, https://www.youtube.com/watch?v=yNIHL5XXD4I

### [page] Introduction to Cloud Run functions - Deploying Cloud Run functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621679
ID: `3391e3124e2158b5` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - Deploying Cloud Run functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621679

Previous

Mark as completed
Next

### [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 0.53-112.73s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=0s
ID: `c799752a5696e1e9` | Provenance: `original_transcript`

Let's review the process to build and deploy Cloud Run functions from source code. The deployment process takes your function source code and configuration settings and builds a runnable image. Cloud Run Functions automatically manages the image in order to handle requests to your function. A user deploying Cloud Run Functions must have the Cloud Functions developer IAM role or a role that includes the same permissions. To deploy Cloud Run Functions a user must also be assigned the service account user IAM role on the cloud run functions runtime service account. You can deploy a function from the Google Cloud console using cloud build using cloud code or with the gcloud CLI. To deploy cloud run functions specify the gen2 flag. The region flag specifies the region in which to deploy your function. The runtime flag specifies the language runtime of your function. The source flag specifies the location of your function source code. The function can be located on your local machine, in cloud storage, or in a source repository. Specify a function or class name in your source code as the entry point of your cloud function with the entry point flag. The function or class code is executed when your function runs. Cloud code is a tool that simplifies the development and deployment of cloud run functions. It It allows you to create, deploy, and invoke functions directly within your IDE, making the process more efficient. To specify the type of trigger and related configuration for your function, provide trigger flags. Refer to the Gcloud Functions Deploy Command documentation for more details. You can specify the location of your function's source code for deployment with the source flag. You can deploy your function from a local machine.

### [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 112.73-225.97s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=112s
ID: `146e563141111c74` | Provenance: `original_transcript`

The value of the source flag is a local file system path to the root directory of the function source code. Optionally, use the stage bucket flag to specify a cloud storage bucket to upload your source code to as part of deployment. You can exclude unnecessary files with the .gcloudignore file. Cloud Storage The value of the source flag is the cloud storage path to the bucket that contains the function source code, packaged as a zip file. The function's source files must be located at the root of the zip file. In Cloud Run Functions' first generation, the account performing the deployment needs permission to read from the bucket. In Cloud Run Functions, the Cloud Run Functions service agent needs permission to read from the bucket. Source Repository The value of the source flag is a source repository reference to the location of your function's source code. You can deploy a function source code from a revision in your repository by specifying a revision-slash-revision name in the source repository path. To specify the location of the source code other than the repository root, append the path-slash-source-underscore-directory-underscore-path to the source repository path. The Cloud Run function service agent must have the source repository reader role-slash-source-dot-reader IAM role on the repository. from cloud source repositories also enables you to deploy code hosted in a GitHub or Bitbucket repository. You can also write and deploy a function directly from the Google Cloud Console using the provided inline editor. The editor contains a left pane to view and select source files and the right pane to edit a source file. Let's review the build process for Cloud Run functions. When you deploy a function source code to Cloud Run functions, that source is

### [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 225.97-289.11s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=225s
ID: `e346eb34ca2fbd8f` | Provenance: `original_transcript`

stored in a Cloud Storage bucket. Cloud Build is a service that executes builds on Google Cloud infrastructure. Cloud Build automatically builds your function source code into a container image and pushes that image to Artifact Registry. Cloud Run Functions then accesses this image when it needs to run the container to execute your function. The process of building the image is entirely automatic and requires no direct input from you. the Cloud Build API must be enabled for your project. All the resources used in the build process execute in your own user project, and you have access to all the build logs through Cloud Logging. Cloud Run Functions uses Artifact Registry to store the images built from your function's source code. Artifact Registry is a service that is used to store and manage software artifacts in private repositories, including container images and language packages. Artifact Registry integrates with Cloud Build to store the packages from your bills.

## 04. Lab Intro: Develop and Deploy Cloud Run Functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621680, https://www.youtube.com/watch?v=IcIrrlcDICo

### [page] Introduction to Cloud Run functions - Lab Intro: Develop and Deploy Cloud Run Functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621680
ID: `26afe95e438faaa7` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - Lab Intro: Develop and Deploy Cloud Run Functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621680

Previous

Mark as completed
Next

### [video_transcript] Video IcIrrlcDICo
Source: https://www.youtube.com/watch?v=IcIrrlcDICo
Time: 0.34-58.6s | https://www.youtube.com/watch?v=IcIrrlcDICo&t=0s
ID: `b2c190196bbebc04` | Provenance: `whisper_hq`

Let's now do a lab to develop and deploy Cloud Run functions. In this lab, you create and deploy simple Cloud Run functions with the Google Cloud Console and the Gcloud CLI. You'll first write an HTTP function to process and respond to HTTP requests, and deploy the function in Google Cloud Console to Cloud Run functions. Next, you'll write an event-driven function to respond to cloud storage events when a file is copied to a cloud storage bucket. You will deploy this function using the Gcloud CLI. When developing functions, it's a good practice to develop unit tests for your function before deploying them. In this task in the lab, you write unit tests for your function and test them locally before deploying the function. Cloud Run functions support multiple deployed revisions of a function. In this task in the lab, you deploy more than one revision of a function and split traffic between the two revisions.

## 05. Develop and Deploy Cloud Run Functions (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/505/labs/621681

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621681
ID: `c34b6b62a3a1a287` | Provenance: `extracted_page`

For more information about Cloud Run functions, view the documentation:

- [Cloud Run functions](https://cloud.google.com/functions)
- [Testing Cloud Run functions](https://cloud.google.com/functions/docs/testing/test-overview)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 06. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/505/quizzes/621682

### [page] Introduction to Cloud Run functions - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/quizzes/621682
ID: `bed51888f650357d` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/quizzes/621682

### Quiz

Previous

Next

## 07. Module review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621683, https://www.youtube.com/watch?v=hDMkLSFo52A

### [page] Introduction to Cloud Run functions - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621683
ID: `078d023dee9e5146` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621683

Previous

Mark as completed
Next

### [video_transcript] Video hDMkLSFo52A
Source: https://www.youtube.com/watch?v=hDMkLSFo52A
Time: 0.37-69.47s | https://www.youtube.com/watch?v=hDMkLSFo52A&t=0s
ID: `a044c03b9cadb3f4` | Provenance: `whisper_hq`

Let's review what was discussed in this module. In this module, we introduced Cloud Run Functions and discussed the types of Cloud Run Functions, their features, and their benefits. We reviewed some of the use cases for Cloud Run Functions and completed a lab to create functions in the Google Cloud Console and with the GCloud CLI. You learned that Cloud Run Functions is a fully managed, serverless Functions-as-a-Service platform that enables you to create single-purpose functions that can be deployed and run on Google Cloud. You learned about the features and benefits of Cloud Run functions that include local development and testing, integration with cloud databases, and autoscalability, and about some of their use cases that include webhooks and APIs and data processing. We reviewed the language runtimes that are supported by Cloud Run functions and their basic directory structure requirements when developing in Node.js, Python, and Go. You learned how Cloud Run functions are built and deployed and completed a lab on deploying Cloud Run functions from the Google Cloud Console and the G Cloud CLI.

## 08. Triggering functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621684, https://www.youtube.com/watch?v=VMjHWjj9i5I

### [page] Calling and connecting Cloud Run functions - Triggering functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621684
ID: `1853ec3c3165d9f8` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Triggering functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621684

Previous

Mark as completed
Next

### [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 0.77-128.19s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=0s
ID: `79ca3dd6134d4082` | Provenance: `whisper_hq`

In this module, we'll discuss how you can call Cloud Run functions with function triggers. You will learn about the different types of function triggers and how to use them when deploying your functions. We will also discuss how to connect Cloud Run functions to virtual private cloud VPC networks within your cloud infrastructure. Finally, we will review connecting Cloud Run functions with workflows. We'll first discuss cloud-run functions triggers, then how to connect cloud-run functions with workflows, and how to connect cloud-run functions to resources in a VPC network. You can then put this in practice by completing an optional lab to connect cloud-run functions to resources in a VPC network. Finally, we'll review the topics that were discussed in this module. Let's get started with Cloud Run Functions triggers. You set up Cloud Run Functions to execute in response to various scenarios by specifying a trigger for your function. Triggers can be HTTPS requests or one of several supported cloud events. There are two categories of triggers. HTTP triggers, which react to HTTP requests and correspond to HTTP functions. And event triggers, which react to events within your Google Cloud project and correspond to event-driven functions. You specify triggers as part of function deployment. You can have the same event cause multiple functions to execute by deploying multiple functions with the same trigger source settings. But you cannot bind the same function to more than one trigger at a time. With event-driven Cloud Run functions, you can create EventARQ event triggers using filters. Event filters can include the service name, method name, event type, and other information. You can create triggers with the correct event filters in the Google Cloud Console or with

### [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 128.19-253.81s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=128s
ID: `e9840950bd3fcf78` | Provenance: `whisper_hq`

the G-Cloud CLI. All event-driven Cloud Run functions use EventARQ for event delivery. EventARQ supports more than 90 Google Cloud sources, including events from cloud audit logs, external SaaS event sources, and custom sources by publishing to PubSub. You can integrate Cloud Run functions with any other Google service that supports PubSub as an event bus, for example, Cloud Logging and Cloud Scheduler. This is possible because Cloud Run functions can be triggered by messages on a PubSub topic. You can also use HTTP Cloud Run functions as task handlers with Cloud Tasks. Using the Gmail Push Notification API, you can send Gmail events to a PubSub topic and consume them with Cloud Run functions. HTTP triggers enable a function to run in response to HTTPS requests. When you specify an HTTP trigger for a function, the function is assigned a URL at which it can receive requests. Run functions are assigned an HTTPS endpoint at which they can be invoked. HTTP triggers support the get, post, put, delete, and options request methods. PubSub triggers enable functions to be called in response to PubSub messages. When you specify a PubSub trigger for a function, you also specify a PubSub topic. Your function will be called whenever a message is published to the specified topic. For a function to use a PubSub trigger, it must be implemented as an event-driven function. If a Cloud event function is used, the PubSub event data is passed to the function in the Cloud events format. If a background function is used, the PubSub event data is passed to the function in the PubSub message format. In Cloud run functions, PubSub triggers are implemented as a type of event arc trigger. Cloud storage triggers enable functions to be called in response to changes in cloud storage.

### [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 254.81-374.69s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=254s
ID: `ac5495da1c732755` | Provenance: `whisper_hq`

When you specify a cloud storage trigger for a function, you choose an event type and provide a specific cloud storage bucket. The function will be called whenever a change occurs on an object or file within the specified bucket. For a function to use a cloud storage trigger, it must be implemented as an event-driven function. If a cloud event function is used, the cloud storage event data is passed to the function in the cloud events format. If a background function is used, the cloud storage event data is passed to the function in the storage object data format. In Cloud Run functions, cloud storage triggers are implemented as a type of event arc trigger. Firestore triggers enable functions to handle events in Firestore that is in the same Google Cloud project as the function. When you specify a Firestore trigger for a function, you choose an event type and a document path. When an event of the specified type occurs on a document, the function is invoked. Firestore supports create, update, delete, and write events. The function receives a data object with a snapshot of the affected document. Firestore triggers only apply at the document level. It is not possible to create a trigger for a specific document field or collection. Firestore must be in the same Google Cloud project as the function. The function can be a cloud event or background function based on the language runtime. Cloud Run functions supports triggers for various Firebase services. Google Analytics for Firebase, Firebase Cloud Run Functions First Generation Only, Firebase Realtime Database, Firebase Authentication for Cloud Run Functions First Generation Only, and Firebase Remote Config. You can handle events in the Firebase service that is in the same Google Cloud project as the function.

## 09. Connecting Cloud Run functions with workflows (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621685, https://www.youtube.com/watch?v=C3-HeJgyCb0

### [page] Calling and connecting Cloud Run functions - Connecting Cloud Run functions with workflows | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621685
ID: `311112e6ed7e00af` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Connecting Cloud Run functions with workflows | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621685

Previous

Mark as completed
Next

### [video_transcript] Video C3-HeJgyCb0
Source: https://www.youtube.com/watch?v=C3-HeJgyCb0
Time: 0.0-128.5s | https://www.youtube.com/watch?v=C3-HeJgyCb0&t=0s
ID: `bd61d80b2939d5da` | Provenance: `whisper_hq`

Let's now discuss how you can use Workflows to connect cloud-run functions and link a series of services together. What is Workflows? Workflows is a fully managed, serverless orchestration platform that executes services in an order that you define, a workflow. It acts as the central orchestrator for the service orchestration pattern. design and deploy workflows which orchestrate and combine Google Cloud services and API calls. To build stateful automated processes, workflows can include custom services or functions that are hosted on Cloud Run. A workflow provides a central source of truth for the application flow. Each execution of a workflow is logged and is observable, which makes it easier to understand the current state of the workflow and troubleshoot any issues. A workflow can hold state, retry, poll or wait for up to a year. This flexibility allows for creation of long-running business processes. You can use workflows to connect a series of services together that include HTTP services built with Cloud Run functions, external APIs and other cloud services like Cloud Run. With this approach, you can create a flexible serverless application. The first step to build a workflow is to enable the required Google APIs for Cloud Run functions, Cloud Run workflows, and any other services that you use. You may also need to create any service accounts that are required to access these services. Next, write and deploy the functions. These functions are HTTP functions with HTTP triggers that generate URL endpoints that are used to invoke the functions. Test the functions individually with curl or any other HTTP client. It's also a best practice to test the functions locally before deployment. You then create the workflow that connects the Cloud Run functions.

### [video_transcript] Video C3-HeJgyCb0
Source: https://www.youtube.com/watch?v=C3-HeJgyCb0
Time: 129.3-257.9s | https://www.youtube.com/watch?v=C3-HeJgyCb0&t=129s
ID: `cf9d0ceee8650f5f` | Provenance: `whisper_hq`

After the workflow is created, you deploy and execute it. A workflow is made up of a series of steps that are described using the workflow's syntax. The set of steps is the workflow definition and can be written in either YAML or JSON format. In the sample workflow definition, the Cloud Run function's steps cfn1 and cfn2 are invoked from the workflow through an HTTP request using the GET and POST methods, respectively. The URLs to the functions are provided as arguments in the function definition. The result generated by the first Cloud Function is provided as input to the second Cloud Function. The workflow definition also includes the configuration to connect to an external REST API endpoint with the result of the second Cloud Function passed in a query parameter, and configuration that connects a Cloud Run service in the workflow. The result generated by the Cloud Run service is the result of the workflow. In this section, we discuss how you can connect Cloud Run functions to resources in a VPC network. You use serverless VPC access to connect Cloud Run functions directly to your VPC network. A virtual private cloud VPC network is a virtual version of a physical network implemented inside Google's production network. It's a global resource that consists of a list of regional virtual subnetworks or subnets in data centers, all connected by a global wide area network. With serverless VPC access, you can connect Cloud Run functions directly to your VPC network and enable access to compute-engined VM instances, memory store, and other resources with an internal IP address. With Serverless VPC Access, you can send requests and receive responses to and from your VPC network using internal DNS and internal IP addresses so that traffic is not exposed to the Internet.

### [video_transcript] Video C3-HeJgyCb0
Source: https://www.youtube.com/watch?v=C3-HeJgyCb0
Time: 259.0-333.72s | https://www.youtube.com/watch?v=C3-HeJgyCb0&t=259s
ID: `1a2cb926fa7dcdf5` | Provenance: `whisper_hq`

To configure Serverless VPC Access, you enable the Serverless VPC Access API, Create a Serverless VPC Access Connector in your Google Cloud project. A Serverless VPC Access Connector is a resource that handles traffic between your Serverless Cloud Run Functions environment and your VPC network. Attach the connector to a VPC network and region. The region that is configured for the connector must match the region where your Cloud Run Functions are deployed. A subnet, or CIDR range, must be configured exclusively for use by the connector. After you have created a serverless VPC access connector, you must configure each function that you want to connect to your VPC network. You can configure a function to use the connector from the Google Cloud Console or the G-Cloud CLI. You can also restrict your connector's access to resources in your VPC network by using firewall rules and connect Cloud Run Functions to resources in a shared VPC network. For more information on configuring serverless VPC access connectors, refer to the reading document provided with this course and the Cloud Run Functions website documentation.

## 10. Lab Intro: Connect Cloud Run Functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621686, https://www.youtube.com/watch?v=SUvgmESQ0CM

### [page] Calling and connecting Cloud Run functions - Lab Intro: Connect Cloud Run Functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621686
ID: `b67c0de7d1d32513` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Lab Intro: Connect Cloud Run Functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621686

Previous

Mark as completed
Next

### [video_transcript] Video SUvgmESQ0CM
Source: https://www.youtube.com/watch?v=SUvgmESQ0CM
Time: 0.4-70.62s | https://www.youtube.com/watch?v=SUvgmESQ0CM&t=0s
ID: `962bddbc029f6f5f` | Provenance: `whisper_hq`

This is an optional lab that teaches you how to connect Cloud Run functions to resources in a VPC network. In this lab, you create a serverless VPC access connector to connect Cloud Run functions to a memory store for Redis instance and to a VM instance in your VPC network. Memory store is a fully managed in-memory data store service for Redis and Memcached on Google Cloud. You first create a memory store instance for Redis. next you create a serverless vpc access connector a connector enables your cloud run functions to connect to resources in a vpc network then you write and deploy an event driven function that receives a message from a pub sub topic and using the connector stores the message data in the memory store for redis datastore you also write an http function to fetch the message data from the Redis data store using the connector and return the data in an HTTP response. You then create a VM with a simple web server in your network and write an HTTP function to access the web server using the serverless VPC access connector.

## 11. Connect Cloud Run Functions (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/505/labs/621687

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

## 12. Configuring Serverless VPC Access for Cloud Run Functions (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/505/documents/621688

### [page] Calling and connecting Cloud Run functions - Configuring Serverless VPC Access for Cloud Run Functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `2e0897412984da38` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Configuring Serverless VPC Access for Cloud Run Functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/documents/621688

Download document

Previous

Next

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `9d6d0c60ef70df1f` | Provenance: `recovered_local_resource`

## Page 1

Con guring Serverless VPC 
Access for Cloud Run Functions
Course reading 
___
This is a brief document that describes how you can conﬁgure Serverless VPC Access for your 
Cloud Run functions. By conﬁguring Serverless VPC Access, you enable Cloud Run functions to 
connect to your internal resources in your VPC network.
What is Serverless VPC Access

1
Conﬁguring Serverless VPC Access

1
Restricting connector access

2
Using ingress rules

2
Using egress rules

3
Connecting to a Shared VPC network

3
Conﬁguring a connector in a host project

4
Conﬁguring a connector in a service project

4
Connector in service project versus host project

4
Related documentation

5
Conﬁdential + proprietary

## Page 2

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `a0d0b4786721a525` | Provenance: `recovered_local_resource`

What is Serverless VPC Access
Serverless VPC Access is a conﬁguration that you create in your Google Cloud project to 
connect Cloud Run functions directly to your VPC network. This conﬁguration enables access to 
Compute Engine VM instances, Memorystore, and other resources with an internal IP address 
that are in your VPC network.
With Serverless VPC Access, you can send requests and receive responses to and from your 
VPC network using internal DNS and internal IP addresses, so that traﬃc is not exposed to the 
internet.
A Virtual Private Cloud (VPC) network is a virtual version of a physical network, implemented 
inside Google's production network. It’s a global resource that consists of a list of regional 
virtual subnetworks (subnets) in data centers, all connected by a global wide area network.
Con guring Serverless VPC Access
To conﬁgure Serverless VPC Access:
1. Enable the Serverless VPC Access API.
2. Create a Serverless VPC Access connector in your Google Cloud Project.
3. Attach the connector to a VPC network and region. The region that is conﬁgured for the 
connector must match the region where your Cloud Run functions are deployed.
A Serverless VPC Access connector is a resource that handles traﬃc between your serverless 
Cloud Run functions environment and your VPC network.
Conﬁgure the connector with an unused /28 subnet or non-overlapping /28 CIDR range. The 
subnet or CIDR range must be used exclusively by the connector and no other resources.
After the connector is created, you use the connector by deploying each function specifying the 
connector name and optional ﬂags.
$ gcloud functions deploy FUNCTION_NAME --vpc-connector 
CONNECTOR_NAME FLAGS...
Conﬁdential + proprietary
1

## Page 3

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `4c2ed6527fcfb459` | Provenance: `recovered_local_resource`

Restricting connector access
You can restrict your connector's access to resources in your VPC network by using ﬁrewall 
rules.
Using ingress rules
When connecting to a standalone VPC network or a Shared VPC network that has the connector 
in the host project, an implicit ﬁrewall rule with priority 1000 is automatically created on your 
VPC network to allow ingress from the connector's subnet or CIDR range to all resources in the 
VPC network.

Connector subnet/CIDR range

To override the implicit ﬁrewall rule that Serverless VPC Access creates on your VPC network by 
default, create an ingress ﬁrewall rule with priority lower than 1000 to deny ingress from the 
connector network tag or CIDR range. 
Source connector tag/CIDR range
You can then restrict connector access by creating ingress rules on the destination resource.
To allow connector traﬃc to the resource that should receive connector traﬃc, create another 
ingress ﬁrewall rule with a lower priority than that of the previous rule, targeting the resource in 
your VPC network that you want the VPC connector to access.
Source connector tag/CIDR range          Target resource tag
Conﬁdential + proprietary
2

## Page 4

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `39639c8042bccc9d` | Provenance: `recovered_local_resource`

Using egress rules
You can also restrict connector access by creating egress rules on the connector in the VPC.
Create an egress ﬁrewall rule on your connector to prevent it from sending outgoing traﬃc.
Target connector tag
Then, to allow egress traﬃc from your connector to a speciﬁc destination CIDR range, create 
another ﬁrewall rule with a lower priority than that of the previous rule. 
Set the destination range to the CIDR range of the resource in your VPC network that you want 
your connector to be able to access.
Target connector tag                       Destination CIDR range
Connecting to a Shared VPC network
You can connect Cloud Run functions directly to a Shared VPC network by using Serverless VPC 
Access. This allows Cloud Run functions to access resources in the Shared VPC network, such 
as Compute Engine VM instances, and any other resources with an internal IP address.
For a Shared VPC, Serverless VPC Access connectors can be conﬁgured in two different ways:
● 
Create a connector in each service project with Cloud Run functions that need access to 
the resources in your network.
● 
Create a shared connector in the host project.
Conﬁdential + proprietary
3

## Page 5

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `9389f12825fa36b3` | Provenance: `recovered_local_resource`

To configure Serverless VPC Access for a Shared VPC:
1. Enable the Serverless VPC Access API.
2. Create a Serverless VPC Access connector in each service project or in the host project.
3. Configure the connector and subnet.
4. Perform additional configuration depending on the connector being in the host or service 
projects.
5. Configure your Cloud Run functions to use the connector to send traffic to the VPC 
network.
Conﬁguring a connector in a host project
To conﬁgure a connector in a host project:
1. Enable the Cloud Functions API for the service project. This is required to add IAM roles 
and for the service project to use Cloud Run functions.
2. To provide access to the connector, grant the service project’s Cloud Functions Service 
Agent the 
Serverless VPC Access User
 IAM role on the host project.
3. To make the connector discoverable, grant the 
Serverless VPC Access Viewer
 IAM role 
on the host project, and the 
Compute Network Viewer
 role on the service project.
Conﬁguring a connector in a service project
To conﬁgure a connector in a service project:
1. Create ﬁrewall rules to allow requests from NAT and health check IP ranges to reach the 
connector and to be reached by the connector. These ranges are used by the Google 
infrastructure underlying Cloud Run functions.
2. Optionally limit the scope of the ﬁrewall rules to target speciﬁc resources in the network.
3. Grant the 
Compute Network User
 role in the host project to the service project’s 
cloudservices
 and 
vpcaccess
 service accounts. This is required for each service project 
that uses the VPC connector.
Connector in service project versus host project
There are advantages in setting up connectors in each service project with Cloud Run functions 
that need access to resources in the Shared VPC

### [recovered_document] document: 621688
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621688
ID: `686c24ddf0ad6b85` | Provenance: `recovered_local_resource`

network. There are also other advantages in 
Conﬁdential + proprietary
4

## Page 6

setting up connectors in the host project.
Connector in service project
Connector in host project
Isolation
Each connector has dedicated bandwidth 
and is unaffected by bandwidth use of 
connectors in other service projects.
Centralized network management
Allows centralized management of network 
resources in the host project.
Chargebacks
Charges incurred by connectors are 
associated with the service project 
containing the connector.
IP address space
Preserves IP address space as each 
connector instance requires an IP address.
Security
Limit the access scope of the services in the 
project with ﬁrewall rules. (principle of least 
privilege)
Maintenance
Reduces maintenance because each 
connector may be used by multiple services 
across service projects.
Team independence
Separate teams can create and manage the 
connectors in each service project.
Idle time and cost
Fewer connectors may reduce connector 
idle time and the cost when not serving 
traﬃc.
Related documentation
For more information, view the documentation at the links provided:
Configuring networking for Cloud Run functions
Serverless VPC Access
Conﬁdential + proprietary
5

## 13. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/505/quizzes/621689

### [page] Calling and connecting Cloud Run functions - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/quizzes/621689
ID: `89f7fb96518d9edf` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/quizzes/621689

### Quiz

Previous

Next

## 14. Module review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621690, https://www.youtube.com/watch?v=wg5TIZv7k74

### [page] Calling and connecting Cloud Run functions - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621690
ID: `06d01d6a3d687c41` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621690

Previous

Mark as completed
Next

### [video_transcript] Video wg5TIZv7k74
Source: https://www.youtube.com/watch?v=wg5TIZv7k74
Time: 0.37-47.09s | https://www.youtube.com/watch?v=wg5TIZv7k74&t=0s
ID: `308b7e2dffb8bc5e` | Provenance: `whisper_hq`

Let's review what was discussed in this module. In this module, we discussed triggers and how they are used to trigger Cloud Run functions. We also discussed how to connect functions with workflows and how to connect functions to resources in a VPC network. You learned about HTTP and event triggers that are used to invoke Cloud Run functions. You learned how to connect Cloud Run functions with workflows, Google Cloud's serverless orchestration platform that executes cloud services as a series of steps in a workflow. We discussed how you can connect Cloud Run functions to internal resources in a VPC network, and reviewed an optional lab to connect Cloud Run functions to memory store and a VM resource in a network.

## 15. Accessing and authenticating to functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621691, https://www.youtube.com/watch?v=4yELoBdZnsQ

### [page] Securing Cloud Run functions - Accessing and authenticating to functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621691
ID: `c2202501576be4e9` | Provenance: `extracted_page`

# Securing Cloud Run functions - Accessing and authenticating to functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621691

Previous

Mark as completed
Next

### [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 0.4-125.8s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=0s
ID: `5d168b50e092707b` | Provenance: `whisper_hq`

Welcome to this module on Securing Cloud Run Functions. In this module, we discuss how to secure Cloud Run Functions with identity and network-based access controls. You learn how to authenticate and authorize access to Cloud Functions, and how to protect Cloud Run Functions and related data with encryption keys. We'll first discuss how you can secure access to your Cloud Run Functions and how to authenticate and authorize to Cloud Run functions during invocation. We'll also discuss how you can protect Cloud Run functions and the associated data. Finally, we'll review what was discussed in this module. Let's get started with securing access to Cloud Run functions. You secure access to Cloud Run functions with identity-based access controls and network-based access controls. To secure access with identity-based access controls, the first step is to validate the identity credential and make sure that the requester is who it says it is. Once the requester's identity has been authenticated, its level of access or permissions can be evaluated. This step is called authorization. By default, functions are deployed as private and require authentication. You can also deploy a function as public and not require authentication. Cloud Run Functions supports two different kinds of identities. Service accounts, which serve as the identity of a non-person like a function, application, or a VM. And user accounts, which represent people, either as individual Google account holders or as part of a Google group. To authenticate to Cloud Run Functions, clients create a token based on the service account or user account credential. The token has a limited lifetime, is passed with the request, and serves to safely authenticate the account. The token-based authentication is used to limit

### [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 125.8-258.22s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=125s
ID: `3ea281f00b80397a` | Provenance: `whisper_hq`

the potential damage that might occur if the service or user account credential is leaked. Cloud Run Functions uses two types of tokens. OAuth 2.0 access tokens used to authenticate API calls, and ID tokens used to authenticate calls to develop a created code, for example, a function calling another function. The tokens are created using the OAuth 2.0 framework and Open Identity Connect, or OIDC. Once the identity of the requesting entity has been confirmed, the permissions of the identity are evaluated. The permissions are granted when the authenticated account was set up. Cloud Run Functions uses Identity and Access Management to evaluate permissions using roles. A role is a set of individual permissions that are grouped together and assigned to the account, either directly or through a policy configuration. Each individual permission in the role set usually corresponds to a single REST API call exposed by the requested service. For more information on this process, see the documentation on authorizing access with IAM. To authorize identities to perform administrative actions like creating, updating, and deleting functions, you add principles or identities a user or service account email to the function with the appropriate IAM roles. Roles include permissions that define a set of allowed actions that can be performed on the function. The predefined roles that are supported by Cloud Run Functions are Cloud Functions Admin, Cloud Functions Developer, Cloud Functions Invoker, and Cloud Functions Viewer. You can authorize access to a function in the Google Cloud Console or with the GCloud CLI. For a complete list of user roles and service accounts used with Cloud Run Functions, see the access control with IAM documentation. For a list of permissions in each role,

### [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 258.86-383.32s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=258s
ID: `98cae7de06b7c4a8` | Provenance: `whisper_hq`

see the Cloud Functions IAM roles documentation. Event-driven functions can only be invoked by the event source that they are subscribed to. HTTP functions can be invoked by different types of identities, for example, a developer who is testing the function, or a service that uses the function. These identities must provide an ID token with the appropriate permissions for authentication and authorization. When testing a function as a developer, you must have a user account to access Cloud Run functions with a role that contains the appropriate permissions on the function being invoked. Then generate an ID token using this account and pass the token in the authorization header of the request to the function. Functions often need access to other resources in Google Cloud to do their work. Every function is associated with a service account that serves as its identity when the function accesses other resources. The service account that a function uses as its identity is known as its runtime service account. Cloud Run functions use a default runtime service account for function identity. The Compute Engine default service account or the App Engine default service account for first generation. Use the default service account for testing and development purposes only. For production, specify a different individual runtime service account when deploying a function and grant the runtime service account only the minimum set of permissions required to achieve its goal. When building services that connect multiple functions, ensure that each function can only send requests to a specific subset of your functions. To configure a receiving function to accept requests from a specific calling function, grant the Cloud Run Invoker role to the calling function's service account

### [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 383.32-513.26s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=383s
ID: `13ae6fd8e09b8c0a` | Provenance: `whisper_hq`

on the receiving function. For Cloud Run functions first generation, grant the Cloud Run function's Invoker role role slash cloud functions dot invoker the calling function must also provide a google signed id token for authentication with the audience field aud set to the url of the receiving function the id token must be sent in an authorization header in the request to the function to learn more about generating the token view the documentation you can also limit access by specifying network settings for Cloud Run functions. Network settings enable you to control network ingress and egress to and from individual functions. Ingress settings restrict whether a function can be invoked by resources outside of your Google Cloud project or VPC service control service perimeter. You can choose to allow all traffic, allow internal traffic only, or allow internal traffic and traffic from cloud load balancing. Internal traffic is traffic from workflows and VPC networks in the same project or VPC service controls perimeter. egress settings control the routing of outbound HTTP requests from a function. To specify egress settings, you must connect functions to a VPC network using a serverless VPC access connector. egress settings control which types of traffic are routed through the connector to your vpc network you can set egress settings to route all outbound traffic from the function through the connector or route only requests to private ips through the connector you can use vpc service controls with cloud run functions to add additional security to your functions to do this you create a service parameter and add one or more projects to the parameter. For shared VPCs, add the host and service projects to the parameter. And restrict the Cloud Functions API by setting up

### [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 513.26-544.42s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=513s
ID: `8c623ef8bb82caf6` | Provenance: `whisper_hq`

organization policies that control the network settings for functions in the service parameter. With the organization policies in place, HTTP functions will only accept traffic that originates from a vpc network within the service perimeter all functions must use a serverless vpc access connector and functions must route all egress traffic through your vpc network View the VPC Service Controls with Cloud Run Functions documentation for more details.

## 16. Protecting functions and data (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621692, https://www.youtube.com/watch?v=jztPfU2Dgm0

### [page] Securing Cloud Run functions - Protecting functions and data | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621692
ID: `0426af74d4e5aade` | Provenance: `extracted_page`

# Securing Cloud Run functions - Protecting functions and data | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621692

Previous

Mark as completed
Next

### [video_transcript] Video jztPfU2Dgm0
Source: https://www.youtube.com/watch?v=jztPfU2Dgm0
Time: 0.0-133.22s | https://www.youtube.com/watch?v=jztPfU2Dgm0&t=0s
ID: `60748fab8300131c` | Provenance: `whisper_hq`

Let's discuss how you can protect your Cloud Run functions and its data. You can use Cloud Key Management Service to create and manage encryption keys that protect your Cloud Run functions and related data at rest. The keys are known as Customer Managed Encryption Keys and are owned by you and not controlled by Google. can be stored as software keys in an HSM cluster or externally. Deploying a function with a CMEK protects the data associated with it by using an encryption key that only you can access. If the key is disabled or destroyed, no one, including you, can access the data that is protected by the key. The following types of Cloud Run functions data are encrypted when using a CMEK. Function source code uploaded for deployment and stored by Google in cloud storage and used in the build process. The results of the function build process including the container image, build from your function source code and each instance of the function that is deployed. The data at rest for internal event transport channel. To set up CMEK for Cloud Run functions, create a single region encryption key. To store your function images, create an Artifact Registry repository with the CMEK enabled. Use the same key for the repository as the one used to enable CMEK for the function. Grant the Cloud Run functions, Artifact Registry and Cloud Storage service accounts access to the key. Enable CMEK on your function. A sample use case for using CMEX involves storing and accessing objects in cloud storage buckets. You can use customer-managed encryption keys on individual objects, or configure your bucket to use a key by default on all new objects added to the bucket. Objects that are uploaded are stored encrypted with the CMEX.

### [video_transcript] Video jztPfU2Dgm0
Source: https://www.youtube.com/watch?v=jztPfU2Dgm0
Time: 133.22-241.36s | https://www.youtube.com/watch?v=jztPfU2Dgm0&t=133s
ID: `6ba9d89f9a14149a` | Provenance: `whisper_hq`

A Cloud Run function can be triggered from event arc whenever there are changes to objects in the Cloud Storage bucket. The function can then retrieve the decrypted object from the bucket in Cloud Storage. You can also implement a function to encrypt individual objects and upload them to Cloud Storage. To use CMEX, you must grant your project's Cloud Storage service account or service agent access to the key. To grant service accounts access to the key, add each service account as a principal of the key and then grant the service account the Cloud KMS CryptoKey Encryptor Decryptor role. The service account email used is that of the Cloud Run Functions service agent, Artifact Registry service agent, Cloud Storage service agent. After setting up an Artifact Registry repository with CMake enabled and granting the required service agents access to your key, you can enable CMEC for your function by deploying the function and specifying the key and repository. Cloud Run Functions uses the primary version of a key for CMEK protection. You cannot specify a particular key version to use when enabling CMEK for your functions. If a key is destroyed or disabled, all the requisite permissions on it are revoked, active instances of functions protected by the key are not shut down. Executions of these functions that are already in progress will continue to run. New executions will fail as long as Cloud Run functions does not have access to the key. Executions that require new function instances will fail.

## 17. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/505/quizzes/621693

### [page] Securing Cloud Run functions - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/quizzes/621693
ID: `323d521134032edd` | Provenance: `extracted_page`

# Securing Cloud Run functions - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/quizzes/621693

### Quiz

Previous

Next

## 18. Module review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621694, https://www.youtube.com/watch?v=E_2c2q0aT9k

### [page] Securing Cloud Run functions - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621694
ID: `a5f015601e0dbfa5` | Provenance: `extracted_page`

# Securing Cloud Run functions - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621694

Previous

Mark as completed
Next

### [video_transcript] Video E_2c2q0aT9k
Source: https://www.youtube.com/watch?v=E_2c2q0aT9k
Time: 0.02-54.02s | https://www.youtube.com/watch?v=E_2c2q0aT9k&t=0s
ID: `51dbd9edad646023` | Provenance: `whisper_hq`

Let's review the topics that were discussed in this module. In this module, we discussed how to securely access and authenticate to Cloud Run functions with identity and network-based access controls. You also learned about function identity and how to protect Cloud Run functions with customer-managed encryption keys. You learned how to use identity and network ingress and egress settings to secure access to Cloud Run functions. We learned how to use service and user accounts with appropriate roles to authenticate to Cloud Run functions, and how to use a function's runtime service account or function identity to authenticate to other functions. We also discussed how you can use customer-managed encryption keys to protect Cloud Run functions and their data, and reviewed a sample function's use case of using CMEKs with cloud storage.

## 19. Integrating functions with cloud databases (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621695, https://www.youtube.com/watch?v=y0DLEzwh2Ew

### [page] Integrating with cloud databases - Integrating functions with cloud databases | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621695
ID: `62c1c3f4172ce1b9` | Provenance: `extracted_page`

# Integrating with cloud databases - Integrating functions with cloud databases | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621695

Previous

Mark as completed
Next

### [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 0.59-122.89s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=0s
ID: `2920f78f4aa4f84f` | Provenance: `whisper_hq`

In this module, we discuss how you can integrate your functions with cloud databases. You'll learn how to securely connect your functions to read and write data from and to Firestore and Memorystore databases in Google Cloud. In this module, we first discuss how to connect Cloud Run functions to Memorystore, Google Cloud's cache service, and discuss how you can use environment variables with Cloud Run functions. We'll then discuss how you can connect Cloud Run functions to Firestore and how you can use secrets with Cloud Run functions. You'll then complete a lab on integrating Cloud Run functions with Firestore. Finally, we review what was discussed in this module. Let's begin. You can integrate Cloud run functions with Firestore, Cloud SQL, Spanner, Bigtable, BigQuery, and with Memorystore, Google Cloud's in-memory cache service. In this module, we discuss how you can connect your Cloud Run functions to Memorystore and Firestore. For information about connecting to other cloud databases, refer to the documentation. Memorystore is a Google Cloud service that provides a highly available, scalable, and secure in-memory cache solution for Redis and Memcached. It's a fully managed service that automates provisioning, replication, failover, and patching. It's also integrated with IAM for secure access and with cloud monitoring for service monitoring and alerting. For a complete list of features, see the memory store documentation. Redis is an open source in-memory data structure store used as a database, cache, message broker, and streaming engine. Memcached is an open-source distributed memory object caching system. You can connect to a Redis instance from Cloud Run functions by using serverless

### [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 122.89-245.91s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=122s
ID: `e6c7d6b9338676ac` | Provenance: `whisper_hq`

VPC access. Once you've determined your Redis instance's authorized VPC network, you create a serverless VPC access connector in the same region as your function. Then, attach the connector to the Redis instance's authorized VPC network. Specify the network, region, and IP address range when the VPC connector is created. Ensure that the connector is in a ready state before using it. Deploy the function specifying the path and name of the connector, and environment variables for the Redis host IP address and port. Your function code can then use these environment variables to instantiate a client that connects to the Redis service. To invoke the function, send an HTTP GET request to the function's URL endpoint. The source code for this function can be found on GitHub. Cloud Run Functions supports the use of environment variables. Environment variables are key value pairs that can be set for Cloud Run Functions at deployment time. The variables are accessed by a function code at runtime or as configuration information for the buildpack system. They are stored in the Cloud Run Functions backend, are bound to a single function, and exist within the same function lifecycle. You can provide the environment variable key value pairs when you deploy your function with the Gcloud CLI or in the Google Cloud Console. You can store them in a YAML file in source control and provide the name of the file during function deployment. For more information on using environment variables with Cloud Run functions, see the documentation. To access runtime environment variables in your function written in Python, use the OS module. To access environment variables in other language runtimes, view the samples in the documentation on the Cloud Run Functions website.

### [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 247.51-378.93s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=247s
ID: `9476dc1338ef0979` | Provenance: `whisper_hq`

Let's now discuss how you can connect Cloud Run Functions to Firestore. Firestore is a Google Cloud service that provides a fully managed serverless NoSQL document database. It provides high availability, scalability with no maintenance Windows or downtime required, and multi-region replication. You store a set of key-value pairs, known as a document in Firestore, and all documents are stored in collections. For a complete list of features, see the Firestore documentation. You can extend Firestore's capabilities with Cloud Run functions by handling events that are triggered by changes in your Firestore database. By implementing function code to handle these events, you can easily add server-side functionality to your application without running your own servers. You can implement your function code to handle Firestore events that occur when a document is created, updated, deleted, or when any of these events occur. These events are exposed by the Cloud Run functions for Firebase SDK that you use in your function's source code. Triggers for Cloud Run functions are available only for Firestore in native mode. It is not available for Firestore in datastore mode. Functions that are triggered on Firestore events must specify a document path and an event type. The document path can reference a specific document or a wildcard pattern and must not contain a trailing slash. When a function is triggered, a snapshot of the data related to the event is available to the function. You can use this snapshot to read from or write to the document that triggered the event. The document snapshot data before and after the update is available to the function. Each function invocation is associated with a specific document in your Firestore database.

### [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 378.93-503.89s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=378s
ID: `99312c73546265f5` | Provenance: `whisper_hq`

You can access that document as a document reference in the ref property of the snapshot returned to your function. This document reference comes from the Firestore Node.js SDK and includes methods that enable you to modify the document that triggered the function. You can also read and write data of documents other than the one that triggered the function using the Firebase Admin SDK. function supports the use of secrets. Let's review how you can use secrets with Cloud Run functions. When your function code needs to access certain databases or APIs, it will need to provide credentials like a database username password or API key. This kind of sensitive information should be securely stored and accessed by the function when it executes. You can use secrets and Google Cloud secret manager to store this information. A secret is an object that contains a collection of metadata like replication locations, labels, permissions, and other information, and the secret versions. A secret version stores the actual secret data, such as an API key or password, as a text string or binary blob. To create and manage secrets, you must enable the Secret Manager API. To access a secret, your function must first be granted access to the secret. This is achieved by granting the appropriate role role slash secret manager dot secret accessor to the function's runtime service account on the secret. To make the secret available to your function, you can mount the secret as a volume so that the function can access it from a file. Mounting the secret as a volume allows your function to reference the latest version of the secret each time the file is read. You can also pass the secret to the function as an environment variable. Because environment variables are resolved at

### [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 503.89-586.75s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=503s
ID: `4f3b185279f03c9c` | Provenance: `whisper_hq`

function instance start up time, with this method your function would have access to a specific version of the secret. To provide your function access to a secret that is in a different project than your function, grant your function's runtime service account access to the secret as previously described. Make the secret available to the function by specifying the secret's resource path that includes the project ID and secret name. A sample use case of using a secret is when your function must access an external service or API that requires an API key to identify the calling application. The key is considered a sensitive piece of information, so it is stored as a secret using Secrets Manager. Write your function code to access the secret by reading the contents of a file or environment variable. The file path is provided when the function is deployed. When deploying the function, provide the secret name and the method to access the secret. The method can be a mounted file path or environment variable. To access the secret, the function's runtime service account must be granted the secret manager secret accessor role on the secret. the API from the function with the secret value which is the API key.

## 20. Lab Intro: Integrate Cloud Run Functions with Firestore (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621696, https://www.youtube.com/watch?v=mNfxF4l4k84

### [page] Integrating with cloud databases - Lab Intro: Integrate Cloud Run Functions with Firestore | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621696
ID: `2879a7a40e394f4c` | Provenance: `extracted_page`

# Integrating with cloud databases - Lab Intro: Integrate Cloud Run Functions with Firestore | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621696

Previous

Mark as completed
Next

### [video_transcript] Video mNfxF4l4k84
Source: https://www.youtube.com/watch?v=mNfxF4l4k84
Time: 0.0-46.88s | https://www.youtube.com/watch?v=mNfxF4l4k84&t=0s
ID: `bfccb2950b2fab30` | Provenance: `whisper_hq`

You'll now complete a lab on integrating Cloud Run functions with Firestore. In this lab, you develop a Cloud Run function to read and write a document to and from a Firestore database and update that document by responding to create events in Firestore. You first set up Firestore by creating and initializing a Firebase project and database. You then write and deploy an HTTP function that creates a document entity in the Firestore database. Next, you write an event-driven function that is triggered when a document is created in the Firestore database. This function will update the data in the document that was originally created. Finally, you create a secret using secret manager and then access that secret in your Cloud Run function.

## 21. Integrate Cloud Run Functions with Firestore (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/505/labs/621697

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `24c8adfbe761e5c1` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/505/labs/621697

#### Checkpoints

Set up Firestore

Check my progress

/ 20

Develop an event-driven function for new Firestore documents

Check my progress

/ 20

Develop an event-driven function for Firestore to update a document

Check my progress

/ 30

Use Secrets with Cloud Run functions

Check my progress

/ 30

Set up Firestore

Check my progress

/ 20

Develop an event-driven function for new Firestore documents

Check my progress

/ 20

Develop an event-driven function for Firestore to update a document

Check my progress

/ 30

Use Secrets with Cloud Run functions

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions can extend your applications and services by integrating with Google Cloud databases namely Firestore, Cloud Spanner, Cloud SQL, Cloud Bigtable and with Memorystore, Google Cloud's in-memory datastore cache service.

In this lab, you create Cloud Run functions that integrate with Firestore, Google Cloud's serverless NoSQL document database. You'll use the Cloud Run functions Framework and Firestore client library for Node.js to create functions, and set up triggers to execute them when events occur in the database.

A Firestore function's lifecycle typically involves these steps:

- Wait for changes to a particular document in the Firestore database.
- Trigger when an event occurs.
- Perform tasks using a data object that is received with a snapshot of the affected document.

## Objectives

In this lab, you will:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `fdbe7ef90f703dc0` | Provenance: `extracted_page`

- Set up a Firestore database.
- Develop and deploy an event-driven function to log information when a document is created in Firestore.
- Develop and deploy an event-driven function to update the document contents.
- Access and use Secrets with Cloud Run functions.
- Use the Google Cloud console to view logs generated by your function.

## Setup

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

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `68a891558002e346` | Provenance: `extracted_page`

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

## Task 1. Set up the environment

In this task, you set up environment variables and enable relevant service APIs that are needed to perform this lab.

### Set environment variables

Before you create Cloud Run functions, you set some environment variables.

1. Sign in to the Google Cloud console with your lab credentials, and open the Cloud Shell terminal window.
2. Run the following command in Cloud Shell to set your Project ID and REGION environment variables.

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
3. Set an environment variable for the Project Number:

PROJECT\_NUMBER=$(gcloud projects describe "$PROJECT\_ID" \
   --format="value(projectNumber)")
4. Set the default region for Cloud Run functions:

gcloud config set functions/region {{{project\_0.default\_region|set at lab start}}}

### Enable APIs

1. To enable service APIs that are needed for this lab, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `74cbaa5a4a0c24fc` | Provenance: `extracted_page`

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   storage.googleapis.com \
   pubsub.googleapis.com

## Task 2. Set up Firestore

To perform the tasks in this lab, you need to set up a Firestore database. Firestore stores data in the form of documents and collections. To use Cloud Run functions with Firestore, you must first set up Firestore before deploying the functions.

1. In the Google Cloud Console, click the Search bar in the top navigation and type **Firestore**. Select **Firestore** from the search results.
2. Click **Create a Firestore database**.
3. Select **Standard Edition**.
4. For Security rules, choose **Open**.
5. In Location type, click **Region**, and then select the lab region set at lab start from the list.

**Note:** If the list of regions is not populated, refresh the browser or try the wizard again from the Cloud console menu.
6. Leave the other settings as their defaults, and click **Create Database**.

Click **Check my progress** to verify the objective.
Set up Firestore.

## Task 3. Develop an event-driven function for new Firestore documents

After your Firestore database is created, you can develop your function code. In this task, you write your function's source code that responds to the creation of new documents in the database. The function logs information about the data received in the function invocation.

### Set up your working directory

Firestore functions are invoked with a `cloudevents` data structure that can be decoded using Protocol Buffers with the `protobuf.js` NPM module. For more information see the links that are provided at the end of the lab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `747032d7217868c9` | Provenance: `extracted_page`

1. To copy the required `.proto` and dependency files from Cloud Storage and extract the contents from the archive, run the following command:

gcloud storage cp gs://cloud-training/CBL493/firestore\_functions.zip . && unzip firestore\_functions && rm firestore\_functions.zip
2. Change to the `firestore_functions` directory:

cd firestore\_functions

The `firestore_functions` directory also contains empty `node.js` and `package.json` files which you will update in the next subtask.

### Write the function code

1. In the Cloud Shell toolbar, click **Open Editor**.

You can switch between Cloud Shell and the code editor using **Open Editor** and **Open Terminal**, or click **Open in new window** to leave the editor open in a separate tab.
2. In the editor, add the following code to the `firestore_functions/index.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `a5cedcfef1068977` | Provenance: `extracted_page`

/\*\*
   \* Cloud Event Function triggered by a change to a Firestore document.
   \*/
   const functions = require('@google-cloud/functions-framework');
   const protobuf = require('protobufjs');
   functions.cloudEvent('newCustomer', async cloudEvent => {
   console.log(`Function triggered by event on: ${cloudEvent.source}`);
   console.log(`Event type: ${cloudEvent.type}`);
   console.log('Loading protos...');
   const root = await protobuf.load('data.proto');
   const DocumentEventData = root.lookupType('google.events.cloud.firestore.v1.DocumentEventData');
   console.log('Decoding data...');
   const firestoreReceived = DocumentEventData.decode(cloudEvent.data);
   console.log('\nNew document:');
   console.log(JSON.stringify(firestoreReceived.value, null, 2));
   const documentData = firestoreReceived.value.fields;
   console.log('Document data:', documentData);
   });
   The code uses the functions framework Node.js library to create a function that processes data delivered using the cloudEvent specification.
3. In the editor, add the following to the `firestore_functions/package.json` file:

{
   "name": "firestore\_functions",
   "version": "0.0.1",
   "main": "index.js",
   "dependencies": {
   "@google-cloud/functions-framework": "^3.1.3",
   "protobufjs": "^7.2.2",
   "@google-cloud/firestore": "^6.0.0"
   }
   }

### Update service account permissions

Grant the Cloud Run functions service agent certain permissions before deploying the function. Run the following commands in Cloud Shell.

1. Click **Open Terminal**.
2. Set an environment variable for the Cloud Run functions service agent's service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `8bf18382c8fcd6c1` | Provenance: `extracted_page`

SERVICE\_ACCOUNT=service-$PROJECT\_NUMBER@gcf-admin-robot.iam.gserviceaccount.com
3. To view and get artifacts from Artifact Registry, grant the `artifactregistry.reader` role to the Cloud Run functions service account:

gcloud projects add-iam-policy-binding $PROJECT\_ID --member serviceAccount:$SERVICE\_ACCOUNT --role roles/artifactregistry.reader --condition=None
   **Note:** If you receive an error from the previous step indicating that the service account does not exist, or that the request has invalid authentication credentials, perform the following steps:
4. Disable the Cloud Functions API:

gcloud services disable cloudfunctions.googleapis.com
5. Re-enable the Cloud Functions API:

gcloud services enable cloudfunctions.googleapis.com
6. Wait a few seconds, and then rerun the command to grant the `artifactregistry.reader` role to the Cloud Run functions service account:

gcloud projects add-iam-policy-binding $PROJECT\_ID --member serviceAccount:$SERVICE\_ACCOUNT --role roles/artifactregistry.reader --condition=None

### Deploy the function

- To deploy the function, run the following command from Cloud Shell:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `ef597810cc951057` | Provenance: `extracted_page`

gcloud functions deploy newCustomer \
  --gen2 \
  --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
  --region={{{project\_0.default\_region|set at lab start}}} \
  --trigger-location={{{project\_0.default\_region|set at lab start}}} \
  --source=. \
  --entry-point=newCustomer \
  --trigger-event-filters=type=google.cloud.firestore.document.v1.created \
  --trigger-event-filters=database='(default)' \
  --trigger-event-filters-path-pattern=document='customers/{name}'
  Firestore supports the *created*, *updated*, *deleted*, and *written* events which you specify as the *trigger-event-filter* option to the deploy command. The path pattern states that all documents in the *customers* collection should be monitored.

After the command executes successfully, the command generates the URL for the function endpoint, as shown in this sample partial command output:

...
  state: ACTIVE
  updateTime: '2024-03-19T21:38:04.917134057Z'
  url: https://{{{project\_0.default\_region|set at lab start}}}-{{{project\_0.default\_region}}}.cloudfunctions.net/newCustomer
  If you receive an error when deploying the function, wait a few minutes before retrying the deploy command. The service account permissions for Eventarc might take some time to propagate.

### Test the function

1. Navigate to **Firestore Studio** in the Cloud console.
2. To create a new document collection, click **Start collection**.
3. For **Collection ID**, type **customers**
4. To generate an ID for a document in this collection, click into **Document ID**.
5. For this document, add a field with the following values:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `479a09a3ab114361` | Provenance: `extracted_page`

| Field name | Field type | Field value |
   | --- | --- | --- |
   | firstname | string | Lucas |
6. Click **Save**.
7. To verify that your Cloud Run function was invoked, on the **Navigation menu** (), click **Cloud Run**.
8. Click the function name **newCustomer**.
9. Click **Logs**.
10. Verify that the log entries generated from the function code are present and display the data from the database document that you created.

You might need to click **Refresh** to view the latest log entries.

Click **Check my progress** to verify the objective.
Develop an event-driven function for new Firestore documents.

## Task 4. Develop an event-driven function for Firestore to update a document

In this task, you develop a function that is triggered when a document is updated in the Firestore database. Your function adds a new field to the document with a value that is derived from the values of some of the other document's fields.

### Write the function code

1. In the editor, add the following code below in the `firestore_functions/index.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `df5d5479f65d776a` | Provenance: `extracted_page`

const Firestore = require('@google-cloud/firestore');
   const firestore = new Firestore({
   projectId: process.env.GOOGLE\_CLOUD\_PROJECT,
   });
   functions.cloudEvent('updateCustomer', async cloudEvent => {
   console.log('Loading protos...');
   const root = await protobuf.load('data.proto');
   const DocumentEventData = root.lookupType(
   'google.events.cloud.firestore.v1.DocumentEventData'
   );
   console.log('Decoding data...');
   const firestoreReceived = DocumentEventData.decode(cloudEvent.data);
   const resource = firestoreReceived.value.name;
   const affectedDoc = firestore.doc(resource.split('/documents/')[1]);
   // Fullname already exists, so don't update again to avoid infinite loop.
   if (firestoreReceived.value.fields.hasOwnProperty('fullname')) {
   console.log('Fullname is already present in document.');
   return;
   }
   if (firestoreReceived.value.fields.hasOwnProperty('lastname')) {
   const lname = firestoreReceived.value.fields.lastname.stringValue;
   const fname = firestoreReceived.value.fields.firstname.stringValue;
   const fullname = `${fname} ${lname}`
   console.log(`Adding fullname --> ${fullname}`);
   await affectedDoc.update({
   fullname: fullname
   });
   }
   });
   You can define multiple functions with their own entry points in the same project *main* file and deploy them separately to Cloud Run functions.

With this approach, every function may share the same set of dependencies even if some of those functions do not need those dependencies.

To minimize the number of dependencies needed for a particular function and reduce it's memory requirements, it is recommended to keep each function's source code in it's own top-level directory with it's own project configuration files.

### Deploy the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `a0abd64556f4a3d7` | Provenance: `extracted_page`

1. To deploy the new function, run the following command from Cloud Shell:

gcloud functions deploy updateCustomer \
   --gen2 \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --region={{{project\_0.default\_region|set at lab start}}} \
   --trigger-location={{{project\_0.default\_region|set at lab start}}} \
   --source=. \
   --entry-point=updateCustomer \
   --trigger-event-filters=type=google.cloud.firestore.document.v1.updated \
   --trigger-event-filters=database='(default)' \
   --trigger-event-filters-path-pattern=document='customers/{name}'
2. Verify the command output indicating that the function has been deployed and the state is `Active`.

### Test the function

1. In the Cloud Console, in **Firestore Studio**, select the existing documents in the `customers` collection with a `firstname` field value of **Lucas**.
2. For this document, click **Add Field**.
3. Add a field with the following values:

| Field name | Field type | Field value |
   | --- | --- | --- |
   | lastname | string | Sherman |
4. Click **Save**.
5. Wait for a few seconds, and then verify that you see a new field `fullname` is added to the document.

This indicates that your function `updateCustomer` was invoked when the document was updated.
6. To verify that your Cloud Run function was invoked, on the **Navigation menu** (), click **Cloud Run**.
7. Click the function name **updateCustomer**.
8. Click **Logs**.
9. Verify that the log entries generated from the function code are present that indicate that the `fullname` field was added to the document.

You might need to click **Refresh** to view the latest log entries.

Click **Check my progress** to verify the objective.
Develop an event-driven function for Firestore to update a document.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `bc860e151e67144c` | Provenance: `extracted_page`

## Task 5. Use Secrets with Cloud Run functions

[Secret Manager](https://cloud.google.com/secret-manager/docs) is a Google Cloud service that securely stores data like API keys, passwords, certificates, credentials, and other sensitive information. You can then access these secrets from Cloud Run functions or other services for use in your function logic or service implementation.

In this task, you create and store a credential as a secret in Secret Manager. You develop a function to access the key in your function logic.

### Create a secret

1. To create and use secrets, run the following command in Cloud Shell and enable the Secret Manager API:

gcloud services enable secretmanager.googleapis.com
2. Create and store a secret named `api-cred` with value `secret_api_key` in Secret Manager:

echo -n "secret\_api\_key" | gcloud secrets create api-cred --replication-policy="automatic" --data-file=-
   The replication-policy is used to determine which regions are used to store secrets and their versions. To specify one or more regions where a secret can be replicated, you can set the replication-policy to *user-managed*.

### Grant access

To access a secret, your function's runtime service account must be granted access to the secret.

- By default, Cloud Run functions uses the Compute Engine default service account as a function's runtime service account.

To authenticate with Secret Manager, grant the `Secret Manager Secret Accessor` role to the Compute Engine default service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `c452002ca9b1fcc1` | Provenance: `extracted_page`

gcloud secrets add-iam-policy-binding api-cred --member=serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com --project=$PROJECT\_ID --role='roles/secretmanager.secretAccessor'
  **Note:** For production use, you should configure your function to authenticate with its own user-managed service account, that is assigned the least-permissive set of roles required to accomplish that function's tasks.

### Access the secret from your function

In this subtask, you modify the previously developed `newCustomer` function to access the secret.

- In the editor, add the following code to the `newCustomer` function in the `index.js` file. Add the code at the end of the function after the last `console.log` statement in the function body:

// BEGIN access a secret
  const fs = require('fs/promises');
  try {
  const secret = await fs.readFile('/etc/secrets/api\_cred/latest', { encoding: 'utf8' });
  // use the secret. For lab testing purposes, we log the secret.
  console.log('secret: ', secret);
  } catch (err) {
  console.log(err);
  }
  // End access a secret
  The function code reads the secret value from a file that is mounted to a volume that is accessible to the function. You configure this method of accessing the secret when you deploy the function in the next step.

### Redeploy the function

1. In Cloud Shell, redeploy the `newCustomer` function with the secret:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `b2b6c793765f41d1` | Provenance: `extracted_page`

gcloud functions deploy newCustomer \
   --gen2 \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --region={{{project\_0.default\_region|set at lab start}}} \
   --trigger-location={{{project\_0.default\_region|set at lab start}}} \
   --source=. \
   --entry-point=newCustomer \
   --trigger-event-filters=type=google.cloud.firestore.document.v1.created \
   --trigger-event-filters=database='(default)' \
   --trigger-event-filters-path-pattern=document='customers/{name}' \
   --set-secrets '/etc/secrets/api\_cred/latest=api-cred:latest'
   The *set-secrets* deploy command option specifies the mount path: /etc/secrets/api\_cred, and the secret path: /latest.

By referencing a secret as a volume, your function accesses the latest secret value from Secret Manager each time the file is read from disk.

Your function can also access a specific version of the secret value as an environment variable. View the documentation on [using secrets with Cloud Run functions](https://cloud.google.com/functions/docs/configuring/secrets) for more information.
2. After the function is deployed, verify that it has access to the secret:

gcloud functions describe newCustomer

The output from the `describe` command includes information about the secret. Here's a partial output from the command:

...
   secretVolumes:
   - mountPath: /etc/secrets/api\_cred
   projectId: '{{{project\_0.project\_id|Project\_ID}}}'
   secret: api-cred
   versions:
   - path: /latest
   version: latest
   ...

### Test the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/505/labs/621697
ID: `2e74ee721913c73a` | Provenance: `extracted_page`

1. To test the function, repeat the test from the previous task to add a new customer document from **Firestore Studio** in Cloud console.
2. To view the function's logs in the Cloud console, on the **Navigation menu** (), click **Cloud Run**.
3. Click the **newCustomer** function name.
4. To view the function's logs, click **Logs**.

Verify that the entry to log the value of the secret key is present:

secret: secret\_api\_key
   **Note:** While it is not a general practice to log the value of secrets, this step is used to confirm that the function has access to its value, and can then use the secret in its code.

Click **Check my progress** to verify the objective.
Use Secrets with Cloud Run functions.

## Congratulations!

In this lab, you set up a Firestore database, and developed an event-driven cloud function that is triggered when a new document is created in the database. You also developed a function to add a new field to a document when that document is updated.
You also created and accessed a secret from a Cloud Run function and used logs to verify the secret value.

## Next Steps / Learn More

To learn more about Cloud Run functions for Firestore and other topics, view the documentation:

- [Firestore triggers](https://cloud.google.com/functions/docs/calling/cloud-firestore)
- [Protocol Buffers](https://protobuf.dev/overview/)
- [Cloud Functions for Firebase](https://firebase.google.com/docs/functions)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 11, 2026**

**Lab Last Tested November 11, 2026**

Previous

Next

## 22. BigQuery Remote Functions (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/505/documents/621698

### [page] Integrating with cloud databases - BigQuery Remote Functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621698
ID: `01133717f5b2beba` | Provenance: `extracted_page`

# Integrating with cloud databases - BigQuery Remote Functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/documents/621698

Download document

Previous

Next

### [recovered_document] document: 621698
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621698
ID: `3e5c06a75f842fe2` | Provenance: `recovered_local_resource`

## Page 1

BigQuery Remote Functions
Course reading 
___
This is a brief document that describes how you can integrate Cloud Run functions with 
BigQuery using BigQuery Remote Functions.
What are BigQuery Remote Functions 0
Conﬁguring BigQuery Remote Functions 1
Invoking Cloud Run Functions from BigQuery 2
Related documentation 2
Conﬁdential + proprietary

## Page 2

### [recovered_document] document: 621698
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621698
ID: `920c91e8b8f62a33` | Provenance: `recovered_local_resource`

What are BigQuery Remote Functions
BigQuery is a fully managed, serverless enterprise data warehouse that helps you manage and 
analyze your data with features like machine learning, geospatial analysis, and business 
intelligence.
BigQuery's architecture lets you use SQL queries to query your data. It’s highly scalable and 
distributed, and lets you query terabytes of data in seconds and petabytes of data in minutes.
A BigQuery remote function lets you incorporate Google Standard SQL functionality with 
software outside of BigQuery by providing a direct integration with Cloud Run functions.
With BigQuery remote functions, you deploy your functions in Cloud Run functions, and then 
invoke them from Google Standard SQL queries.
To use BigQuery Remote Functions, create and deploy an HTTP function in Cloud Run functions.
In BigQuery create a connection of type CLOUD_RESOURCE, then create a remote function and 
use it in a query.
Con guring BigQuery Remote Functions
To use BigQuery Remote Functions, you ﬁrst create and conﬁgure a BigQuery connection with 
these steps:
1. Enable the BigQuery Connection API.
2. Ensure that you have the necessary IAM role permissions. (for example, 
roles/bigquery.admin)
3. Create a connection of type CLOUD_RESOURCE using the Google Cloud console, bq CLI, 
or the connection API.
4. Grant the service account that is associated with the connection, the Cloud Functions 
Invoker role on your 1st gen function, or the Cloud Run Invoker role on your 2nd gen 
function.
Here is a sample bq command that creates a connection:
$ bq mk --connection --display_name='friendly name' \ 
--connection_type=CLOUD_RESOURCE \
--project_id=my_project_id --location=US my-connection
The next step is to create a remote function in BigQuery:
Conﬁdential + proprietary
1

### [recovered_document] document: 621698
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621698
ID: `e3fbf1d9ab202df4` | Provenance: `recovered_local_resource`

## Page 3

1. Ensure that you have the required role permissions on the BigQuery dataset where you 
create the remote function, and on the BigQuery connection which is used. (for example, 
roles/bigquery.admin
)
2. Create a remote function in BigQuery with the CREATE FUNCTION statement and specify 
the BigQuery connection name and function URL endpoint.
Here is a sample BigQuery command to create a remote function:
CREATE FUNCTION my_project_id.my_dataset.function_name(x INT64, y 
INT64) RETURNS INT64 \
REMOTE WITH CONNECTION ‘my_project_id.us.my-connection’ \
OPTIONS (endpoint = 
'https://us-east1-my_gcf_project.cloudfunctions.net/function_name
')
Invoking Cloud Run Functions from BigQuery
To invoke your function from BigQuery:
● 
Ensure that you have the required role permissions on the dataset. (for example, 
roles/bigquery.dataViewer
)
, and on the connection 
(
roles/bigquery.connectionUser
) 
that is used by the remote function.
● 
Use the BigQuery remote function in a query providing any required function arguments.
The sample function shown adds the second argument to the value of the ﬁrst argument and 
returns the result for each row.
SELECT val, my_project_id.my_dataset.function_name(val, 2) FROM 
UNNEST([NULL,2,3,5,8]) AS val;
Output:
Val | f0_
---------
Null| 2
2   | 4
3   | 5
5   | 7
8   | 10
Conﬁdential + proprietary
2

## Page 4

Related documentation
For more information, view the documentation at the links provided:
Managing BigQuery connections
BigQuery Remote Functions
Conﬁdential + proprietary
3

## 23. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/505/quizzes/621699

### [page] Integrating with cloud databases - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/quizzes/621699
ID: `f8bb6de90721daeb` | Provenance: `extracted_page`

# Integrating with cloud databases - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/quizzes/621699

### Quiz

Previous

Next

## 24. Module review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621700, https://www.youtube.com/watch?v=8UDYBYB7R3c

### [page] Integrating with cloud databases - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621700
ID: `e306bea24de0b809` | Provenance: `extracted_page`

# Integrating with cloud databases - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621700

Previous

Mark as completed
Next

### [video_transcript] Video 8UDYBYB7R3c
Source: https://www.youtube.com/watch?v=8UDYBYB7R3c
Time: 0.37-54.09s | https://www.youtube.com/watch?v=8UDYBYB7R3c&t=0s
ID: `b9b7b880fde89168` | Provenance: `whisper_hq`

Let's review the topics that were discussed in this module. In this module, you learned how to connect Cloud Run functions to cloud databases. We discussed how Cloud Run functions can use environment variables and access secrets stored in Secret Manager. You also completed a lab on integrating Cloud Run functions with Firestore. In this module, you learned how to connect Cloud Run functions to memory store Google Cloud's in-memory cache service. We discussed the ways in which you can provide environment-variable key-value pairs to Cloud Run functions during deployment. We also discussed how you can use event-driven functions to integrate Firestore database events with Cloud Run functions, and how Cloud Run functions can access sensitive values stored as secrets in Google Cloud. You also completed a lab to integrate Cloud Run functions with Firestore.

## 25. Best practices for functions (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621701, https://www.youtube.com/watch?v=JKWws1dMZSg

### [page] Best practices for functions - Best practices for functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621701
ID: `8f4f28c9ff6620d1` | Provenance: `extracted_page`

# Best practices for functions - Best practices for functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621701

Previous

Mark as completed
Next

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 0.67-120.73s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=0s
ID: `4cb2cdc087942880` | Provenance: `whisper_hq`

In this module, we discuss some of the best practices that you can use when writing functions. In this module, you'll learn about some of the best practices that are used to implement functions, tips to improve performance and networking, and how to retry functions on failure. We'll discuss how to configure your functions, including configuration to scale and split traffic between Cloud Run function revisions. Finally, we'll review what was discussed in this module. Let's start by first reviewing some of the best practices when implementing functions. Write your functions to be idempotent, so that they produce the same result when called multiple times. This lets you retry a function invocation if the previous invocation partially fails for some reason. The HTTP function must always return an HTTP response, otherwise the function may continue executing until timeout, and incur charges for the entire time till then. You should not have any activities running in the background after your function invocation terminates, because the CPU is not accessible and the code will not continue to execute. A subsequent invocation that is executed in the same environment will cause the background activity to resume and interfere with the current invocation that may lead to errors and unexpected behavior. Ensure that all asynchronous operations in your function code finish before you terminate the function. When developing functions, you write to files in a temporary directory which is part of an in-memory file system. function. These files consume memory that is available to your function, and sometimes persist between invocations. To avoid eventually running out of memory and a subsequent cold

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 120.73-245.73s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=120s
ID: `fcaab5535dacb7d6` | Provenance: `whisper_hq`

start of your function, ensure that you explicitly delete any files that are created by your function code. To test your function code, you must first deploy it and wait for the deployment to complete and for log entries to become available. Developing and testing your function locally in your development environment makes the development and testing process significantly faster. To comply with data locality restrictions in geographical or network boundaries that are not accessible to your functions, you can run your functions on a platform that complies with these restrictions and is compatible with the open source abstraction layers used in Cloud Run functions. In languages that support exception handling, do not throw uncaught exceptions because they force cold starts in future function invocations. Manually exiting from functions using process exit in Node.js or using sys exit in Python may cause unexpected behavior. Instead, return implicitly or explicitly from event-driven functions and return HTTP responses from HTTP functions. You must always handle runtime errors and exceptions in your function code because exceptions that are not caught may terminate the function and result in cold starts for future invocations. Runtime exceptions that are emitted from your function are sent to error reporting. You can aggregate and view these errors in the Google Cloud console, be notified when they occur, and take steps to troubleshoot and resolve them as quickly as possible. Cloud Run functions include simple runtime logging by default. Logs written to standard out or standard error will appear automatically in the Google Cloud Console. HTTP functions should report the error and respond with an appropriate HTTP status code based on the type of error

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 245.73-367.81s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=245s
ID: `3e355c381309b98e` | Provenance: `whisper_hq`

encountered. Event-driven functions should report and return an error message when an exception occurs. You should report exceptions and errors that may occur during function execution to Google Cloud's error reporting service. Let's now review some practices to improve performance and networking for functions. A cold start creates and initializes the execution environment of a function. During a cold start, any dependencies that your function imports are loaded, adding to the function's invocation latency. You can reduce this latency and the time needed to deploy your function by not loading dependencies that your function doesn't use. The execution environment of a function's previous invocation is often recycled. If you declare a variable in global scope, its value can be reused in subsequent invocations to a function instance without having to be recomputed resulting in significant performance improvements. You can use this approach to cache objects like API client objects and network connections that may be expensive to recreate on each function invocation. Initialization of global variables always increases a function's latency during cold start invocations. If some of these global variables are not used in all of your function's code paths, you should consider initializing the variables lazily on demand. Function instances are scaled based on the number of incoming requests. By setting a minimum number of function instances to be kept ready to serve requests, you can reduce cold starts of your function and improve your application's overall performance. When accessing URLs from your functions, you should create persistent HTTP connections to those URLs. By creating persistent connections and caching them in your function's global scope,

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 368.45-499.87s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=368s
ID: `006786402b07c70b` | Provenance: `whisper_hq`

you can reduce the CPU time spent to establish a new connection with each function invocation. You can also reduce the likelihood of exhausting your connection quota. Similarly, to avoid unnecessary connections and DNS queries when communicating with Google APIs from your function, create the Google Service Client object in global scope. Use serverless VPC access connectors to send requests and receive responses to and from your VPC network using internal DNS and internal IP addresses so that traffic to internal resources is not exposed to the internet let's discuss how you can retry functions on failure automatic retry is available for event-driven functions only and is disabled by default you can enable automatic retries for a function with the retry flag using the gcloud functions deploy cli command or select the retry on failure option in google cloud console when you deploy the function. To disable retries, you must redeploy the function without the retry flag or clear the retry on failure option in Google Cloud Console. Some reasons for function failure are a bug causes the runtime to throw an exception that is not handled. A service endpoint is not reachable from the function which times out. The function code intentionally throws an unhandled exception when certain conditions occur. A Node.js function returns a rejected promise or passes a non-null value to a callback. In these situations, the function stops executing and the event is discarded. With retry enabled, the event is retried repeatedly for up to 7 days by default until the function execute successfully or the maximum retry period has elapsed. Retries are best used to handle intermittent or transient failures, such as failing to

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 499.87-620.47s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=499s
ID: `18af01699bcca082` | Provenance: `whisper_hq`

connect to a service endpoint or timing out while waiting for the connection to succeed. These kinds of failures have a high likelihood of resolution upon retrying. Because your function is retried continuously until successful execution, any bugs that cause function failure should be discovered and fixed in your code through testing before enabling retries. Ensure that your function code handles any exceptions that should not result in a function retry. When failures are persistent, prevent infinite retry loops by including an end condition in your function before the function processing code executes. One approach is to use timestamps to discard events that are older than a specified time. Let's discuss some best practices on function configuration and using IAM with functions. Following the principle of least privilege, ensure that you limit access to your functions to the minimum number of users and service accounts and allocate the minimum set of permissions required to develop and use your functions. functions. When building services that connect multiple functions, ensure that each function can only send requests to a specific subset of your other functions. For example, a login function should be able to access a user profile's function, but probably not be able to access a search function. Unless you specify a different runtime service account when deploying a function, a default service account is used for the function's identity. For production use, you should give each function a dedicated identity by assigning it a user-managed service account. User-managed service accounts let you control access by granting a minimal set of permissions using identity and access management. You can provision Cloud Run functions with different amounts of

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 620.47-733.59s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=620s
ID: `afa688336ad5916b` | Provenance: `whisper_hq`

memory and control the amount of memory a function can use. The amount of allocated memory you choose corresponds to an amount of allocated CPU for your function. To limit the amount of memory allocated to a function, use the memory flag with the gcloud functions deploy command or use the memory settings in the Google Cloud Console. For more details, see the documentation on memory limits for Cloud Run functions. To prevent your function from timing out, specify your function's timeout duration to be slightly higher than the function's execution time use the timeout flag with the gcloud functions deploy command or the timeout settings in google cloud console for more details see the documentation on function timeout by default function instances handle only one request at a time you can change this behavior for cloud run functions so that they can handle multiple concurrent requests to a single function instance. This helps to reduce overall latency by preventing cold starts as an already warmed instance can process additional requests to the function. To enable concurrency, set a concurrency value per function through the function's underlying Cloud Run service. The concurrency value represents the maximum number of concurrent requests that a single instance of the function can handle. With concurrency enabled, your function code must be safe to execute concurrently as Cloud Run functions does not provide isolation. Let's review how functions scale and how you can split traffic between revisions of your Cloud Run functions. Scaling is implemented by creating new instances of your function based on the volume of requests to your function.

### [video_transcript] Video JKWws1dMZSg
Source: https://www.youtube.com/watch?v=JKWws1dMZSg
Time: 733.59-833.31s | https://www.youtube.com/watch?v=JKWws1dMZSg&t=733s
ID: `7d16fc403cd3e730` | Provenance: `whisper_hq`

You can control the scaling behavior of your function by setting the minimum and maximum number of function instances during deployment. Functions scale independently of each other, with each function having its own scaling configuration. To avoid cold starts for your application and reduce application latency, set a minimum number of instances for your function. function. To limit requests to throughput-constrained downstream resources, for example databases, set the maximum number of instances for your function. To handle spikes in traffic, more than the specified maximum instances might be created for a short period. Also, because instances limits are set for each revision of your function independently, the specified limit might be temporarily exceeded during the period after deployment. This happens so that existing requests are processed uninterrupted by the previous instances and any new requests are handled by the new instances. Each time you deploy a Cloud Run function, a new revision of the function and the underlying Cloud Run service is automatically created. Revisions are immutable and cannot be modified once they are deployed. To change a function, you must redeploy it. By default, all traffic to a function is routed to its latest revision. You can change this behavior by setting a custom traffic configuration, enabling you to split traffic between different revisions, or roll your function back to a prior revision.

## 26. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/505/quizzes/621702

### [page] Best practices for functions - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/quizzes/621702
ID: `5fcfdd94a29930e3` | Provenance: `extracted_page`

# Best practices for functions - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/quizzes/621702

### Quiz

Previous

Next

## 27. Module review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621703, https://www.youtube.com/watch?v=5jNspsfCJLA

### [page] Best practices for functions - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621703
ID: `1797758db7dd6c77` | Provenance: `extracted_page`

# Best practices for functions - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621703

Previous

Mark as completed
Next

### [video_transcript] Video 5jNspsfCJLA
Source: https://www.youtube.com/watch?v=5jNspsfCJLA
Time: 3.44-44.94s | https://www.youtube.com/watch?v=5jNspsfCJLA&t=3s
ID: `23b4cd6ee49dfef5` | Provenance: `whisper_hq`

In this module, we discussed some of the best practices when writing functions, and how to optimize them for performance and networking. We discussed how to enable and optimize function retry, and the error conditions that trigger the retrying of functions. You learned about best practices when implementing IAM policies for your functions, and to configure functions to control the amount of memory used and avoid function timeouts. Finally, we discussed how functions are scaled, and how you can control the scaling behavior with configuration, and you learned how to split traffic between different revisions of a Cloud Run function.

## 28. Course Review (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/505/video/621704, https://www.youtube.com/watch?v=rdA8UvM2iwI

### [page] Course review - Course Review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621704
ID: `d8148e156a1ec816` | Provenance: `extracted_page`

# Course review - Course Review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621704

Previous

Mark as completed
Next

### [video_transcript] Video rdA8UvM2iwI
Source: https://www.youtube.com/watch?v=rdA8UvM2iwI
Time: 0.21-104.11s | https://www.youtube.com/watch?v=rdA8UvM2iwI&t=0s
ID: `fb7459ee85795304` | Provenance: `whisper_hq`

Congratulations on completing this course on developing applications with Cloud Run functions on Google Cloud. Let's review the topics that were discussed and the skills you gained in this course. By completing this course, you can now develop and test functions locally, and deploy them to Cloud Run functions using the Google Cloud Console or the gcloud CLI. You can use HTTP or event triggers to invoke and trigger your Cloud Run functions, based on your application requirements. You have the knowledge and skills to connect Cloud Run functions with workflows, and to project resources with serverless VPC access. You learned how to secure access to Cloud Run functions with authentication and authorization, and how to protect functions with customer-managed encryption keys. You now have the skills to provide environment variable key-value pairs to Cloud Run functions during deployment, and enable Cloud Run functions to access sensitive values stored as secrets in Google Cloud. You also learned how to use event-driven functions to integrate Firestore database events with Cloud Run functions, and how to connect Cloud Run functions to memory store Google Cloud's in-memory cache service. By completing this course, you have the knowledge to implement best practices when developing and configuring functions for optimal performance. Now that you've completed this course on developing applications with Cloud Run functions, you might consider learning about other services such as Cloud Run, Google Kubernetes Engine, and about service orchestration and choreography on Google Cloud. Some of these courses are part of a set of courses in the Cloud Developer Learning Path that you can subscribe to and expand your knowledge and skills on Google Cloud.

## 29. Course Resources (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/505/documents/621705

### [page] Course resources - Course Resources | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621705
ID: `2e484995da148daa` | Provenance: `extracted_page`

# Course resources - Course Resources | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/documents/621705

Download document

Previous

Next

### [recovered_document] document: 621705
Source: https://partner.skills.google/paths/82/course_templates/505/documents/621705
ID: `143bc9d1cec78466` | Provenance: `recovered_local_resource`

## Page 1

Developing Applications  
with Cloud Run Functions on 
Google Cloud
Course Resources
___
A PDF version of each module is available for your reference.
Module 0: Course Introduction
Module 1: Introduction to Cloud Run Functions
Module 2: Calling and Connecting Cloud Run Functions
Module 3: Securing Cloud Run Functions
Module 4: Integrating with Cloud Databases
Module 5: Best Practices for Functions
Module 6: Course Review
Conﬁdential + proprietary

