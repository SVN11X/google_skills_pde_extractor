# Overview

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `document_564947` (kind: `document`, order: 2)
- Chunks: 8 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564947

## [page] Fundamentals of Cloud Run - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `f05bc329b651b54e` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564947

Download document

Previous

Next

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `97d948941fdaebb1` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Fundamentals of
Cloud Run
01
In this module, we discuss the fundamentals of developing and running applications 
on the Cloud Run platform.

## Page 2

Proprietary + Confidential
Agenda
01 Overview
Let’s first discuss what is Cloud Run.

## Page 3

Proprietary + Confidential
What is Cloud Run?
● A managed compute platform
● Runs containers on Google’s 
infrastructure
● Build full-featured applications with other 
Google Cloud services
Cloud Run is a fully managed compute platform that lets you deploy and run 
containers directly on top of Google's infrastructure.
If you can build a container image of your application code written in any language, 
you can deploy the application on Cloud Run.
Cloud Run works well with other services on Google Cloud. You can build full-featured 
applications without spending too much time operating, configuring, and scaling your 
Cloud Run service.

## Page 4

Proprietary + Confidential
Services and jobs

Service Job
On Cloud Run, your code can either run continuously as a service or as a job. Both 
services and jobs run in the same environment and can use the same integrations 
with other services on Google Cloud.
● Cloud Run services are used to run code that responds to web requests, or 
events.
● Cloud Run jobs are used to run code that performs work (a job) and quits 
when the work is done

## Page 5

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `da6c15ab57c111b7` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Run supports HTTPS
              Cloud Run service
https:// *.run.app
https://your.domain
HTTPS
Cloud Run 
Proxy 
Client
ContainerHTTP
Web requests 
and events
Container 
instance
A Cloud Run service provides you with the infrastructure required to run a reliable 
HTTPS endpoint. Your responsibility is to make sure your code listens on a TCP port 
and handles HTTP requests.
Cloud Run supports secure HTTPS requests to your application, and:
● Provisions a valid TLS certificate, and an HTTPS endpoint to support HTTPS 
requests. The endpoint is on a unique subdomain of the *.run.app domain. If 
necessary, you can configure a custom domain for your service.
● Handles incoming requests, decrypts, and forwards them to your application.
● Supports WebSockets, HTTP/2, and gRPC.

## Page 6

Proprietary + Confidential
Cloud Run jobs
Job with one 
container instance
Time
Job with multiple 
container instances
Time
Array job
If your code performs work, and then stops (a script is a good example), you can use 
Cloud Run to run your code as a job.
You can execute a job from the command line using the gcloud CLI, schedule a 
recurring job, or run it as part of a workflow.
A job can start a single container instance or multiple container instances to run your 
application code or job script. With multiple container instances running in parallel, the 
job can complete the task faster. Jobs that run multiple identical container instances 
are known as Array jobs.
For example, you can use an Array job to process multiple image files from Cloud 
Storage at the same time with multiple container instances.

## Page 7

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `b791765d145b8fee` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Running containers
Source code
System packages
Library dependencies
Runtime
Binaries
Compiled for Linux 64-bit
Container 
image
For your service or job to be deployable to Cloud Run, you must package it in a 
container image. 
Running containers is a major advantage of Cloud Run. This means that you can 
develop your applications in any programming language and run them on Cloud Run, 
as long as they can be compiled to a 64-bit Linux binary and packaged in a container 
image.
We’ve discussed containers and container images in the Developing Containerized 
Applications on Google Cloud course.

## Page 8

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `a2f1f3bc8a0b2a10` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Benefits:
Cloud Run features and benefits
Features:
Serverless
Supports continuous delivery of code
Integrates with Google Cloud services
Pay-per-use pricing
Access resources in the VPC network
Unique HTTPS endpoint for each service
Fast request-based auto scaling
Built-in traffic management
Private and public services
 Automatic logging and error reporting
Cloud Run supports various features which include:
● Every Cloud Run service is provided with an HTTPS endpoint on a unique 
subdomain of the *.run.app domain. You can configure custom domains as 
well.
● Cloud Run is built to rapidly scale out to handle all incoming requests. A 
service can rapidly scale up to 1000 container instances. If demand 
decreases, Cloud Run removes idle containers.
● Every deployment creates a new immutable revision. You can route incoming 
traffic to the latest revision or roll back to a previous revision. To perform a 
gradual rollout, you can also split traffic between multiple revisions at the same 
time.
● A Cloud Run service can be reachable from the internet, or you can restrict 
access. We discuss access control later in this course.
● Cloud Run container instances can reach resources in the Virtual Private 
Cloud (VPC) network through the Serverless VPC Access connector.
Some benefits of using Cloud Run are:
● Cloud Run integrates with the broader ecosystem of Google Cloud, which 
enables you to build full-featured applications. You can use:
○ Data storage services such as Cloud SQL, Cloud Storage, Firestore, 
and others.
○ Cloud Logging for log ingestion and error reporting.

## Page 9

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `0e67f120aee1abcf` | Provenance: `recovered_local_resource`

○ Identity and Access Management (IAM) for service identification and 
authentication.
● Cloud Run is serverless so you don’t have to worry about infrastructure 
provisioning and management.
● Cloud Run supports continuous integration and delivery with source code 
repositories such as GitHub, Bitbucket, or Cloud Source Repositories.
● Pay-per-use pricing for services.

## Page 10

Proprietary + Confidential
Invoking Cloud Run
● Send HTTPS requests to trigger a 
Cloud Run service.
● Use gRPC to connect Cloud Run 
services with other services.
● With WebSockets
● Push messages from Pub/Sub
● Use Cloud Scheduler to run a 
Cloud Run service on a schedule.
● Use Cloud Tasks
● Trigger a Cloud Run service with 
events from Eventarc.
A Cloud Run service can be invoked in the following ways:
HTTPS: You can send HTTPS requests to trigger a Cloud Run service at a stable 
HTTPS URL. Some use cases include: 
● Custom RESTful web API
● Private microservice
● HTTP middleware or reverse proxy for your web applications
● Prepackaged web application
gRPC: You can use gRPC to connect Cloud Run services with other services—for 
example, to provide simple, high-performance communication between internal 
microservices. gRPC is a good option when you: 
● Want to communicate between internal microservices.
● Support high data loads (gRPC uses protocol buffers, which are up to 
seven times faster than REST calls).
● Need only a simple service definition and you don't want to write a full 
client library.
● Use streaming gRPCs in your gRPC server to build more responsive 
applications and APIs.
WebSockets: WebSockets applications are supported on Cloud Run with no 
additional configuration required.
Trigger from Pub/Sub: You can use Pub/Sub to push messages to the endpoint of

## Page 11

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `1d6c21d0d3f46d05` | Provenance: `recovered_local_resource`

your Cloud Run service, where the messages are then delivered to containers as 
HTTP requests. Possible use cases include:
● Transforming data after receiving an event upon a file upload to a Cloud 
Storage bucket.
● Processing your Google Cloud operations suite logs with Cloud Run by 
exporting them to Pub/Sub.
● Publishing and processing your own custom events from your Cloud Run 
services.
Running services on a schedule: You can use Cloud Scheduler to securely trigger a 
Cloud Run service on a schedule. This is similar to using cron jobs. Use cases 
include:
● Performing backups regularly.
● Performing recurrent administration tasks, such as regenerating a 
sitemap or deleting old data, content, configurations, synchronizations, or 
revisions.
● Generating bills or other documents.
Executing asynchronous tasks: You can use Cloud Tasks to securely schedule a task 
to be asynchronously processed by a Cloud Run service.
Events from Eventarc: You can trigger Cloud Run with events from various Google 
Cloud sources.
For example, you can:
● Use a Cloud Storage event (through Cloud Audit Logs) to trigger a data 
processing pipeline.
● Use a BigQuery event (through Cloud Audit Logs) to initiate downstream 
processing in Cloud Run each time a job is completed.

## Page 12

## [recovered_document] document: 564947
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `9f623bed6bde0fbb` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
Cloud Run runs and autoscales 
containers on-demand.
Your container-based application handles 
web requests.
Cloud Run handles the serving of HTTPS 
requests to your application.
Run your application on Cloud Run as a 
service or as a job.
1
2
3
4
In summary:
● Cloud Run is a managed serverless product on Google Cloud that runs and 
autoscales containers on-demand.
● You can deploy any containerized application that handles web requests.
● Cloud Run handles HTTPS requests to your application.
● Cloud Run runs your application as a service or as a job.

