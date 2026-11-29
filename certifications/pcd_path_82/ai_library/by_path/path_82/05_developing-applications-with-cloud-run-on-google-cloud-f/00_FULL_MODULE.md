# 05. Developing Applications with Cloud Run on Google Cloud: Fundamentals

- Path: `82` | Module ID: `course_templates_559`
- Submodules: 23 | Total chunks: 146

## Tabla de contenidos

- 00. Developing Applications with Cloud Run on Google Cloud: Fundamentals (`overview`, 1 chunks)
- 01. Introduction to course structure and contents. (`document`, 2 chunks)
- 02. Overview (`document`, 8 chunks)
- 03. Resource model (`document`, 5 chunks)
- 04. Container lifecycle (`document`, 10 chunks)
- 05. Autoscaling (`document`, 8 chunks)
- 06. Access control with IAM (`document`, 10 chunks)
- 07. Quiz (`quiz`, 1 chunks)
- 08. Module review (`document`, 2 chunks)
- 09. Service accounts and identity (`document`, 9 chunks)
- 10. Resource hierarchy (`document`, 4 chunks)
- 11. Principle of least privilege (`document`, 5 chunks)
- 12. Implementing Least Privilege IAM Policy Bindings in Cloud Run [APPRUN] (`lab`, 13 chunks)
- 13. Secrets and environment variables (`document`, 6 chunks)
- 14. Quiz (`quiz`, 1 chunks)
- 15. Module review (`document`, 2 chunks)
- 16. Development and testing (`document`, 11 chunks)
- 17. Managing service deployments and revisions (`document`, 13 chunks)
- 18. Integrating with Google Cloud services (`document`, 9 chunks)
- 19. Using Cloud PubSub with Cloud Run [APPRUN] (`lab`, 17 chunks)
- 20. Quiz (`quiz`, 1 chunks)
- 21. Module review (`document`, 2 chunks)
- 22. Review course topics (`document`, 6 chunks)

## 00. Developing Applications with Cloud Run on Google Cloud: Fundamentals (`overview`)
Sources: https://partner.skills.google/paths/82/course_templates/559

### [page] Developing Applications with Cloud Run on Google Cloud: Fundamentals
Source: https://partner.skills.google/paths/82/course_templates/559
ID: `b2c590753c1add23` | Provenance: `extracted_page`

# Developing Applications with Cloud Run on Google Cloud: Fundamentals

Origen: https://partner.skills.google/paths/82/course_templates/559

Course

# Developing Applications with Cloud Run on Google Cloud: Fundamentals

8 hours

Introductory

Updated 8 months ago

Start

64

This course introduces the Cloud Run serverless platform for running applications.

In this course, you learn about the fundamentals of Cloud Run, its resource model and the container lifecycle.

You learn about service identities, how to control access to services, and how to develop and test your

application locally before deploying it to Cloud Run. The course also teaches you how to integrate

with other services on Google Cloud so you can build full-featured applications.

Earn a badge today!

## 01. Introduction to course structure and contents. (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564946

### [page] Course introduction - Introduction to course structure and contents. | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564946
ID: `501b077f2123af9e` | Provenance: `extracted_page`

# Course introduction - Introduction to course structure and contents. | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564946

Download document

Previous

Next

### [recovered_document] document: 564946
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564946
ID: `0371f82b64129263` | Provenance: `recovered_local_resource`

## Page 1

Developing Applications with Cloud Run 
on Google Cloud 
Fundamentals

## Page 2

Cloud Run provides fully-managed compute to run containers, simplifying running 
containerized workloads and abstracting away infrastructure management.

## Page 3

Write code using a language of your choice,

## Page 4

package your code as a container,

## Page 5

$ gcloud run deploy 
and run gcloud run deploy to launch your application with Cloud Run.

## Page 6

Developing 
Applications with 
Cloud Run on Google 
Cloud: Fundamentals
The Developing Applications with Cloud Run on Google Cloud: Fundamentals 
course provides the foundation for developing applications with Cloud Run.

## Page 7

Application Developers
Cloud Run
This course is designed for application developers who want to develop applications 
using Cloud Run.

## Page 8

Learning Objective #01
Understand the fundamentals of 
Cloud Run that include the resource 
model, container lifecycle, and 
autoscaling.
This course covers the fundamentals of Cloud Run, including the resource model, 
container lifecycle, and autoscaling.

## Page 9

Learning Objective #02
Develop and test applications locally 
before deploying to Cloud Run.
In addition, you learn how to develop and test applications locally before deploying to 
Cloud Run,

## Page 10

Learning Objective #03
Use service identity and IAM with 
Cloud Run.
use service identity and IAM with Cloud Run,

## Page 11

Learning Objective #04
Integrate Cloud Run applications with 
Google Cloud services.
and integrate Cloud Run applications with Google Cloud services.

## Page 12

Let’s get started!

## 02. Overview (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564947

### [page] Fundamentals of Cloud Run - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564947
ID: `f05bc329b651b54e` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564947

Download document

Previous

Next

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

### [recovered_document] document: 564947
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

## 03. Resource model (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564948

### [page] Fundamentals of Cloud Run - Resource model | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `0d66112327c05e30` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Resource model | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564948

Download document

Previous

Next

### [recovered_document] document: 564948
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `df4ece1a042f762d` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Fundamentals of
Cloud Run
In this module, we discuss the fundamentals of developing and running applications 
on the Cloud Run platform.

## Page 2

Proprietary + Confidential
Agenda
01 Overview
02 Resource model
Let’s now discuss the Cloud Run resource model.

## Page 3

Proprietary + Confidential
Google Cloud Project
Cloud Run services
Region 1               
Service ARequests
Region 2               
Service B Requests
The service is the main resource of Cloud Run. Each service is located in a specific 
Google Cloud region where Cloud Run is available.
Services are a regional resource and container instances of a service can start in any 
zone in the region. For redundancy, services with high traffic and many container 
instances are spread out over multiple zones in the region. This means that if Cloud 
Run is experiencing issues in one zone, your service will continue to serve requests.
A given Google Cloud project can run many services in different regions.
Each service exposes a unique endpoint and automatically scales the underlying 
infrastructure to handle incoming requests.

## Page 4

### [recovered_document] document: 564948
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `f3b7e8d609250642` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Run revisions
Google Cloud Project
Region 1               
Service ARequests
Region 2               
Service B Requests
Revision A2
Revision A1
Revision B2
Revision B1
Each deployment of your application container image to Cloud Run creates a service 
revision. A revision consists of a specific container image, along with environment 
settings such as environment variables, memory limits, or concurrency value.
Revisions are immutable. Once a revision has been created, it cannot be modified. 
For example, when you deploy a container image to a new Cloud Run service, the 
first revision is created. If you then modify your application code and deploy a different 
container image to that same service, a second revision is created. 
Requests to your application are automatically routed as soon as possible to the 
latest healthy service revision.

## Page 5

Proprietary + Confidential
Cloud Run revisions
Google Cloud Project
Region 1               
Service ARequests
Region 2               
Service B Requests
Revision A2
Revision A1
Revision B2
Revision B1
Each service revision that receives requests is automatically scaled with the number 
of container instances needed to handle all these requests.
A container instance can receive many requests at the same time. With the 
concurrency setting, you can set the maximum number of requests that can be sent in 
parallel to a given container instance.

## Page 6

Proprietary + Confidential
Cloud Run jobs
Google Cloud Project
Region 1               
Region 2               
Job A

### [recovered_document] document: 564948
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `cc25e772b761fdc2` | Provenance: `recovered_local_resource`

Task
Job B
Task Task
Each job is located in a specific Google Cloud region. 
A job consists of one or multiple independent tasks that are executed in parallel in a 
given job execution. Each task runs one container instance.
When a job is executed, a job execution is created in which all job tasks are started. 
All tasks in a job execution must complete successfully for the job execution to be 
successful.
To handle task failures, you can set timeouts on tasks and specify the number of 
retries.

## Page 7

Proprietary + Confidential
Regions and zones
Region
Service 
revision
Zone A
Zone B
Zone C
Requests
A region is a geographic 
location where cloud 
resources are hosted.
(Iowa, North America)
A region has three or
more zones. A zone is a 
deployment area for 
cloud resources within a 
region.
Container
Container
Container
Cloud Run is a regional service that lets you choose a region where your containers 
are deployed. A region is a specific geographical location where your Google Cloud 
resources are hosted.
A region consists of three or more zones. Zones and regions are logical abstractions 
of underlying physical resources that are provided in one or more data centers. An 
example of a region is us-central1 in Iowa, North America. 
A zone is a deployment area for cloud resources within a region. Zones are 
considered to single failure domains within a region.
For high availability, Cloud Run distributes your containers over multiple zones in a 
region, making your application resilient against the failure of a zone.

## Page 8

### [recovered_document] document: 564948
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `ba234f529547d521` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
The main resource in Cloud Run is a service.
A service consists of one or more revisions. 
Service revisions are immutable.
A service revision consists of a specific container 
image, and configuration such as environment 
variables, or concurrency value.
A container instance handles requests to a 
service revision.
On Cloud Run, you can also run your code as a job 
that performs work and quits when done.
5
In summary:
● The main resource in Cloud Run is a service. Each service is located in a 
specific Google Cloud region where Cloud Run is available.
● A service consists of one or more revisions. Each deployment of your 
application container image to Cloud Run creates a service revision. Revisions 
are immutable. 
● A revision consists of a specific container image, along with environment 
settings such as environment variables, memory limits, or concurrency value.
● A container instance handles requests to a service revision.
● On Cloud Run, you can also run your code as a job. Jobs are used to run 
code that performs work and quits when the work is done.

## 04. Container lifecycle (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564949

### [page] Fundamentals of Cloud Run - Container lifecycle | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `6f8b99a206c1fd49` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Container lifecycle | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564949

Download document

Previous

Next

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `9118e3776bf36e93` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Fundamentals of
Cloud Run
In this module, we discuss the fundamentals of developing and running applications 
on the Cloud Run platform.

## Page 2

Proprietary + Confidential
Agenda
01 Overview
02 Resource model
03 Container lifecycle
Let’s discuss the lifecycle of a container on Cloud Run.

## Page 3

Proprietary + Confidential
        Cloud Run
Service
Container image
Creating a Cloud Run service
Developer
Deploy a container image
Application
Revision 1
When you deploy a container image for the first time to Cloud Run, a service, and its 
first revision is created.
You can deploy a container image from the Google Cloud console, the gcloud CLI, or 
from a YAML configuration file.
Each service has a unique and permanent HTTPS endpoint URL that does not 
change over time.
In Cloud Run, you interact primarily with a service resource to perform tasks such as 
deploying a new container image, rolling back to a previously deployed revision, and 
changing configuration settings such as environment variables and scaling.

## Page 4

Proprietary + Confidential
Handling requests to a service
HTTPS endpoint
Requests
Cloud Run starts your 
container to handle requests.
       Cloud Run
Service Revision
Container 
image
Client
Container
The service HTTPS endpoint is on a subdomain of the run.app domain.
To handle requests that are sent to the service endpoint URL, Cloud Run starts a 
container and forwards the requests to the container.

## Page 5

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `88ef7ff629bbf0e3` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container lifecycle
Serving requestsStarting
Starting Idle Shutting down Stopped
The relevant states of a container are:
● Starting
The starting state is when Cloud Run materializes the container image and 
starts your application.
● Serving requests
This is when your container is handling web requests.  
● Idle
The container is idle when it is not handling web requests.
● Shutting down
If you handle the shutdown hook, Cloud Run lets you stop your application 
gracefully.
● Stopped
The final state in the lifecycle is when the container is stopped.
 Let’s review the states, from starting to stopped and all the transitions between them. 
https://cloud.google.com/blog/topics/developers-practitioners/lifecycle-container-cloud
-run

## Page 6

Proprietary + Confidential
Container lifecycle - Starting
Serving requestsStarting
Starting Idle Shutting down Stopped
The Starting phase begins when Cloud Run pulls a container image, and ends when 
the container starts to serve requests.

## Page 7

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `3016deb21350001d` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container lifecycle - Serving requests
Serving requestsStarting
Starting
1
2
3
4
Downloads and materializes the 
container image.
Runs your application.
Waits for your application to accept 
TCP connections.
Forwards requests.
Starting a container requires four steps:
1. Cloud Run creates the container’s root file system by materializing the 
container image. 
2. Once the container file system is ready, Cloud Run runs the entrypoint 
program of the container (your application).  
3. While your application is starting, Cloud Run continuously probes port 8080 to 
check whether your application is ready. (You can change the port number if 
you need to.)
○ You can configure HTTP, TCP, and gRPC startup health check and 
liveness probes for new and existing Cloud Run services using a 
YAML file.
○ A startup probe can be used to determine when a container has started 
and is ready to accept traffic.
For more information on setting up these types of probes, view the 
documentation on container health checks.
4. Once your application starts accepting TCP connections, Cloud Run forwards 
incoming web requests to your container. Make sure that your application only 
opens the port when it’s ready to handle requests.

## Page 8

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `39d434487b09eb20` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Where does the container image come from?
          Cloud Run
Artifact registry
Internal storage Service
Deploy Start
When you deploy, Cloud Run pulls 
and copies from Artifact Registry.
Starting
Container
image
Container
image
When a container starts, 
Cloud Run pulls the container 
image from internal storage.
Cloud Run pulls container images from internal storage. 
However, there are two distinct events when Cloud Run pulls a container image. And 
there are two different sources Cloud Run can pull from. 
● The first is when you deploy a container image for the first time. 
● The second is when Cloud Run starts a new container.
When you deploy a new container image, Cloud Run pulls and copies the container 
image from Artifact Registry. Cloud Run then stores the image in its internal storage, 
and every time it starts a new container, it pulls the container image from there.
This internal storage is optimized to make sure that large container images load just 
as fast as tiny ones.
Because Cloud Run copies the container images, it also insulates your service from 
failures in Artifact Registry, or when you accidentally remove a deployed container 
image from Artifact Registry.

## Page 9

Proprietary + Confidential
Container lifecycle - Idle
Serving requestsStarting
Starting Idle Shutting down Stopped
A container is in the serving requests state as long as it handles web requests.
If a container handles no requests for 100 ms, the container transitions into the idle 
state.

## Page 10

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `e749db48aaed9a7b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container lifecycle - Idle
Idle
An idle container:
● Does not serve requests.
● Does  not incur charges.
● Has its CPU throttled to nearly zero. 
● Can be shut down at any time.
An idle container does not serve requests. An idle container does not incur costs, 
which means you’re not charged.
Idle containers on Cloud Run have these limitations: 
● Cloud Run throttles the CPU of an idle container to nearly zero, which means 
that your application will run very slowly. 
You can change this behavior so CPU is always allocated and available even 
when there are no incoming requests. Setting the CPU to be always allocated 
can be useful for running short-lived background tasks and other 
asynchronous processing tasks. If you choose the CPU always allocated 
setting, you are charged for the entire lifecycle of the container instance. For 
more information on this setting view the documentation.
● When your container’s CPU is throttled, you can’t reliably perform background 
tasks on your container. To schedule tasks on Cloud Run, you can use Cloud 
Tasks.
● Network requests to third parties are likely to fail while the container is idle.
● An idle container can be shut down at any time. You do, however, have a 
lifecycle hook you can use to shut down gracefully.

## Page 11

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `a133f0b6208f9ff9` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container lifecycle - Idle to serving requests
Serving requestsStarting
Starting Idle Shutting down Stopped
Containers can go from idle to serving requests and back again many times.
When a container handles a request after being idle, the container goes from the idle 
state to serving requests. During this state transition, Cloud Run will unthrottle the 
container’s CPU, and return full access to the container immediately. Your application, 
and users won’t notice any lag. 
To handle traffic spikes and minimize cold starts, Cloud Run may keep some 
instances idle for a maximum of 15 minutes.
The minimum instances setting ensures that Cloud Run always keeps a certain 
number of container instances ready to serve requests.

## Page 12

Proprietary + Confidential
Container lifecycle - Shutting down
Serving requestsStarting
Starting Idle Shutting down Stopped
Application handles 
the SIGTERM signal.
After 10 
seconds
If your container is idle, Cloud Run can decide to stop it. By default, a container just 
disappears when it’s shut down. 
However, you can build your application to handle a SIGTERM signal. The SIGTERM 
signal warns your application that shutdown is imminent. That gives the application 10 
seconds to clean up things before the container is removed, such as closing database 
connections or flushing buffers with data.
You can learn how to handle SIGTERMs on Cloud Run so that you can gracefully 
shut down your application.

## Page 13

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `fd7d2519cd793374` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Graceful shutdown
1
2
3
Close ﬁle descriptors or database 
connections.
Flush buffers with batched data.
Write a log entry to help with 
debugging.
Stopping gracefully allows your application time to clean up. Examples of things your 
application can do are: 
- Close open TCP connections, file descriptors, and database connections. 
Most downstream systems are slow to time out idling connections, If your 
application experiences much scaling up and down, you might hit maximum 
connection errors if you don’t close connections. 
- Flush any buffers that you have with data, such as telemetry data, or any other 
data that you batch before sending.
- Finally, it’s useful to write a log that’ll help with debugging later. 
Most programming languages provide libraries to trap termination signals like 
SIGTERM and run routines before your application terminates.
For more information on gracefully shutting down your application on Cloud Run, view 
this blog post.

## Page 14

Proprietary + Confidential
Container lifecycle - Stopped
Serving requestsStarting
Starting Idle Shutting down Stopped
Application does not handle the 
SIGTERM signal.
If your application does not handle the SIGTERM signal, Cloud Run immediately 
stops the container. In this case, the process just stops and disappears.

## Page 15

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `ae14e116060524fe` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container lifecycle - Stopped
Serving requestsStarting
Starting Idle Shutting down Stopped
Memory limit 
exceeded
No SIGTERM signal
Cloud Run never stops a container while it serves requests under normal 
circumstances. 
However, a container can stop suddenly:
● If your application exits (for instance due to an error in your application code), 
or
● If the container exceeds the memory limit. By default, the memory allocated to 
each container instance of a revision or job is 512 MiB.
If a container stops while it’s handling requests, all in-flight requests are terminated 
and fail with an error. While Cloud Run starts a replacement container, new requests 
might have to wait.
To avoid running out of memory, you can configure memory limits. By default, a 
container is allocated 512 MiB of memory on Cloud Run, but you can increase the 
allocation to 32 GiB.

## Page 16

### [recovered_document] document: 564949
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564949
ID: `df5c706f33adb1df` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
Cloud Run keeps a copy of your container image 
to start containers quickly.
The relevant states of a container on Cloud Run 
are: Starting, Serving requests, Idle, Shutting 
down, and Stopped.
Cloud Run forwards requests to your application 
when it listens on TCP connections.
To gracefully shut down your application, you 
handle the SIGTERM signal in your application 
code.
Application crashes and memory limits stop a 
container forcefully.5
In summary:
Cloud Run keeps a copy of your container image in its internal storage to start 
containers fast. This way, large container images load just as quickly as tiny container 
images. 
When your application listens on TCP connections, Cloud Run decides it is ready to 
handle web requests, and starts to forward them to the container. 
There’s no way to control when a container stops, but in order to shut down 
gracefully, your application should catch the SIGTERM signal. When it does, it gets 10 
seconds to clean up.
Finally, Cloud Run never stops a container that is handling requests, but application 
crashes and memory limits can stop a container that is serving requests.

## 05. Autoscaling (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564950

### [page] Fundamentals of Cloud Run - Autoscaling | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `912e93a6189e29ea` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Autoscaling | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564950

Download document

Previous

Next

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `5d86c8763364e180` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Overview
02 Resource model
03 Container lifecycle
04 Autoscaling
Let’s discuss how Cloud Run autoscales your containers.

## Page 2

Proprietary + Confidential
Automatic scaling with Cloud Run
Cloud Run handles 
all incoming requests, 
adding more containers 
to distribute the load.
Service Revision
[...]
Maximum 1,000
Internal 
Application 
Load Balancer
Container
Container
Container
Container
To maintain the capacity to handle incoming requests to your service, Cloud Run 
automatically increases the number of container instances of a service revision when 
necessary. This feature is known as autoscaling.
Requests to a service revision are distributed by an internal Application Load 
Balancer across the group of container instances.
● If all container instances are busy, Cloud Run adds additional instances.
● When demand decreases, Cloud Run stops sending traffic to some instances 
and shuts them down.
● A container instance can receive many requests at the same time. With the 
concurrency setting, you can set the maximum number of requests that can be 
sent in parallel to a given container instance.
In addition to the rate of incoming requests to your service, the number of container 
instances is affected by:
● The CPU utilization of existing instances when they are processing requests 
(with a target of 60% of utilization).
● The maximum concurrency setting.
● The minimum and maximum number of container instances setting.
○ The number of container instances in a Cloud Run service is limited to 
1,000 instances by default. If you need more, you can submit a request 
for a quota increase.

## Page 3

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `4fbec94e3eca4dad` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Scale to zero
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
Container here 
Container here 
Container here 
Zero requests means 
zero containers.
No requests
If there are no incoming requests to your service, even the last remaining container 
instance will be shut down. This is commonly referred to as scale to zero.
This feature is attractive for economic reasons because you don’t pay for container 
instances that are idling.
A new container instance will start on demand when a new request is sent to your 
service.
To reduce the latency of your service when there are no instances, you can configure 
Cloud Run to keep a minimum number of container instances active.

## Page 4

Proprietary + Confidential
Request queuing
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
Container here 
Container here 
Request
queue
Container Starting
The first few requests that come in after your service scaled to zero will queue while 
the first container instance starts. This is known as a ‘cold start’.
To reduce the latency of your service, you can configure Cloud Run to keep a 
minimum number of container instances idle.
These instances will be ready to process requests when they are received.

## Page 5

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `ed6e0d89a97bfa3d` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Minimum instances
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
No 
requests
Container
Container
Container
Idle
Idle
Idle
gcloud run services update my-service –-min-instances 3
Container
Active
Idle
Idle
Container
Container
To change the default ‘scale to zero’ behavior, you specify a minimum number of 
container instances to be kept warm and ready to serve requests.
With minimum instances set, Cloud Run keeps at least the number of minimum 
instances running, even if they're not serving requests (idle).
As your service receives requests, the number of active instances might increase and 
the number of idle instances decrease.
Idle instances that are kept running using the minimum instances feature incur billing 
costs.
You can set or update the minimum instances configuration for your service in the 
Google Cloud console, using the gcloud CLI, a YAML configuration file, or Terraform.

## Page 6

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `71ad71552e7afb2a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Maximum instances
Service Revision
[...]
Internal 
Application 
Load Balancer
Container
Container
Container
Backend service
Container here 
gcloud run services update my-service –-max-instances 3
If you deploy a service that scales up to many container instances, you will incur costs 
for running those containers. 
If your Cloud Run service scales up to many container instances in a short time 
period, your downstream systems might not be able to handle the additional traffic 
load. You’ll need to understand the throughput capacity of those downstream systems 
when configuring your Cloud Run service.
For example, your Cloud Run service might interact with a database that can only 
handle a certain number of concurrent open connections.
To limit the total number of container instances that can be started, for cost control 
reasons, or for better compatibility with other resources used by your service, use the 
maximum container instances setting for your service revision. Be aware that setting 
maximum instances too low affects the ability of Cloud Run to scale up to serve all 
incoming requests.
By default, Cloud Run services are configured to scale out to a maximum of 100 
instances. You can set or update the maximum instances configuration for your 
service in the Google Cloud console, using the gcloud CLI, a YAML configuration file, 
or Terraform.

## Page 7

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `3573428bf9945e76` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Maximum concurrency
gcloud run services update my-service 
–-concurrency 1
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
Service Revision
[...]
Internal 
Application 
Load Balancer
Container here 
Container
Container
Container
Container
gcloud run services update my-service 
–-concurrency 80
As previously mentioned, each service revision is automatically scaled to the number 
of container instances needed to handle all incoming requests. When more container 
instances are processing requests, more CPU and memory will be used, resulting in 
higher costs.
To give you more control, Cloud Run provides a maximum concurrent requests per 
instance setting, that specifies the maximum number of requests that can be 
processed simultaneously by a given container instance. Cloud Run automatically 
adjusts the concurrency up to the configured maximum.
By default, each Cloud Run container instance can receive up to 80 requests at the 
same time; you can increase this to a maximum of 1000.
Consider setting the maximum concurrency to 1 if:
● Each request uses most of the available container CPU or memory.
● You application code is not designed to handle multiple requests at the same 
time.
● Your application code relies on global states that cannot be shared by multiple 
requests.
If your container cannot process many requests concurrently, you should consider 
lowering the maximum concurrency setting.
The number of concurrent requests that each container instance can serve can be 
limited by the technology stack, and the use of shared resources such as variables 
and database connections. Setting a higher maximum concurrency could have an

## Page 8

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `a28ddc7569f2c40d` | Provenance: `recovered_local_resource`

effect on downstream services when there are traffic spikes to your service.
Also, as each request to your service requires some amount of additional memory, a 
high maximum concurrency setting could increase the overall memory requirement of 
your container.
You can set or update the maximum concurrency configuration for your service in the 
Google Cloud console, using the gcloud CLI, a YAML configuration file, or Terraform.
Configure your service with an optimal concurrency configuration to maintain stability 
under expected load. You can achieve this by load testing your application with tools 
that support configurable concurrency configuration.

## Page 9

### [recovered_document] document: 564950
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564950
ID: `558bf6a4bc5c4aad` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
Requests queue temporarily if there’s no 
container available to handle the request.
Use the minimum instances setting to prevent 
Cloud Run from scaling to zero container 
instances.
Manage traﬃc load to your downstream 
services with the maximum instances setting.
To lower CPU, memory usage and related 
costs, control the number of requests 
processed by a container instance with the 
concurrency setting. 
In summary:
The first few requests that come in after your service scaled to zero will queue while 
the first container instance starts.
To reduce the latency of your service when there are no instances, configure Cloud 
Run to keep a minimum number of container instances active with the minimum 
instances setting.
For cost control reasons, or for better compatibility with other resources used by your 
service, use the maximum container instances setting to limit the total number of 
container instances that can be started.
You can control CPU, memory usage, and related costs by setting the concurrency 
configuration to allow a container instance to process multiple requests at the same 
time.

## 06. Access control with IAM (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564951

### [page] Fundamentals of Cloud Run - Access control with IAM | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `f475cfe7ef7ec8c5` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Access control with IAM | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564951

Download document

Previous

Next

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `da7014df11519cf5` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Fundamentals of
Cloud Run
In this module, we discuss the fundamentals of developing and running applications 
on the Cloud Run platform.

## Page 2

Proprietary + Confidential
Agenda
01 Overview
02 Resource model
03 Container lifecycle
04 Autoscaling
05 Access control
In this topic, we discuss how you can control access to your Cloud Run services and 
jobs.

## Page 3

Proprietary + Confidential
Google Cloud uses APIs
Google Cloud APIs
Web browser Terminal
Terraform
$: gcloud CLIconsole.cloud.google.com
Client libraries
One way to look at Google Cloud is that it’s a collection of APIs that lets you create 
and manage virtual resources, like virtual machines, Cloud Run services, load 
balancers, or a Pub/Sub topic and a database table on a Cloud SQL database server. 
To manage your infrastructure, you interact with these APIs with:
● The web console from a browser.
● The gcloud CLI.
● Terraform (a third party application that lets you practice infrastructure as 
code).
● Client libraries from your application code.
The key thing to realize is that Google Cloud is a collection of APIs that let you create 
virtual resources.

## Page 4

Proprietary + Confidential
Deploying a container image is an API call
Google Cloud
Run program
gcloud CLI
$: gcloud run deploy
Cloud Run 
Management API
API call
You
https://run.googleapis.com
As an example, deploying a container image to Cloud Run is an API call.
When you run the gcloud run deploy command on your local machine using the 
gcloud CLI, an API call is made to the Cloud Run service on run.googleapis.com to 
deploy the container image.

## Page 5

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `e93f319627c067fd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
IAM authorizes API calls
        Cloud Run
API calls
Performs authorization
API calls
    IAM
You
Your 
application
Google Cloud
APIs
Identity and Access Management (IAM) is a Google Cloud service that lets you create 
and manage permissions for Google Cloud resources.
IAM verifies the identity of the caller, and checks if it has permissions to perform the 
API call. If that check fails, it rejects the call. 
It’s important to note that IAM works the same way, regardless if you’re deploying a 
new revision of a Cloud Run application (API call), or if your application code 
publishes a message to Pub/Sub using Google Cloud APIs.
In both examples, IAM performs the authorization of the API calls.

## Page 6

Proprietary + Confidential
IAM uses policies
Checks 
authorization
IAM Policy
    IAM
Cloud resource
(Pub/Sub topic)
Attached to
To check if you’re authorized to perform certain actions on Google Cloud resources, 
IAM uses policies.
For example, to publish a message to a Pub/Sub topic, IAM checks an IAM policy that 
is attached to the Pub/Sub topic. 
If that policy has a binding that allows you to publish the message, IAM lets the call 
through.

## Page 7

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `39902ad83cb9e2a8` | Provenance: `recovered_local_resource`

Proprietary + Confidential
IAM policy
Policy binding
Contains
policy bindings
IAM Policy
Policy binding
Member
Member ID
Role
Pub/Sub Publisher
A member can have 
more than one role 
with multiple policy 
bindings.
A policy binding 
grants a role to a 
member.
Permissions
pubsub.topics.publish
An IAM Policy is a list of policy bindings. A policy binding binds a member (identity) to 
a single role. 
In the example, if you have the role “Pub/Sub Publisher”, you’re allowed to send 
messages to the Pub/Sub topic that the IAM policy is attached to. 
A member can have multiple policy bindings in an IAM policy enabling that member to 
have more than one role.
A role contains a set of permissions that allows the member identity to perform 
specific actions on Google Cloud resources. In the example, the Pub/Sub Publisher 
role includes the pubsub.topics.publish permission that provides access to publish 
messages to a topic.
For more information on roles and permissions view the Cloud IAM documentation.

## Page 8

Proprietary + Confidential
IAM authorization
Authorization
Policy binding
Member
Role
Part of
IAM Policy
Pub/Sub Publisher
Member ID
Identity
Member of
Cloud resource 
(Pub/Sub Topic)
Attached to
Authorized to publish messages on
Now, let’s bring everything together.
An IAM policy is always attached to a resource. In this example, you’re authorized to 
publish messages to the topic because:
1. You’re a member of a policy binding.
2. The binding has the role Pub/Sub Publisher.
3. The binding is part of an IAM Policy, which is attached to the topic. 
Another way to say this is that the policy binding in the IAM policy grants you the 
permission to publish messages to a specific topic.

## Page 9

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `1e13854943b5c2f9` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Making a Cloud Run service public
Authorization
Policy binding
Member
Role
Part of
IAM Policy
Cloud Run Invoker
allUsers
Public 
user
Member of
Cloud resource 
(Cloud Run service)
Attached to
Unauthenticated service invocation
gcloud run services add-iam-policy-binding my-service –-member="allUsers" 
--role="roles/run.invoker"
As previously mentioned, IAM is about managing access to Google APIs to create 
and managing cloud resources. You can also use IAM for access control to invoke 
Cloud Run services, which also works well for service-to-service communication.
By default, only users or identities with the owner or editor roles on a project can 
create, update, delete, or invoke Cloud Run services and jobs.
Also, project owners and identities with the Cloud Run Admin role (roles/run.admin), 
can modify IAM policies on the project or individual Cloud Run service or job.
To make a Cloud Run service publicly accessible, you can allow unauthenticated 
invocations to the service. You do this by assigning the IAM Cloud Run Invoker role to 
the allUsers member type on the service. To configure authentication by assigning this 
role, you must have the required permission which is included in the project Owner 
and Cloud Run Admin roles.
You can also use the –allow-unauthenticated option with the gcloud run deploy 
command when you deploy your service.
You can make a service publicly accessible using the Google Cloud console, the 
gcloud CLI, a YAML configuration file, or Terraform.

## Page 10

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `b01743bec084dc43` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Controlling access to services and jobs
gcloud run services 
add-iam-policy-binding my-service 
–-member=MEMBER_TYPE –-role=role
To control access to individual Cloud Run 
services or jobs:
● Add a principal to a service or job with 
the desired role.
● Remove a principal from a role for a 
service or job.
To control access to all Cloud Run services 
or jobs in a project, use project-level IAM.
gcloud run jobs 
remove-iam-policy-binding my-job 
–-member=MEMBER_TYPE –-role=role
gcloud projects 
add-iam-policy-binding 
my-project-id –-member=MEMBER_TYPE 
–-role=role
You can add individual users or principals (identities) to a Cloud Run service or job 
with the desired roles and permissions in the Google Cloud console, or with the 
gcloud run [services | jobs] add-iam-policy-binding command.
For example, to invoke a Cloud Run service with a service account, you can grant the 
invoke permission to the member account with this gcloud CLI command:
gcloud run services add-iam-policy-binding my-service 
–-member=serviceAccount:sa_email –-role=roles/run.invoker
To remove principals from a role for a service or job, use the console or the gcloud 
run [services | jobs] remove-iam-policy-binding command.
To grant access to principals on all services and jobs in a project, you can use 
project-level IAM with the gcloud projects add-iam-policy-binding command.
For more details, refer to the Cloud Run IAM roles documentation.

## Page 11

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `c05d0007fcf6c533` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Controlling network access
Least restrictive
Public internet access allowed. Most restrictive 
All
Requests are not allowed 
directly from the internet.
Internal
Internal and Cloud 
Load Balancing
https:// *.run.app
https://your.domain
       Cloud Run    
service
Internal 
HTTP(S) 
Load 
Balancer
VPC SC
VPC
       Cloud Run    
service
External 
HTTP(S) 
Load 
Balancer
       Cloud Run    
service
In addition to the IAM authentication methods discussed previously, network ingress 
settings is another way to manage access to a service. 
These methods are independent of each other, but for a layered approach to 
managing access, you can use both.
To control network access to your service, Cloud Run provides three ingress settings 
at the service level:
● All - This is the least restrictive default setting, that allows all requests 
including those sent directly from the internet to the default run.app URL or 
custom domain of your service.
● Internal - This is the most restrictive setting, that only allows requests from:
○ Internal HTTP(S) load balancer
○ Resources that are allowed by any VPC Service Controls perimeter 
that contains your Cloud Run service.
VPC Service Controls is a Google Cloud feature that lets you set up a 
secure perimeter to guard against data exfiltration. Both the default 
run.app URL and custom domains are subject to VPC Service 
Controls.
○ VPC networks in the same project or VPC Service Controls perimeter 
as your Cloud Run service.
○ Google Cloud services: Cloud Tasks, Eventarc, Pub/Sub, and 
Workflows if they are in the same project or VPC SC perimeter as your

## Page 12

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `b05a16b635542553` | Provenance: `recovered_local_resource`

○ Cloud Run service. Requests from these sources stay within the 
Google network, even if they access your service at the run.app URL. 
               Requests from other sources, including the internet, cannot reach your 
service at the run.app URL or custom domains.
● Internal and Cloud Load Balancing - allows requests from:
○ Resources that are allowed by the more restrictive Internal setting.
○ External HTTP(S) load balancer, but not directly from the internet.
For more details on using VPC service controls with Cloud Run, view the 
documentation.

## Page 13

Proprietary + Confidential
Connecting to a VPC network
Cloud Run 
service/job
VPC
A VPC network is a virtualized physical network that is 
implemented in Google’s production network.
Use Serverless VPC Access to:
● Connect a Cloud Run service or job to a VPC network.
● Send requests and receive responses to and from the 
VPC network using internal DNS and internal IP 
addresses.
● Prevent requests and responses to and from internal 
resources from going over the internet.
A Virtual Private Cloud (VPC) network is a virtual version of a physical network, 
implemented inside Google's production network.
It’s a global resource that consists of a list of regional virtual subnetworks (subnets) in 
data centers, all connected by a global wide area network.
To connect a Cloud Run service or job directly to your VPC network to access VM 
instances, Memorystore instances, and other resources with an internal IP address, 
use Serverless VPC Access.
With Serverless VPC Access, you can send requests and receive responses to and 
from your VPC network using internal DNS and internal IP addresses, so that traffic is 
not exposed to the internet.

## Page 14

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `23b4b6bb9ffcd9fb` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Configuring Serverless VPC Access
Cloud Run 
service/job
VPC
To configure Serverless VPC Access:
1. Enable the Serverless VPC Access API.
2. Create a Serverless VPC Access connector in your 
Google Cloud project.
3. Attach the connector to a VPC network and region.
4. Configure your Cloud Run service or job to use the 
connector.
Serverless VPC Access 
connector
gcloud run deploy my-service --image \ 
my-image --vpc-connector my-connector 
gcloud CLI
A Serverless VPC Access connector is a resource that handles traffic between your 
Cloud Run service or job and your VPC network.
The region that is configured for the connector must match the region where your 
service or job is deployed.
Configure the connector with an unused /28 subnet or non-overlapping /28 CIDR 
range. The subnet or CIDR range must be used exclusively by the connector and no 
other resources.
You can create a connector in the Google Cloud console, with the Google Cloud CLI, 
or with Terraform.
After you have created a Serverless VPC Access connector, you must configure your 
Cloud Run service or job to use the connector. You can do this in the Google Cloud 
console, with the Google Cloud CLI, YAML file, or Terraform, when you create the 
service or deploy a new revision. Similarly, you must configure your Cloud Run job to 
use the connector when the job is created. For an internal Cloud Run service, you 
should set all egress from the service to use the VPC connector.
You can also restrict your connector’s access to the resources in your VPC network 
with firewall rules. 
For more details, view the documentation on connecting to a VPC network.

## Page 15

### [recovered_document] document: 564951
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564951
ID: `015c50e5bd6e8e49` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
IAM lets you create and manage roles and 
permissions to Google Cloud resources.
To authorize API calls, IAM uses policies that 
are attached to resources.
To control access to individual Cloud Run 
services, add principals with desired roles.
Conﬁgure ingress network settings to make a 
Cloud Run service public or internal.
Use Serverless VPC Access to connect Cloud 
Run services to internal resources.
5
In summary:
Identity and Access Management (IAM) is a Google Cloud service that lets you create 
and manage permissions for Google Cloud resources. 
To authorize calls made to Google Cloud APIs, IAM uses policies that are attached to 
resources.
To control access, you can add individual users or principals (identities) to a Cloud 
Run service or job with the desired roles and permissions.
To control network access to your service, configure Cloud Run ingress settings at the 
service level.
To connect a Cloud Run service or job directly to your VPC network to access VM 
instances, Memorystore instances, and other resources with an internal IP address, 
use Serverless VPC Access.

## 07. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/559/quizzes/564952

### [page] Fundamentals of Cloud Run - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/quizzes/564952
ID: `248f9d3e676cf153` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/quizzes/564952

### Quiz

Previous

Next

## 08. Module review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564953

### [page] Fundamentals of Cloud Run - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564953
ID: `005189e90de60bac` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564953

Download document

Previous

Next

### [recovered_document] document: 564953
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564953
ID: `a0a52cbb6fec8254` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Review:
Fundamentals of
Cloud Run
Let’s review the topics that were discussed in this module.

## Page 2

Proprietary + Confidential
In this module, you learned about:
Cloud Run overview
Resource model
Container lifecycle
Autoscaling
Access control
01
02
03
04
05
We started this module by first introducing Cloud Run and provided an overview of 
how to use Cloud Run with services and jobs. We also discussed some of the 
features and benefits of using Cloud Run for your application workloads.
We then discussed the resource model that is used in Cloud Run for services and 
jobs. A service consists of service revisions, where each revision is scaled with 
multiple container instances to process requests that are sent to the service. A job 
consists of one or multiple independent tasks that are executed in parallel in a given 
job execution. Each task runs one container instance.
The various phases in the lifecycle of a container were discussed, followed by Cloud 
Run autoscaling. The module also discussed how to prevent scale to zero instances 
with minimum instance configuration, and discussed how to set configuration for 
maximum instances and maximum concurrency.
Finally, we discussed how to control access to your Cloud Run service or job with 
IAM, and with network ingress settings, and how to access internal resources with 
Serverless VPC Access.

## 09. Service accounts and identity (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564954

### [page] Service identity and authentication - Service accounts and identity | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `ba49bf4899b410bf` | Provenance: `extracted_page`

# Service identity and authentication - Service accounts and identity | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564954

Download document

Previous

Next

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `0d2a4a941a382998` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
02
Service identity and 
authentication
In this module, we discuss the fundamentals of service identity, and how you can 
invoke other Google Cloud services from your Cloud Run service.

## Page 2

Proprietary + Confidential
Agenda
01 Service account and identity
In a previous module, you learned that Google Cloud is a collection of APIs that let 
you create virtual resources. 
You invoke these APIs from your Cloud Run application code with client libraries.
In this topic, we examine how Cloud Run services use service accounts to invoke 
Google Cloud APIs.

## Page 3

Proprietary + Confidential
Example Google Cloud APIs
Google Cloud APIs 
and an example operation
Cloud Build 
Submit a build
Cloud Run
Create a service
Compute Engine
Start a VM
Artifact Registry 
Push a container 
image
Cloud SQL
Create an instance
Cloud Storage
Create a bucket
Here are some examples of Google Cloud products with an example API call.
To interact with these service APIs, you can use the gcloud CLI, the web console, a 
client library, or use any other process that calls the API, like Terraform.

## Page 4

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `08b4918cd88ffad7` | Provenance: `recovered_local_resource`

Proprietary + Confidential
An example API call from an application
Your application Google Cloud
Publish 
message Client library
from google.cloud import pubsub_v1
publisher = pubsub_v1.PublisherClient()
publisher.publish(topic_path, data)
Pub/Sub 
API
API call
Your code
Client libraries are available for: Go, 
Java, Node.js, Python, Ruby, PHP, C#, 
C++
https://pubsub.googleapis.com
Here’s another example API call from an application using a client library. 
Pub/Sub is a message broker service on Google Cloud that you can use to send 
messages between services asynchronously. 
To publish a message to Pub/Sub from a Python application, you would use the 
pubsub client library as shown in the sample code. The client library handles the API 
call to pubsub.googleapis.com. 
For most Google Cloud services, there are client libraries available for Go, Java, 
Node.js, Python, Ruby, PHP, C# and C++ programming languages.
https://cloud.google.com/apis/docs/cloud-client-libraries

## Page 5

Proprietary + Confidential
Publishing a message requires authorization
Your application
Code +
Client library
API call
Google Cloud
Pub/Sub 
API
https://pubsub.googleapis.com
Publish message
    IAM
Reject (if not authorized)
Pub/Sub Topic
attached to
Check IAM 
policy
In this example, the application code uses the pubsub client library to send an API call 
to pubsub.googleapis.com. IAM will inspect the request and identify your application 
by the credentials in the API request. 
Now that IAM has the identity, it will need to figure out what operations are allowed for 
the identity to perform on the Pub/Sub topic. 
IAM does this by checking policy bindings in an IAM policy that you attach to the 
Pub/Sub topic.

## Page 6

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `67f7163c9613a41c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Policy binding
Human
Machine
All users
Policy binding
Member
Member ID
Role
Role title
Google Account Group or domain
Service account
(anonymous)
A policy binding binds one or more members (identities) to a single role. A role 
contains a set of permissions that allows the member identity to perform specific 
actions on Google Cloud resources. For example, the Pub/Sub Publisher role 
includes the pubsub.topics.publish permission that provides access to publish 
messages to a topic.
IAM supports the following types of identities:
● Human identities: Your Google account is a human identity which you use to 
sign in to Google Cloud. Your Google Account can also be part of a group or a 
domain.
● Service account: Used by machines or applications. Examples of machines 
with a service identity are a virtual machine, a Cloud Run service, a Cloud Run 
function, or other services.
● All users: A special identifier to allow everyone or allow public access to a 
service on Google Cloud.
A member can be attached to multiple policy bindings in an IAM policy enabling that 
member to have more than one role.

## Page 7

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `62ae9b6adbd879dd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service account
● A service account is a special type 
of identity that is meant to be 
used by machines.
● A service account does not have a 
password and can’t sign in using a 
browser.
Service account
Just like your Google Account is your identity from the point of view of IAM, a Cloud 
Run service also has its own identity, called a service account.
A service account is a special type of account used by machines, applications, or 
services. It’s identified by its email address, which is unique to the account.
Service accounts differ from user accounts in a few key ways:
● Service accounts do not have passwords, and cannot sign in by using 
browsers or cookies.
● You can let other users or service accounts act on behalf of a service account.
● Service accounts are not members of your Google Workspace domain, unlike 
user accounts, although you can add them to groups.

## Page 8

Proprietary + Confidential
Service account usage
Virtual machine Service Build
Compute Engine Cloud Run Cloud Build
Cloud resources with a service identity
Service accounts are meant to be used by machines. 
If you run code somewhere, for example on a virtual machine, in a Cloud Run service, 
or as part of a build in Cloud Build, you have access to a built-in service account.
If you use one of the client libraries to connect to Google Cloud APIs, the libraries will 
automatically use this built-in service account for authentication.
You can always replace the service account with your own user-managed service 
account, which is recommended.

## Page 9

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `b4ca1ba541c5c526` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service accounts in Cloud Run
              Cloud Run service
● Every Cloud Run service or job is linked to a 
service account, known as the service 
identity.
● Use a per-service account for each service.
● Grant minimal, selective permissions to 
each service account.
Every Cloud Run service or job is linked to a service account, that is also known as 
the “service identity.” 
By default, Cloud Run services or jobs run as the default Compute Engine service 
account with the Editor role.
It’s recommended to use a user-managed service account with the most minimal set 
of permissions required for the service to perform its functions.
A best practice is to use a service account for each service identity, and grant 
selective permissions to the account.

## Page 10

Proprietary + Confidential
Cloud Run service
Service identity on Cloud Run
Container
Application
code API call
Google Cloud
Pub/Sub 
API
https://pubsub.googleapis.com
Publish message
    IAM
Pub/Sub Topic
attached to
Check IAM 
policyClient library
Service 
account
Authenticate with
Call
Access  token
In practice, a container with your application runs as part of a Cloud Run service. 
If you use a client library in your application code to publish a message to a Pub/Sub 
topic, the library automatically acquires appropriate tokens to authenticate your code's 
requests using the service's runtime service account. When accessing most Google 
APIs, OAuth 2.0 access tokens are used.
The access token is used to call the Pub/Sub API. 
IAM verifies the access token, and uses the identity in the access token to check if 
there is a policy binding with the required roles to publish a message to the attached 
Pub/Sub topic.

## Page 11

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `25b40ba25e8cd501` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
An IAM policy contains a list of policy 
bindings that bind members to a role.
A service account is a type of member 
identity that is used by machines, 
applications, or services.
Every Cloud Run service or job is linked 
to a service account.
Use a user-managed service account for 
each Cloud Run service with a minimum 
set of permissions.
1
2
3
4
In summary:
● An IAM policy contains a list of policy bindings that bind members to a role. To 
authorize API and service calls, IAM reads the IAM policy that is attached to a 
resource.
● A service account is a type of member identity that is used by machines, 
applications, or services.
● Every Cloud Run service or job is linked to a service account.
● Use a user-managed service account for each Cloud Run service with a 
minimum set of permissions.

## Page 12

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `60895d635b65577a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service to service communication
Calling service
Code +
client library API call
Receiving service
https://svc.url
    IAM
Reject (if not authorized)
attached to
Check IAM 
policy
Code +
client library
If your application architecture uses multiple Cloud Run services, these services likely 
need to communicate with each other. This communication could be either 
asynchronous or synchronous. Many of these services may be private and therefore 
require credentials for access.
For asynchronous communication, you can use various Google Cloud services such 
as Cloud Tasks, Pub/Sub, Cloud Scheduler, or Eventarc.
For synchronous communication, your service calls another service’s endpoint URL 
directly over HTTP. In this case, it’s a best practice to use IAM and an individual 
service identity for the calling service. The service account is granted the minimum set 
of permissions required.
To set up a service account, you configure the receiving service to accept requests 
from the calling service by making the calling service's service account a principal on 
the receiving service. Then you grant that service account the Cloud Run Invoker 
(roles/run.invoker) role. 
You can do this in the Google Cloud console, with the gcloud CLI, or with Terraform. 
Here’s the gcloud CLI command:
gcloud run services add-iam-policy-binding RECEIVING_SERVICE

## Page 13

--member='serviceAccount:CALLING_SERVICE_IDENTITY' --role='roles/run.invoker'

## Page 14

### [recovered_document] document: 564954
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `31553f7d345d54a5` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service to service communication
Calling service
Container
Application
code API call
Receiving service
https://svc.url
    IAM
Client library
attached to
Check IAM 
policyClient library
Service 
account
Authenticate with
Call
ID token
Application
code
ID token
The request made by the calling service must present proof of this identity in the form 
of a Google-signed Open ID Connect token.
OpenID Connect is an identity protocol based on OAuth 2.0 that enables identity 
verification of a client based on the authentication performed by an authorization 
server. It’s also used to obtain basic profile information about the client.
One way to acquire this ID token is to use the Google authentication client libraries in 
your calling service’s application code.
In the receiving service, your application code can use Google’s authentication 
libraries to parse the request, and extract and verify information from the ID token.

## 10. Resource hierarchy (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564955

### [page] Service identity and authentication - Resource hierarchy | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564955
ID: `296fbe2ad113b30a` | Provenance: `extracted_page`

# Service identity and authentication - Resource hierarchy | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564955

Download document

Previous

Next

### [recovered_document] document: 564955
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564955
ID: `9221228b519514a3` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Service Identity and 
Authentication
In this module, we discuss the fundamentals of service identity, and how you can 
invoke other Google Cloud services from your Cloud Run service.

## Page 2

Proprietary + Confidential
Agenda
01 Service account and identity
02 Resource hierarchy
Next, let’s look at how you can use Google Cloud resource hierarchy to simplify 
permissions.

## Page 3

Proprietary + Confidential
Resource hierarchy
Organization
Folder
Cloud Run ServiceCloud Tasks queue Compute Engine virtual machine
Project
Google Cloud resources are organized hierarchically. A Google Cloud project is your 
primary means to organize resources, where every resource needs to be in a project. 
A cloud resource can be, for example, a Cloud Tasks Queue, a Cloud Run service, or 
a Compute Engine virtual machine. 
The organization resource is the root node of the resource hierarchy. It provides 
central visibility and control over every other resource that belongs to the 
organization.
An additional and optional grouping mechanism under the organization node is the 
folder. Folders can be mapped to departments, teams, or business units within an 
organization.
The project is the base-level entity for organizing resources. It’s required to create 
resources, use Cloud APIs and services, manage permissions, and enable billing 
among other things. You can organize projects into folders. 
Each resource has exactly one parent (except for the top organization node which 
has none).

## Page 4

### [recovered_document] document: 564955
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564955
ID: `9533da94a6e5553a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Resource permissions
Google Cloud 
project
        Pub/Sub topic A
IAM Policy
IAM Policy
        Pub/Sub topic B
Child resources
IAM Policy
Every resource in the hierarchy has an IAM Policy, and you can grant permissions on 
it using policy bindings. 
A policy binding binds an identity to a role and grants permissions to that identity on 
that resource. 
If you think back to the example of publishing a message to a Pub/Sub topic - what 
was the role you needed? “Pub/Sub Publisher”.

## Page 5

Proprietary + Confidential
Policy binding inheritance
Google Cloud 
project
        Pub/Sub topic
IAM Policy
IAM Policy
        Pub/Sub topic
Child resources
IAM Policy
Policy binding
Add here
Policy binding inherited
How useful would it be to add that policy binding to a project, instead of to an 
individual Pub/Sub topic? 
It turns out that that is very useful, because if you add a policy binding to a higher 
level resource, it’s inherited by lower level resources. 
In this example, the lower level resources such as the Pub/Sub topics inherit policy 
bindings from their parent resource, the Google Cloud project.
This is useful when you need to grant permission to publish messages on all topics in 
a project, as opposed to just to a single topic.

## Page 6

### [recovered_document] document: 564955
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564955
ID: `1725ef443f62e483` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Effective IAM policy
Policy
bindings
IAM Policy
Attached to
Google Cloud 
project
Policy
bindings
IAM Policy
Attached to
Child resources
        Pub/Sub topic
Policy bindings
Policy bindings
Policy binding 
inheritance
Effective IAM policy
+
Here’s another way to look at policy binding inheritance. 
When IAM evaluates access to a resource, it evaluates policy bindings from the 
parent resource (and their parent) as well. The effective IAM policy on the resource 
includes those bindings that are granted to a parent which you cannot take away.

## Page 7

Proprietary + Confidential
Remember
1
2
3
4
Google Cloud resources are organized into 
a hierarchy.
The project is the base-level entity for 
organizing resources.
Resources inherit policy bindings from all 
their ancestors.
Permissions granted at a higher level in the 
hierarchy can’t be taken away at a lower 
level.
In summary:
● Google Cloud resources are organized into a hierarchy, with the project as the 
base-level entity for organizing resources.
● Resources inherit policy bindings from their parent and all their ancestors.
● Permissions granted at a higher level in the hierarchy can’t be taken away at a 
lower level.

## 11. Principle of least privilege (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564956

### [page] Service identity and authentication - Principle of least privilege | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `8b1e45ec33fbc2ab` | Provenance: `extracted_page`

# Service identity and authentication - Principle of least privilege | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564956

Download document

Previous

Next

### [recovered_document] document: 564956
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `d3b55298148fc254` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Service Identity and 
Authentication
In this module, we discuss the fundamentals of service identity, and how you can 
invoke other Google Cloud services from your Cloud Run service.

## Page 2

Proprietary + Confidential
Agenda
01 Service account and identity
02 Resource hierarchy
03 Principle of least privilege
As we continue the discussion on roles and permissions in Google Cloud, let’s talk 
about the principle of least privilege.

## Page 3

Proprietary + Confidential
Types of IAM roles
Basic
Owner
Editor
Viewer
Very powerful roles with 
permissions that span all 
services.
Examples:
Cloud Run Admin
Pub/Sub Publisher
Cloud Tasks Enqueuer
Granular roles to use a 
specific service.
Build your own role from 
a list of permissions for 
your use case.
Predefined Custom
There are three types of roles in IAM:
Basic roles include the Owner, Editor, and Viewer roles. These roles include many 
permissions across all Google Cloud services. Do not grant these roles by default in 
production environments. Instead, grant the most limited predefined or custom roles 
that meet your needs.
Predefined roles, which provide granular access to a specific resource, and are 
managed by Google Cloud.
Custom roles, which provide granular access according to a user-specified list of 
permissions.

## Page 4

### [recovered_document] document: 564956
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `835e2effe794fed8` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Default service account in Cloud Run
Create, change, and 
delete resources
Google Cloud resources
Cloud Run service
Your code
Google Cloud 
project
Cloud SQL 
instance
Cloud Run 
service
Cloud Storage 
bucket
Default service 
account
Role: Editor
As previously mentioned, if you deploy a Cloud Run service and do not specify a 
service account, a default service account is used.
The default service account used is the Compute Engine service account which has 
the broad Editor role on the project.
Because of policy binding inheritance, the default service account has read and write 
permissions on most resources in your project.
While convenient, it’s an inherent security risk as resources can be created, modified, 
or deleted with this service account.

## Page 5

Proprietary + Confidential
Use the principle of least privilege
1
2
3
Create a new service account for a 
Cloud Run service.
Configure the service account as the 
Cloud Run service’s identity.
Add policy bindings for the identity 
with predefined or custom roles to 
resources that your service needs to 
access.
To mitigate this security risk, you should:
1. Create a new service account for a Cloud Run service.
2. Configure the service account as the Cloud Run service’s identity.
3. Add policy bindings for this identity with predefined or custom roles on 
resources that your service needs to access.

## Page 6

### [recovered_document] document: 564956
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `fd50a42153ab112b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Create a new service account
Identity
New service 
account
Cloud Run 
Service
Container 
image
Deploy
The first step is to create a new user-managed service account for a Cloud Run 
service, and set it as the service identity of the service.
You can create a service account in the Google Cloud console or with the gcloud CLI.
You can set the service account for a Cloud Run service when you create or update a 
service, and when you deploy a new service revision. This can be done in the Google 
Cloud console, the gcloud CLI, a YAML file, or with Terraform.

## Page 7

Proprietary + Confidential
Add policy bindings with predefined roles
Authorized to
publish messages
Policy 
Binding
Pub/Sub 
Publisher
Identity
Member Part of
Role
Cloud Run 
Service
my-service-
account
Pub/Sub topic
my-topic
IAM Policy
gcloud pubsub topics add-iam-policy-binding my-topic \ 
–-member="my-service-account-email" –-role="roles/pubsub.publisher"
By default, this service account does not have any permissions. You’ve just created it, 
and it doesn’t appear in any policy binding. 
If you call any Google Cloud API from code that runs as part of the Cloud Run 
service, the call will be rejected by IAM. 
To grant the service account permissions, you add a policy binding with the 
appropriate role for the service account member, to the IAM policy that is attached to 
the required resource.
For example, to enable your Cloud Run service to publish a message to a Pub/Sub 
topic, add a policy binding with the role Pub/Sub Publisher to the IAM policy that’s 
attached to the topic.

## Page 8

### [recovered_document] document: 564956
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `4d8181c9e0c3fe08` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
A Cloud Run service has access to a default 
service account.
Google client libraries use the default service 
account to call Google Cloud APIs.
The default service account has the Editor basic 
role, which has broad permissions across all 
services.
In production environments, you must replace 
the default service account with a user-managed 
per-service account with predefined roles.
In summary:
● A Cloud Run service has access to a default service account.
● Google client libraries use the default service account to call Google Cloud 
APIs.
● The default service account has the Editor basic role, which has broad 
permissions across all services.
● In production environments, you must replace the default service account with 
a user-managed per-service account with predefined roles.

## 12. Implementing Least Privilege IAM Policy Bindings in Cloud Run [APPRUN] (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/559/labs/564957

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `4b8615c8ec652a86` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/559/labs/564957

#### Checkpoints

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

The principle of least privilege states that a resource should only have access to the exact set of resources it needs in order to function. For example, if a service is performing an automated database backup, the service should be restricted to read-only permissions on exactly one database. Similarly, if a service is only responsible for encrypting data, it should not have permissions for decrypting data.

In Cloud Run, if a service is deployed without specifying a service account, a default service account is used. The default service account used is the Compute Engine service account which has the broad Editor role on the project. Because of policy binding inheritance, this service account has read and write permissions on most resources in your project. While convenient, it's an inherent security risk as resources can be created, modified, or deleted with this service account.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `8105d9fe0068ec81` | Provenance: `extracted_page`

To mitigate this risk and implement the principle of least privilege, you should create a service account that serves as the service's identity, and grant the minimum set of permissions to the account that are required for the service's functionality.

### Objectives

In this lab, you learn to:

- Configure your environment and enable the Cloud Run API.
- Create and deploy a public Cloud Run service.
- Test the service with unauthenticated requests.
- Create a service account with minimum permissions.
- Use the gcloud CLI to authenticate with the service account, and invoke a Cloud Run service.
- Implement least privilege by granting the minimum set of permissions required to invoke a service on Cloud Run.

### Prerequisites

These labs are based on intermediate knowledge of Google Cloud. While the steps required are covered in the content, it would be helpful to have familiarity with any of the following products:

- IAM
- Cloud Run

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `dbb855f56d3995d3` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `af4454525ae50cc7` | Provenance: `extracted_page`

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

## Task 1. Configure the environment

Set up environment variables in Cloud Shell to make the provisioning process more flexible.

1. Enable Cloud Run API:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `a90d765887afb86d` | Provenance: `extracted_page`

gcloud services enable run.googleapis.com
2. Create a LOCATION environment variable:

LOCATION={{{project\_0.default\_region|REGION}}}
3. Set the default Cloud Run region:

gcloud config set run/region $LOCATION

## Task 2. Create and deploy a public service

### Requirements

Quickway parking has a Cloud Run billing service that they would like to be made more secure. In this task, you:

- Deploy the *billing service* from an image.
- Test the service by invoking it without any authentication.

### Deploying with Cloud Run

The Quickway development team already has an image of the billing application available on Google Cloud.

1. Deploy the billing application image to Cloud Run:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --allow-unauthenticated
2. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
3. Invoke the service without any authorization:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'
   The service does not generate any output when invoked.
4. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
5. Click the link to the *billing-service*.
6. To view the service logs, click **Logs**.
7. Add the log filter `minBalance` to view the minimum balance received in the request made to the service.
8. From the left-hand menu, navigate to **Services** to go to the service details page.
9. Select the *billing-service* by checking the box to the left of the green check mark.
10. Click **Permissions**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `e9c5e2c43dc4c5cc` | Provenance: `extracted_page`

The Security team has spotted something in the security settings. Can you see what part of the above configuration has them so concerned?

Take a closer look at the authentication applied. Currently **anyone on the internet** can call the billing service. This is indicated by the *allUsers* identity that has the *Cloud Run Invoker* role.

When the Billing service was originally deployed, it used the `--allow-unauthenticated` permission, which means that the service is publicly accessible, and can be invoked without any authentication.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--allow-unauthenticated` | Make the service publicly accessible (Unauthenticated users can access it). |
    | Invoking Principal | allUsers | Allow the service to be invoked/triggered by anyone. |

By removing the `--allow-unauthenticated` permission you can use the Cloud Run default permissions to secure the service, or you can explicitly specify the `no-allow-unauthenticated` permission.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--no-allow-unauthenticated` | Secure the service with authentication (Only authenticated users can access it). |
    | Invoking Principal | none | Do not allow the service to be invoked/triggered by anyone. |

**Note:** Remember, with Google Cloud, always try to use least privilege permissions in your solution.

By making these changes, the Security team will be a lot happier with the overall design.

Click **Check my progress** to verify your performed task.

Deploy a public Cloud Run Service

## Task 3. Authenticating service requests

The team updates the application design to show how the changes will work:

The main changes are:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `8b89e33d7740f80d` | Provenance: `extracted_page`

- Remove unauthenticated public access to the *billing service*.
- Create a new service account with appropriate permissions to invoke the *billing service*.

### Update the service to require authentication

Now that you understand more about the permissions used with Cloud Run, correct the authentication permissions applied to the Billing service:

1. Delete the existing deployed service:

gcloud run services delete billing-service
2. If prompted, type **Y**, and then press **Enter**.
3. Redeploy the *billing service* with the `--no-allow-authenticated` permission:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated

Redeploying the service means it no longer allows unauthenticated access at its service URL. In addition, the access permission to invoke the service has been removed.
4. Wait a few seconds, and then invoke the *billing service* again as before:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'

As expected, the output is a permissions error since the service now requires authentication.

### Grant permissions to the Billing Initiator service account

To invoke the *billing service* you will need an identity or service account with appropriate permissions, and bind that identity to the service.

**Note:** To enforce least-privilege IAM, the `Billing Initiator` (`billing-initiator`) service account has been pre-created in your project.

This can be done in the Google Cloud console, or with the gcloud command line interface. In this lab, you use the Google Cloud console to locate the pre-created service account and set up the new policy binding for the *billing service*.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `3a49f187b77a7711` | Provenance: `extracted_page`

1. In the Google Cloud console **Navigation menu** (), select **IAM & Admin > Service Accounts**.

You will see the pre-created `Billing Initiator` service account listed. Copy its email address (`billing-initiator@<PROJECT_ID>.iam.gserviceaccount.com`).
2. In the left-hand menu, select **IAM**.
3. Click **Grant Access**.
4. In the **New principals** field, paste the `Billing Initiator` service account email address.
5. To give the *Billing Initiator* service account permissions to invoke the *billing service*, select the **Select a role** drop-down, scroll the left side to `Cloud Run`, and then select the role `Cloud Run Invoker`.
6. Click **Save**.

The service account **Billing Initiator** now has the authorization to invoke a Cloud Run service, using an IAM policy binding on your project.

Click **Check my progress** to verify your performed task.

Create a service account

## Task 4. Invoke the service with authentication

Now that you have a service account with the appropriate permission, you can use it to invoke your Cloud Run service.

### Authenticate with gcloud

The first step is to set the service account in gcloud so it can be used to authenticate with the service.

1. In the Cloud Shell terminal menu, open a new shell in a separate tab by clicking **Add** ().

Execute the remaining commands of this task in this Cloud Shell window.
2. Get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. In this Cloud Shell terminal, assign the URL of the *billing service* to an environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `d819435495fcd316` | Provenance: `extracted_page`

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
4. To authenticate gcloud using the service account, generate a key file:

gcloud iam service-accounts keys create key.json --iam-account=${BILLING\_INITIATOR\_EMAIL}
5. Authorize access to Cloud Run with a service account:

gcloud auth activate-service-account --key-file=key.json

### Invoke the service

1. Invoke the Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 500}'
2. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
3. Click the link to the *billing-service*.
4. To view the service logs, click **Logs**.
5. Add the log filter `minBalance` to view the updated minimum balance received in the request made to the service.

Click **Check my progress** to verify your performed task.

Invoke a Cloud Run service with authentication

## Task 5. Implement least privilege

You've used a service account with the appropriate permissions to invoke a Cloud Run service that was previously accessible by anyone. But, have you used the absolute minimum privileges needed to call this specific service?

To determine if this is true, deploy a second billing service which we will assume should be accessible only by other internal private services, such as Cloud Scheduler.

Here's a diagram of this requirement:

### Deploy a second service

1. Open a third Cloud Shell terminal window or tab.
2. Create a LOCATION environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `af7ad981c60d527a` | Provenance: `extracted_page`

LOCATION={{{project\_0.default\_region|REGION}}}
3. To simulate a second service, deploy the billing application image to Cloud Run:

gcloud run deploy billing-service-2 \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated
4. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_2\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service-2")

### Invoke the second service with the service account identity

1. In this third Cloud Shell terminal, authorize access to Cloud Run with the same service account:

gcloud auth activate-service-account --key-file=key.json
2. Invoke the second Cloud Run service with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 900}'

Why was this successful!? It's because when you created the service account, the Cloud Run Invoker permissions were granted to this account on the project. Because of inheritance, resources in the project such as the two Cloud Run services inherit those permissions, and as a result, the service account can be used to invoke the services.

### Restrict service account permissions

To fully implement least privilege, the service account should only be granted permissions on the service that it needs.

In this subtask, you remove the permission previously granted to the service account on the project, and then add the appropriate permissions required to invoke the original billing service.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `c374921ccdc31c80` | Provenance: `extracted_page`

1. Switch to the first Cloud Shell terminal window.
2. In this Cloud Shell terminal, get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. Remove the permission on the service account for the project:

gcloud projects remove-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker \
   --condition=None
4. Add the permission to the service account on the *billing service*:

gcloud run services add-iam-policy-binding billing-service --region $LOCATION \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker --platform managed

### Invoke the services

1. Switch back to the second Cloud Shell terminal window or tab.
2. Wait a few seconds, and then invoke the first Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 700}'

It takes a few seconds for the updated permissions to propagate, after which this invocation should be successful.

1. Switch to the third Cloud Shell terminal window.
2. Try to invoke the second Cloud Run service with an identity token generated from the same service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `1ed9b4d25c9ca6f5` | Provenance: `extracted_page`

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 500}'
   You should now receive a permissions error indicating that the service account has only the minimum set of permissions required to invoke the first service.

Click **Check my progress** to verify your performed task.

Use least privilege to invoke a Cloud Run service

## Congratulations!

In this lab, you have seen how to reconfigure a deployed service to secure access to it, and implemented the principle of least privilege when granting permissions to access resources on Google Cloud. You:

- Deployed a service to Cloud Run.
- Used the gcloud CLI to update the service to require authentication.
- Created a service account with the required permissions to invoke the service.
- Set the minimum permissions required to invoke a specific service on Cloud Run, implementing least privilege.

Follow the [Serverless Expeditions video series](https://www.youtube.com/playlist?list=PLIivdWyY5sqJwq_pgOxcHzusWjXDVCEiX) to learn more about how to use these products within your project.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `f1958bb938f3cd73` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Previous

Next

## 13. Secrets and environment variables (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564958

### [page] Service identity and authentication - Secrets and environment variables | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `b8166e3017c63304` | Provenance: `extracted_page`

# Service identity and authentication - Secrets and environment variables | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564958

Download document

Previous

Next

### [recovered_document] document: 564958
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `ab41ad5ac1e2bdbb` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Service Identity and 
Authentication
In this module, we discuss the fundamentals of service identity, and how you can 
invoke other Google Cloud services from your Cloud Run service.

## Page 2

Proprietary + Confidential
Agenda
01 Service account and identity
02 Resource hierarchy
03 Principle of least privilege
04 Secrets and environment variables
In this topic, we discuss how you can use secrets and environment variables with 
your Cloud Run services.

## Page 3

### [recovered_document] document: 564958
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `79a9e5e8489b7af4` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Environment variables in Cloud Run
Cloud Run environment variables are:
● Set as key-value pairs.
● Injected into your application container.
● Accessed by your application code at 
runtime.
● Set when you create or update a service or 
job, or deploy a new revision of your service.
● Set, updated, or removed in the Google 
Cloud console, with the gcloud CLI, YAML 
file, or Terraform.
gcloud run deploy my-service --image \ 
my-container-image-url \ 
--update-env-vars FOO=bar,BAZ=boo 
Job
gcloud run jobs create my-job --image \ 
my-container-image-url \ 
--update-env-vars FOO=bar,BAZ=boo 
Service
Environment variables are key-value pairs that can be used by your service’s 
application code to control functionality.
When you set environment variables in Cloud Run, they are injected into your 
application container and are made accessible to your code.
There are certain reserved environment variables that cannot be set. A list of these 
variables is documented in the container runtime contract.
You can set environment variables when creating or updating a service or job, or 
when deploying a new service revision.
You can set default environment variables in the container with the ENV statement in 
a Dockerfile. An environment variable set with the same name on a Cloud Run 
service or job overrides the value set in the default variable.

## Page 4

### [recovered_document] document: 564958
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `c735a61493a3e11b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Accessing environment variables
Python
os.environ.get(“key”) process.env.key; System.getenv(“key”);
Node.js Java
Py JavaNode
To access environment variables in your application code, you use the appropriate 
functions in library modules that are available for your programming language.
For example, to access environment variables in your code that is written in Python, 
use the environ.get function in the os module.
For Node.js, use process.env, and for Java use System.getenv().

## Page 5

Proprietary + Confidential
Using secrets in Cloud Run
A secret is an object that contains:
● A collection of metadata that includes:
○ Replication locations
○ Labels
○ Permissions
● Secret versions that store the secret data.
Secret Manager:
● A service that enables you to store, manage, and 
access secrets.
Your service or job might need to access downstream services that require sensitive 
configuration such as API keys, passwords, or other information.
For Cloud Run services, it’s recommended to store this type of sensitive information in 
a secret that is created in Secret Manager.
Secret Manager is a Google Cloud service that lets you store, manage, and access 
secrets.
A secret is an object that contains a collection of metadata like replication locations, 
labels, permissions, and other information; and secret versions.
A secret version stores the actual secret data such as an API key or password as a 
text string or binary blob.

## Page 6

### [recovered_document] document: 564958
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `af53721bbadeff8a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Accessing secrets
# secret mounted as a volume 
gcloud run deploy my-service --image \ 
my-container-image --update-secrets= \ 
SECRET_FILE_PATH=my_secret:VERSION
# secret passed as an environment variable 
gcloud run deploy my-service --image \ 
my-container-image --update-secrets= \ 
ENV_VAR_NAME=my_secret:VERSION
To access a secret from your service:
● Make the secret available to the 
service as:
○ A file by mounting the secret as 
a volume.
○ An environment variable.
● Deploy or update your service 
with the specified secrets.
You can make a secret accessible to your service or job running in Cloud Run in 
either of two ways:
● Mount the secret as a volume, which makes the secret available to the 
container as a file. Reading a volume always fetches the secret value from 
Secret Manager, so it can be used with the latest version.
● Pass a secret to your Cloud Run service as an environment variable. 
Environment variables are resolved at instance startup time, so if you use this 
method, it’s recommended that you pin the secret to a particular version rather 
than using latest. 
You can make a secret accessible to your service when deploying it to Cloud Run. 
You can update existing secrets by deploying a new revision or updating the service.
You can do this in the Google Cloud console, with the gcloud CLI, or using a YAML 
file.
Any configuration change such as updating secrets leads to the creation of a new 
service revision. Subsequent revisions will also automatically get this configuration 
setting.

## Page 7

### [recovered_document] document: 564958
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564958
ID: `cbae28f8b62fb4fd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Allowing access to secrets
Authorized to
access secret
Policy 
Binding
Secret Manager 
Secret Accessor
Identity
Member Part of
Role
Cloud Run 
Service
my-service-
account
IAM Policy
gcloud secrets add-iam-policy-binding my-secret-id \ 
–-member="my-service-account-email" –-role="roles/secretmanager.secretAccessor"
Secret
To allow a Cloud Run service to access a secret, you must grant the Secret Manager 
Secret Accessor role to the Cloud Run service account.

## Page 8

Proprietary + Confidential
Remember
1
2
3
4
Environment variables are set as key-value 
pairs and made available to your Cloud Run 
service or job.
The default value of an environment variable 
set in the container’s Dockerfile can be 
overridden when a service is deployed.
Use secrets to store and access sensitive 
information in a Cloud Run service or job.
To access a secret, mount it as a volume or 
provide it as an environment variable for the 
service or job.
In summary:
● Environment variables are set as key-value pairs and injected into your 
application container to make them accessible to your service or job.
● The default value of an environment variable set in the container’s Dockerfile 
can be overridden when a service is deployed.
● Use secrets to store and access sensitive information in a Cloud Run service 
or job.
● To access a secret, mount it as a volume or provide it as an environment 
variable for the service or job.

## 14. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/559/quizzes/564959

### [page] Service identity and authentication - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/quizzes/564959
ID: `9628571667d55cf7` | Provenance: `extracted_page`

# Service identity and authentication - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/quizzes/564959

### Quiz

Previous

Next

## 15. Module review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564960

### [page] Service identity and authentication - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564960
ID: `219e5c4f2779b08a` | Provenance: `extracted_page`

# Service identity and authentication - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564960

Download document

Previous

Next

### [recovered_document] document: 564960
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564960
ID: `8ad39036ad25f586` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Review:
Service identity and 
authentication
Let’s review the topics that were discussed in this module.

## Page 2

Proprietary + Confidential
In this module, you learned about:
Service account and identity
Resource hierarchy
Principle of least privilege
Secrets and environment variables
01
02
03
04
In this module, we discussed what is a service account and how you can provide your 
Cloud Run service with its own identity, by creating and setting a user-managed 
service account. We discussed the role of the service account when accessing 
Google Cloud APIs and how they can be used for service to service communication.
We reviewed how resources in Google Cloud are organized hierarchically. You 
learned about policy bindings, how they are inherited by resources from their parents, 
and how they are used to allow or deny access to resources.
We also discussed the principle of least privilege that should be followed when 
granting roles and permissions to members including service accounts.
Finally, we discussed how you can provide your Cloud Run service or job access to 
environment variables and secrets.

## 16. Development and testing (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564961

### [page] Application development, testing, and integration - Development and testing | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `f894eca2041c7c13` | Provenance: `extracted_page`

# Application development, testing, and integration - Development and testing | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564961

Download document

Previous

Next

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `c9876fb09130293f` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
03
Application 
development, testing, 
and integration

## Page 2

Proprietary + Confidential
Agenda
01 Development and testing
In this section, we discuss how you can develop and test your applications locally 
before deploying them to Cloud Run.

## Page 3

Proprietary + Confidential
Is your application a good fit for Cloud Run?
Your application is a good fit, if it:
● Serves requests, streams, or events that are 
delivered over HTTP, HTTP/2, Websockets, or 
gRPC.
● Does not require a local persistent file 
system, and works with a local ephemeral or 
network file system.
● Does not require more that 8 CPU or 32 GiB 
of memory per instance.
● Is containerized, or written in Go, Java, 
Node.js, Python, or .NET.
In order to be a good fit for Cloud Run, your application needs to meet all of the 
following criteria. 
Your application:
● Serves requests, streams, or events delivered over HTTP, HTTP/2, 
WebSockets, or gRPC, or executes to completion.
● Does not require a local persistent file system, but either a local ephemeral file 
system or a network file system.
● Is built to handle multiple instances of the app running simultaneously.
● Does not require more than 8 CPU and 32 GiB of memory per instance.
● Meets one of the following criteria:
● Is containerized.
● Is written in Go, Java, Node.js, Python, or .NET.
● You can otherwise containerize it.
If your app meets those criteria, then it’s a good fit for Cloud Run!

## Page 4

Proprietary + Confidential
Cloud Run developer workflow
1 2 3
Write your code Build and package Deploy to Cloud Run
Container image
Application
Web application
Source code
You can write code in any programming language and deploy it on Cloud Run if you 
can build a container image from it.

## Page 5

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `2a77dfe64f759b2c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Run developer workflow
1
Write your code
2
Deploy to Cloud Run
Source code
Container image
Buildpacks
Web application
Also, building container images is optional. If you use Go, Node.js, Python, Java, 
.NET Core, or Ruby, you can use the source-based deployment option that builds the 
container for you and deploys it on Cloud Run.
If you use the source-based approach, you deploy your source code, instead of a 
container image. Using Buildpacks, Cloud Run then builds your source, and packages 
the application along with its dependencies into a container image for you. Buildpacks 
is discussed in the course on Developing Containerized Applications on Google 
Cloud.

## Page 6

Proprietary + Confidential
Application on Cloud Run must handle web requests
Cloud Run service
https:// ***.run.app
https://your.domain
HTTPS
Client
Container
Web requests 
and events
Cloud Run supports secure HTTPS requests to your application. On Cloud Run, your 
application can either run continuously as a service or as a job. Cloud Run services 
respond to web requests, or events, while jobs perform work and quit when that work 
is completed.
Cloud Run: 
● Provisions a valid TLS certificate, and other configuration to support HTTPS 
requests.
● Handles incoming requests, decrypts, and forwards them to your application.
Cloud Run expects your container to listen on port 8080 to handle web requests. The 
port number is a configurable default, so if this port is unavailable to your application, 
you can change the application’s configuration to use a different port. You don’t need 
to provide an HTTPS server, Google’s infrastructure handles that for you.

## Page 7

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `b18a624b33977840` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container runtime contract
Write your application in any programming 
language and containerize it using any base image.
As a service, your container must listen for 
requests on the correct port.
Send a response from the container within the 
configured timeout setting.
As a job, when successfully completed your 
container must exit with exit code 0, or if failed, 
with non-zero exit code.
Do not implement any transport layer security 
because HTTPS is transparently handled by Cloud 
Run.
Here are the key requirements for running containers in Cloud Run.
Your application can be written in any programming language and must be 
containerized using any base image. Executables in the container image must be 
compiled for Linux 64-bit.
Cloud Run accepts container images in the Docker Image Manifest V2, Schema 1, 
Schema 2, and OCI image formats.
When running as a Cloud Run service, your container must listen for requests on the 
correct port. Your container instance must send a response within the time specified 
in the request timeout setting (max. 1 hour) after it receives a request, including the 
container instance startup time. Otherwise, the request is ended and a 504 error is 
returned.
For Cloud Run jobs, the container must exit with exit code 0 when the job has 
successfully completed, and exit with a non-zero exit code when the job has failed. 
Because jobs should not serve requests, the container should not listen on a port or 
start a web server.
The container should not implement any transport layer security directly because TLS 
is terminated by Cloud Run for HTTPS and gRPC. Requests are then proxied as 
HTTP/1 or gRPC to the container. For HTTP/2, your container must handle requests 
in HTTP/2 cleartext format.
For more detailed

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `063355d0ca4104ba` | Provenance: `recovered_local_resource`

information, refer to the container runtime contract documentation.

## Page 8

Proprietary + Confidential
Cloud Run execution environments
First generation
● Used for services by default, and can be 
changed.
● Use with services that must scale out quickly.
● Use with services that need short cold start 
times.
● Use with services with infrequent traffic.
● Use with services that consume less than 
512MiB of memory.
Second generation
● Used for jobs by default, and cannot be 
changed.
● Use when a network file system is required.
● Use with services with steady traffic, and 
tolerant with slower cold starts.
● Use when CPU-intensive workloads are 
required.
● Use when unimplemented system calls cause 
issues in first generation environments.
Cloud Run has two execution environments that run your services and jobs: First 
generation, and second generation.
Cloud Run services by default operate within the first generation execution 
environment, which features shorter cold start times and emulation of most, but not all 
operating system calls. The second generation execution environment provides full 
Linux compatibility rather than system call emulation. 
You can change the execution environment for services only. Cloud Run jobs 
automatically use the second generation execution environment, which cannot be 
changed for jobs. You can choose between the two environments based on the needs 
of your Cloud Run service.
The second generation execution environment provides:
● Faster CPU performance
● Faster network performance, especially in the presence of packet loss
● Full Linux compatibility, including support for all system calls, namespaces, 
and cgroups
● Network file system support

## Page 9

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `8fc9d67cdc69b47b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container
File system and data storage access
In-memory file system
Client library
Cloud data storage
ephemeral
Application
code
persistent
Filestore
Cloud Storage
SpannerBigQuery
Memorystore Cloud SQL
Firestore
On Cloud Run, your container has access to a writable in-memory filesystem. Writing 
to a file from your container uses your container instance’s allocated memory.
Data written to the file system does not persist when the container instance is 
stopped. You can use the in-memory file system as a cache, to store disposable 
per-request data, or configuration.
If you need to persist data beyond a container instance lifetime, and you want to use 
standard file system semantics, you can use Filestore or other self-managed network 
file systems with Cloud Run. To use network file systems with Cloud Run, you must 
specify the second generation execution environment when you deploy your service 
to Cloud Run.
For more details on setting up a network file system for Cloud Run, refer to the 
documentation.
To access Cloud Storage as a mounted network file system onto a Cloud Run service, 
you can use Cloud Storage FUSE.
If you don't need a standard file system, the simplest option is to use cloud data 
storage client libraries. With these libraries, you can connect your Cloud Run service 
to Firestore, Cloud SQL, Spanner, Cloud Storage, Memorystore, and BigQuery 
storage services on Google Cloud.

## Page 10

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `69e3719a068a34a0` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Code
Supports log streaming and viewing
Plugins for VS Code, IntelliJ, and Cloud Shell
IDE support to create, and deploy Kubernetes and Cloud Run applications
Provides sample applications along with configuration for running and debugging
Streamlined experience supporting easy integration with Google Cloud tools
Cloud Code is a set of plugins for popular IDEs that make it easier to create, deploy, 
and integrate your applications with Google Cloud.
Cloud Code provides IDE support for the full development cycle of Kubernetes and 
Cloud Run applications, from creating and customizing a new application from sample 
templates to running your finished application. Cloud Code provides samples, 
configuration snippets, and a tailored debugging experience — making developing 
with Kubernetes and Cloud Run a whole lot easier.
While Cloud Code works with any cloud platform, it provides a streamlined experience 
for easy creation of clusters hosted on Google Cloud and better integration with 
Google Cloud tools like Cloud Source Repositories, Cloud Storage, and Cloud Client 
Libraries.

## Page 11

Proprietary + Confidential
Cloud Code templates
Visual Studio Code
1 Install Cloud Code for VS Code extension
You can create and deploy a Cloud Run service using Intellij, Visual Studio Code (VS 
Code), or Cloud Shell with a Cloud Code template.
To use Cloud Code, you need to install the required plugins or extensions for your 
IDE. For example, the Cloud Code for VS Code extension adds support for Google 
Cloud development in VS Code.

## Page 12

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `92914990733dc167` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Code for VS Code
Install Docker for your local machine OS. (Mac, 
Windows, Linux)
Visual Studio Code
1
2
3
Install Cloud Code for VS Code extension
Install Docker
Test the app locally with the Cloud Run
emulator
You can develop your app in VS Code and run it locally with the Cloud Run Emulator 
in VS Code. To build your container image locally with the emulator, install a builder 
such as Docker on your local machine.
To start the build, from the Cloud Code status bar in VS Code, select Run on Cloud 
Run Emulator. You can view the progress of the build in the output window in 
VSCode.
Once successfully completed, a URL to your application is generated and displayed in 
the output tab in VS Code. To test the application, navigate to the URL in a browser 
window.

## Page 13

Proprietary + Confidential
Cloud Code for VS Code - Deploy to Cloud Run
4
Deploy to Cloud Run
Once you’ve tested your application locally, you can deploy it to Cloud Run.
To deploy your application to Cloud Run, in the Cloud Code status bar in VS Code, 
select Deploy to Cloud Run.

## Page 14

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `cc3a9d123d9e6f1c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Code for VS Code - Deploy to Cloud Run
To deploy your application to Cloud Run using 
Cloud Code in VSCode:
● Set your Google Cloud project.
● Provide a name for the service.
● Select Cloud Run (fully-managed), and 
select a region.
● Configure Kubernetes cluster information 
(if using Cloud Run for Anthos).
● Provide authentication, container image 
URL, and service account.
● Build your image locally or remotely with 
Cloud Build.
In the Deploy to Cloud Run tab, you can set your Google Cloud project, provide a 
name for your Cloud Run service, and select a Cloud Run region where your service 
will run. You can also deploy your application to the Cloud Run for Anthos platform, in 
which case you would need to configure Kubernetes cluster information.
You can also provide additional configuration for your service for authentication, 
container image URL, and service account.
Choose to build your container image locally, or use Cloud Build to build your image 
remotely.
Cloud Code for VS Code builds your image, pushes it to the registry, and deploys 
your service to Cloud Run.
The live URL to your service is displayed in the output tab in VSCode which you can 
access to test your application.
You can extend Cloud Code with custom templates. For more information on this 
topic, read the blog post.

## Page 15

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `64bbc380d5ae4b90` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Local testing
Cloud Code
● Install extension for 
your IDE.
● Use the Cloud Run 
emulator to build and 
test your application.
● Contains local 
development 
environment for Cloud 
Run.
● Build with Docker or 
Google Cloud 
buildpacks.
● With Docker installed, 
run your container 
locally with the docker 
run command.
● Specify the PORT that 
your application will 
listen on for requests.
gcloud CLI Docker
During development, you can run and test your container locally, prior to deploying it 
to Cloud Run. To run and test locally, you can use Cloud Code or Docker that you can 
install on your machine.
As discussed previously, the Cloud Code plugin for supported IDEs lets you locally 
run and debug your container image in a Cloud Run emulator within your IDE. The 
emulator lets you configure an environment that is representative of your service 
running on Cloud Run.
You can configure properties like CPU and memory allocation, specify environment 
variables, and set Cloud SQL database connections in Cloud Code.
Google Cloud CLI contains a local development environment for emulating Cloud Run 
that can build a container from source, run the container on your local machine, and 
automatically rebuild the container upon source code changes. If a Dockerfile is 
present in the local directory, it’s used to build the container. If no Dockerfile is 
present, the container is built with Google Cloud's buildpacks. To test your service 
locally, visit http://localhost:8080/ in your browser. 
To test your container image locally using Docker, use the docker run command, 
providing the container image URL, and the port that your application will listen on for 
HTTP(S) requests. To test your service locally, visit http://localhost:port/ in your 
browser.

### [recovered_document] document: 564961
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564961
ID: `344de0dd14950ce5` | Provenance: `recovered_local_resource`

## Page 16

Proprietary + Confidential
Remember
Use Cloud Run to run containerized 
applications.
Build your source code with Buildpacks and 
deploy to Cloud Run.
Your service must listen for requests on the 
configured port, and return a response within 
a specified time.
Use Cloud Code with popular IDEs to easily 
create, deploy, and integrate applications with 
Google Cloud.
Test your application locally with Cloud Code, 
the gcloud CLI, or with Docker before 
deploying to Cloud Run.
1
2
3
4
5
In summary:
● Use Cloud Run to run containerized applications that are written in any 
programming language.
● With the source-based approach, build your source code with Buildpacks and 
deploy to Cloud Run.
● As a service running on Cloud Run, your container must listen for requests on 
the configured port, and return a response within a specified time.
● Use Cloud Code with popular IDEs to easily create, deploy, and integrate your 
applications with Google Cloud.
● Test your application locally with Cloud Code, the gcloud CLI, or with Docker 
before deploying to Cloud Run.

## 17. Managing service deployments and revisions (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564962

### [page] Application development, testing, and integration - Managing service deployments and revisions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `79c8859151196db0` | Provenance: `extracted_page`

# Application development, testing, and integration - Managing service deployments and revisions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564962

Download document

Previous

Next

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `b686b4f3e48c09c5` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Application 
Development, Testing, 
and Integration

## Page 2

Proprietary + Confidential
Agenda
01 Development and testing
02 Managing service deployments and revisions
Let’s now discuss how you can manage your service deployments and revisions on 
Cloud Run.

## Page 3

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `9c5050c43bb83a89` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Building containers
Docker
● Build a container 
image locally with a 
Dockerfile.
● Push the container 
image to a repository.
● Build a container 
image on Google 
Cloud.
● Use a Dockerfile or 
Google Cloud’s 
buildpacks.
● Uses buildpacks or a 
Dockerfile to build a 
container from source 
code.
● Deploys a container to 
Cloud Run.
Cloud Build Cloud Run
Before we discuss Cloud Run deployment, let’s talk about how you can build your 
containerized application.
We discussed how you can build containers with Docker and other CI/CD tools such 
as Cloud Build in the course on Deploying Containerized Applications on Google 
Cloud.
Here’s a brief review:
To build your application into a container image with Docker or with Cloud Build, you 
can use a Dockerfile. To build a container locally, you can install Docker and use the 
docker build command to build your container image. To push the local container 
image to an image repository, use the docker push command.
You can also build your container image on Google Cloud with Cloud Build. To use 
Cloud Build, run the gcloud builds submit command from the gcloud CLI.
To build your container image from source code without creating a Dockerfile, you can 
use Buildpacks. Google provides a set of CNCF-compatible Buildpacks that build 
source code into container images designed to run on Google Cloud container 
platforms, including Cloud Run. To build a container image with Google Cloud’s 
buildpacks using Cloud Build, run the gcloud builds submit command with the 
pack flag.
Buildpacks are built into Cloud Run to enable a source-based deployment workflow. 
The gcloud run deploy command with the source flag builds your application source

## Page 4

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `6cddd4e0da89838c` | Provenance: `recovered_local_resource`

code with a Dockerfile (if one is present), or with Google Cloud’s buildpacks. The 
resulting container image is also uploaded to an image repository and deployed to 
Cloud Run.
You can also build your container image locally with Google Cloud’s buildpacks using 
the pack command.

## Page 5

Proprietary + Confidential
Deploying containers to Cloud Run
Pull imagePush image
Developer
Cloud Run
     Artifact 
     Registry
Before a container is deployed to Cloud Run, the container image must be stored in a 
repository that Cloud Run can access.
You can use container images that are stored in Artifact Registry or Docker Hub. You 
can also use container images from other public or private registries (like JFrog 
Artifactory, Nexus, or GitHub Container Registry), by setting up an Artifact Registry 
remote repository. Google recommends the use of Artifact Registry.
You can use container images that are stored in the same project as the one you are 
creating the job or service in, or from other Google Cloud projects, if the correct IAM 
permissions are set. To view more details on how to set these permissions, view the 
documentation.
If you usually host your container images somewhere else such as an unsupported 
public or private container registry, remember that with Cloud Run you’ll need to push 
them to Artifact Registry first. You can achieve this with the docker push command.

## Page 6

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `80335c889b50474b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Deploying containers to Cloud Run - Artifact Registry
Artifact Registry Repositories
VM
Docker repository
VM
NPM repository Maven repository
Container images Node.js packages Java packages
PyPI
Python packages
Artifact Registry is a universal package manager service in Google Cloud that is used 
to store and manage software artifacts in private repositories, including container 
images, and software packages. 
It’s the recommended container registry for Google Cloud. 
Artifact Registry integrates with Cloud Build to store the packages and container 
images from your builds. 
To host your container images, you create a “Docker repository” that Cloud Run can 
pull container images from.

## Page 7

Proprietary + Confidential
Pushing container images to Artifact Registry
        Artifact Registry
Docker repository
Developer
Push image
Container image
Application
Every container has a unique image URL.
When you’re ready to deploy your container image to Cloud Run, you begin by 
“pushing” (that’s a term used for uploading) the image to a Docker repository in 
Artifact Registry. 
Your container image will have a unique URL in the repository, for example, 
us-central1-docker.pkg.dev/${PROJECT_ID}/my-repo/my-image, which you can use 
when you deploy the image to Cloud Run.

## Page 8

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `916b45aba7149739` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Pulling container images from Artifact Registry
Cloud Run pulls and copies the container image.
     Cloud Run
References image URL
Service
        Artifact Registry
Docker repository
Container image
After your container image has been pushed into the Docker repository, you can 
deploy it to a service on Cloud Run. 
This means you hand the container image URL to Cloud Run, which then pulls the 
image from Artifact Registry. 
To ensure that containers on Cloud Run start reliably and quickly, Cloud Run copies 
and stores the container image locally.  The internal container storage is fast, which 
ensures that your image size does not impact your container startup time. Large 
images load as quickly as small ones.
Because Cloud Run copies the image, it won’t be an issue if you accidentally delete a 
deployed container image from Artifact Registry. 
The copy ensures that your Cloud Run service will continue to work.

## Page 9

Proprietary + Confidential
Create or update a Cloud Run service
      Cloud Run
References image URL
Developer
Service
       Artifact Registry
Docker repository
gcloud run deploy --image=...
Revision
References 
image URL
Service 
configuration
Create/Update service
To deploy a container image to Cloud Run, use the Google Cloud console or gcloud 
CLI to create or update an existing service, and provide the container image URL.
When you deploy a container image for the first time, Cloud Run creates a service 
and its first revision. There is only one container image per service.
To be able to deploy, you must have one of Owner, Editor, or both the Cloud Run 
Admin and Service Account user roles. You can also have a custom role that includes 
the necessary permissions.

## Page 10

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `bda1f308a9f19d21` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Deploying a new service revision
1
2
3
4
Modify your code.
Build and package a container image.
Push the image to Artifact Registry.
Deploy to the service.
5 Wait for Cloud Run to deploy your changes.
Each revision of a Cloud Run service is immutable. To update your application on 
Cloud Run, you generally follow these steps:
1. Modify your application source code.
2. Build and package your application into a container image.
3. Push the container image to Artifact Registry.
4. Redeploy the container image to the Cloud Run service.
When you re-deploy your container image to an existing service, a new revision is 
automatically created. 
You can deploy a new revision using the Google Cloud console, the gcloud CLI, a 
YAML configuration file, or with Terraform.

## Page 11

Proprietary + Confidential
Service configuration
1
2
Container image URL 
Container entrypoint and 
arguments
3 Secrets and Environment variables 
6
7
8
Scaling boundaries
Google Cloud configuration 
(service account, connectors)
CPU/memory limits
4 Request timeout
5 Concurrency
Changing any configuration settings of your Cloud Run service results in the creation 
of a new revision, even if there is no change to the container image itself.
Subsequent service revisions will also automatically get these configuration settings 
unless you make explicit updates to change them.

## Page 12

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `fc73abe36f04b520` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Updating a service
Service
resource
You
Deploy 
new revision
Watch
changes
Deploy or 
change 
configuration
Configuration:
Container image URL, 
environment 
variables, 
CPU/memory size, 
scaling boundaries
The service configuration 
describes how Cloud Run 
runs your application.
Cloud Run
 Your webapp
The service resource includes configuration that describes how Cloud Run runs your 
application.
After you make changes to your application or its service configuration, and deploy it, 
Cloud Run creates a new revision of your service.
You can control sending all traffic to the new revision immediately when the new 
revision is healthy.
You can also perform a gradual rollout by controlling the percentage of requests sent 
to the new revision.

## Page 13

Proprietary + Confidential
A service revision is immutable
Older
revisions
Revision
Service
resource
Makes an
immutable copy
Watch
changes
Cloud Run
Revision
Container
image
Service
Configuration
+
Cloud Run deploys your application after every change that you make to the service 
resource. 
At the same time, it also makes an immutable copy of the service resource, called a 
revision. “Immutable” means that you can’t make changes to a revision.
You can only add new revisions to make further updates.
A revision is an immutable copy of your container image and service configuration.

## Page 14

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `8262ef6e264b2d3d` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Serving traffic
Add
revision
Wait for ready
Revisions
Starting...
Container instances
Serving 
requests
After a 
change, 
Cloud Run 
creates a 
new revision.
Latest
revision
Older
revisions
Revision
1 2
After a new service revision is created, Cloud Run will first scale up the new revision 
to match the capacity of the current revision.
Cloud Run waits for the container instances in that revision to finish starting up.
While this is happening, the container instances in the current revision still serves any 
request traffic to the service.

## Page 15

Proprietary + Confidential
Serving traffic
New
revision
Revisions
Idle
Container instances
After a 
change, 
Cloud Run 
creates a 
new revision.
Latest
revision
Older
revisions
Revision
Serving 
requests
3
Traffic is 
migrated to
the new 
revision
Scaled to zero
Once the container instances in the new service revision are ready, Cloud Run routes 
traffic to the new revision.
Both revisions (the “previous” revision and the “new” revision) autoscale 
independently. The containers in the previously active revision will eventually stop 
serving requests and become idle.  
The new revision might have to add more containers to handle demand, and the 
previous revision will eventually remove the idle containers and scale to zero. 
As mentioned previously, you can gradually migrate traffic to the new revision by 
setting the percentage of requests sent to the new revision.
To perform a gradual rollout of changes to an application, a new service revision can 
be configured to receive no traffic initially, when deployed with the –no-traffic 
option. To gradually increase the amount of traffic received by the new service 
revision, you can then update the service to specify an incremental percentage value.

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `ce1eb575cc1dfefd` | Provenance: `recovered_local_resource`

## Page 16

Proprietary + Confidential
Pinning traffic
Revision
Requests
hello-xyz-uc.a.run.app
Latest
revision
Older
revisions
If you pin traffic to a 
revision, it stays there 
until you change it.
Revision
Revision
You can also pin request traffic to a specific service revision rather than the latest 
revision, decoupling the deployment of a new revision from the migration of traffic.  
This also means that if you add a new revision, Cloud Run will not automatically send 
traffic to that new revision.
Pinning to a revision is useful if you want to roll back to previous revision, or if you first 
want to test your new revision before migrating all request traffic to it.
This is achieved by setting the percentage of request traffic to the revision to 100.
You can set this in the Google Cloud console, with the gcloud CLI, a YAML 
configuration file, or with Terraform.

## Page 17

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `e3994b996ad3e775` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Tagging service revisions
Revision
Tag
hello-xyz-uc.a.run.appgreen---
Requests
hello-xyz-uc.a.run.app
Revision
Test URL: https://green---hello-xyz-uc.a.run.app
When you deploy a service, you can assign a tag to the new revision that lets you 
access the revision at a specific URL without serving traffic.
You can then use that tag to gradually migrate traffic to the tagged revision, or to 
rollback a tagged revision.
A common use case for this feature is to use it for testing and vetting of a new service 
revision before it serves any traffic.
A tagged revision has its own unique URL, which is the URL of the Cloud Run service 
and the name of the tag added as a prefix. For example, if you used the tag name 
green on the service hello, you would test the tagged revision at the URL: 
https://green---hello-xyz-uc.a.run.app.
For example, you might want to tag a revision with the ID of the commit in version 
control that was used to create the revision. 
After confirming that the new revision works properly, you can start migrating traffic to 
it using the Google Cloud console, the gcloud command line, Terraform, or a YAML 
file.

## Page 18

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `81f66e42cac35863` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Splitting traffic
Revision
Revision
Requests
hello-xyz-uc.a.run.app
A A
A
B B
A A B
A B
90%Client B
Client A
B B
BA BA
10%
A B
Cloud Run lets you specify which service revisions should receive traffic, and to 
specify traffic percentages that are received by a revision.
This feature lets you roll back to a previous revision, gradually roll out a revision, and 
split traffic between multiple revisions.
To split request traffic between multiple service revisions, you specify a percentage 
value. This value indicates the percentage of requests that are routed to each 
revision. You can configure this percentage in the Google Cloud console, with the 
gcloud CLI, a YAML configuration file, or with Terraform.
Traffic routing adjustments are not instantaneous. When you change traffic splitting 
configuration for revisions, all requests currently being processed will continue to 
completion. In flight requests will not be dropped and may be directed to either a new 
revision or a previous revision during the transition period.
By default, requests from the same client can be handled by different container 
instances in a service revision. To change this behavior, you can enable session 
affinity for a revision in Cloud Run. Session affinity is a best effort made by Cloud Run 
to route requests from the same client to the same revision container instance.
If you are splitting traffic between multiple revisions with session affinity enabled, see 
session affinity and traffic splitting for details on the effect of session affinity on traffic 
splitting.

## Page 19

### [recovered_document] document: 564962
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564962
ID: `eb2582f19df4291f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
To deploy your application on Cloud Run, store 
your container image in Artifact Registry.
Cloud Run copies and stores the container 
image locally. 
A service revision on Cloud Run is immutable.
Changing any service configuration settings 
results in the creation of a new revision.
You can split traffic between service revisions 
based on percentage of requests.
5
In summary:
● When deploying to Cloud Run, you can use container images that are stored 
in Artifact Registry, or Docker Hub. You can also use container images from 
other public or private registries by setting up an Artifact Registry remote 
repository. Google recommends the use of Artifact Registry.
● To ensure that containers on Cloud Run start reliably and quickly, Cloud Run 
copies and stores the container image locally. 
● When you deploy a container image for the first time, Cloud Run creates a 
service and its first revision. There is only one container image per service.
● Changing any configuration settings of your Cloud Run service results in the 
creation of a new revision.
● Cloud Run lets you split traffic between service revisions based on the 
percentage of requests received by the service.

## 18. Integrating with Google Cloud services (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564963

### [page] Application development, testing, and integration - Integrating with Google Cloud services | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `abd5739ac949952b` | Provenance: `extracted_page`

# Application development, testing, and integration - Integrating with Google Cloud services | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564963

Download document

Previous

Next

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `e0c0250d46570381` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Application 
Development, Testing, 
and Integration

## Page 2

Proprietary + Confidential
Agenda
01 Development and testing
02 Managing service deployments and revisions
03 Integrating with Google Cloud services
In this topic, we briefly discuss how you can connect and integrate your Cloud Run 
service with other services in Google Cloud.

## Page 3

Proprietary + Confidential
Connect to Google Cloud services
     Cloud Run
Service
Container
Application
code
Client library
Access/ID 
token
API call
Google Cloud
Pub/Sub
Firestore
Memorystore
You can use Cloud Run to connect to supported Google Cloud services from your 
application using the client libraries that those services provide. The client libraries 
use the built-in service account to transparently authenticate with Google Cloud 
services. This service account that has the Project > Editor role, which means it’s able 
to call all Google Cloud APIs and have read and write access on all resources in your 
Google Cloud project. 
As mentioned previously, you should use a per-service identity to restrict the APIs and 
resources that your Cloud Run service can access. You can do this by assigning a 
service account with a minimal set of permissions to your Cloud Run service. For 
example, if your Cloud Run service is only reading data from Firestore, you should 
assign it a service account that only has the Firestore User IAM role.
For a full list of Google Cloud services with which you can integrate your Cloud Run 
service, refer to the documentation.

## Page 4

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `315886003a801a48` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Connect Cloud Run to Memorystore
To access Memorystore from Cloud Run:
1. Determine your Redis instance’s authorized 
VPC network.
2. Create a Serverless VPC Access connector.
3. Attach the connector to the Redis instance’s 
authorized VPC network.
Serverless VPC 
Access connector
     Cloud Run
Service
Let’s review how you can connect to a Memorystore for Redis instance from your 
Cloud Run service.
Memorystore is a Google Cloud service that provides a highly available, scalable, and 
secure in-memory cache solution for Redis and Memcached.
To connect to a Memorystore for Redis instance from your Cloud Run service, you 
use Serverless VPC Access.
To connect to your Redis instance, your Cloud Run service needs access to the Redis 
instance's authorized VPC network. To enable this access, you need a Serverless 
VPC Access connector.
Once you’ve determined your Redis instance’s authorized VPC network, create a 
Serverless VPC Access connector in the same region as your Cloud Run service. 
Then, attach the connector to the Redis instance’s authorized VPC network.
Read the documentation to learn about creating a Serverless VPC Access connector.

## Page 5

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `c88d6b58baa8a66f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Connect Cloud Run to Memorystore
Deploy the service:
● Specify the name of the connector.
● Set environment variables for the service 
application code to connect to the Redis 
instance’s host and port.
gcloud run deploy \
--image my-container-image \
--platform managed \
--region us-central1 \
--vpc-connector my-connector \
--set-env-vars \ 
REDISHOST=[REDIS_IP],REDISPORT=[REDIS_PO
RT]
Deploy the service to Cloud Run specifying the name of the connector, and 
environment variables for the Redis instance’s host IP address and port.
Your application code can then use these environment variables to instantiate a client 
that connects to the Redis instance.

## Page 6

Proprietary + Confidential
Cloud Run integrations
Create an integration to connect a Cloud 
Run service to a Memorystore for Redis 
cache.
A fully configured Redis cache is 
automatically created with a configurable 
memory size.
A new Cloud Run service revision is created 
for the service.
Networking and environment variables are 
also configured for the service to access 
the Redis cache. 
     Cloud Run
Service
1
2
3
4
Integration
The integrations feature provides a simple Google Cloud console UI and gcloud CLI 
command that create and configure the resources and services needed for the 
specific integration, eliminating the complicated steps that would otherwise be 
required.
Integrations currently let you:
● Map custom domains to Cloud Run services.
● Connect a Cloud Run service to a Memorystore for Redis instance.
There are more integrations that will be supported in the future.
For more information, refer to the documentation on connecting to a Memorystore 
instance from Cloud Run using integrations.

## Page 7

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `38b1c5bb29f56cbf` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Trigger from Pub/Sub
Client 
application
Publish message
            Pub/Sub
Pub/Sub Topic
HTTPS endpoint:
       Cloud Run
Service Revision
Container
Push
subscription
https:// *.run.app
https://your.domain
We discussed how you can publish a message to a Pub/Sub topic from a Cloud Run 
service in the previous module.
Let’s talk about how you can trigger a Cloud Run service by a message from a topic in 
Pub/Sub.
You can use Pub/Sub to push messages to the endpoint of your Cloud Run service, 
where the messages are subsequently delivered to containers as HTTP requests. The 
endpoint can be protected using IAM and doesn't need to be public.
Your Cloud Run service must acknowledge the Pub/Sub message by returning a 
response within 600 seconds (maximum acknowledgement deadline), otherwise 
Pub/Sub will redeliver the message, causing a your Cloud Run service to be triggered 
again.

## Page 8

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `16494519e0262adb` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Pub/Sub integration
1
2
3
4
Create a Pub/Sub push subscription for the topic, and configure it with the service 
account and your service’s endpoint URL.
Create a Pub/Sub topic.
Add code in your Cloud Run service to extract the message from the HTTP request.
Your code should respond with an appropriate success or error HTTP status code.
Create a service account with the required permission to invoke your service.
Steps to integrate your Cloud Run service with Pub/Sub:
5
To integrate your service with Pub/Sub:
● Create a Pub/Sub topic.
● Add code in your Cloud Run service to respond to the Pub/Sub messages 
sent to the topic that you created.
a. Your service must extract the message from the request and return an 
expected HTTP status response code.
b. Success codes, such as HTTP 200 or 204, acknowledge complete 
processing of the Pub/Sub message.
c. Error codes, such as HTTP 400 or 500, indicate that the message will 
be retried.
● Create a service account with the required permission (role: Cloud Run 
Invoker) to invoke your Cloud Run service.
● Create a Pub/Sub push subscription for the topic that you created, and 
associate it with the service account. Provide your service’s URL as the 
endpoint URL. This subscription will send any message that is published to the 
topic to your service.

## Page 9

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `42be036d8c877d9f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Connect Cloud Run to Cloud SQL
       Cloud Run
Service
Service
Account
gcloud run services update my-service 
–-add-cloudsql-instances=my-sql-instance-connection
Let’s now review how you can connect to a Cloud SQL instance from a service 
running in Cloud Run.
Cloud SQL is a fully-managed database service for MySQL, PostgreSQL, and SQL 
Server that lets you set up, manage, and administer relational databases in Google 
Cloud.
By default, Cloud SQL assigns a public IP address when you create a new instance. 
To connect to the instance from your Cloud Run service:
● The service account used by the service must have the appropriate Cloud 
SQL roles and permissions. (one of Cloud SQL Client, Cloud SQL Admin)
● Deploy or update your Cloud Run service with the instance connection name 
of your Cloud SQL instance. You can do this in the Google Cloud console, with 
the gcloud CLI, or with Terraform.
You also have the option to assign a private IP address to your Cloud SQL instance. 
With a private IP address, you can route all egress traffic from your Cloud Run service 
to the Cloud SQL instance using a Serverless VPC Access connector. To do this, you 
configure your Cloud Run service to use the connector when you deploy or update 
the service.

## Page 10

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `1e8f0cedfc854b70` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Connecting to Cloud SQL from your application
Connect through Serverless VPC Access to Cloud SQL with a private IP address.
Cloud Run connects to Cloud SQL at a public IP address using the Cloud SQL Auth proxy.
Use Secret Manager to store sensitive information like database credentials when 
connecting to a Cloud SQL database from your application code.
Use connection pools in your application code to limit the maximum number of 
connections used by your Cloud Run service.
1
2
3
4
As mentioned previously, when connecting to a Cloud SQL instance with a private IP 
address, your application will connect directly through Serverless VPC Access.
For the public IP path, Cloud Run provides encryption and connects using the Cloud 
SQL Auth proxy using network sockets or a Cloud SQL connector.
Cloud SQL connectors are language specific libraries that provide encryption and 
IAM-based authorization when connecting to a Cloud SQL instance.
Your application code will need access to the Cloud SQL instance connection name, 
database name, and credentials. It’s recommended to use Secret Manager to store 
the sensitive database credentials, and pass this information to your application as 
environment variables or mounted as a volume in Cloud Run.
You should also use a client library that supports connection pools that automatically 
reconnect broken client connections to the Cloud SQL database.
By using a connection pool, you can also limit the maximum number of connections 
used by the service. Cloud Run services are limited to 100 connections per service to 
a Cloud SQL database. There are also quotas and limits imposed by Cloud SQL. For 
more information, refer to the documentation.

## Page 11

### [recovered_document] document: 564963
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564963
ID: `7932c446f00fda88` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
Connect to supported Google Cloud services from 
your Cloud Run application using client libraries.
Use a per-service identity to restrict the APIs and 
resources that your Cloud Run service can access.
Connect to a Memorystore for Redis instance from 
your Cloud Run service with Serverless VPC Access.
Pub/Sub messages are delivered to your container in 
Cloud Run with HTTP requests.
Use Secret Manager to store sensitive database 
credentials, and pass them to your service as 
environment variables or mounted as a volume in 
Cloud Run.
5
In summary:
● Use Cloud Run to connect to supported Google Cloud services from your 
application using the client libraries that those services provide.
● Use a per-service identity (service account) to restrict the APIs and resources 
that your Cloud Run service can access.
● Connect to a Memorystore for Redis instance from your Cloud Run service 
with Serverless VPC Access.
● Use Pub/Sub to push messages to the endpoint of your Cloud Run service, 
where the messages are then delivered to containers as HTTP requests. 
● Use Secret Manager to store sensitive database credentials, and pass this 
information to your service as environment variables or mounted as a volume 
in Cloud Run.

## 19. Using Cloud PubSub with Cloud Run [APPRUN] (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/559/labs/564964, https://www.youtube.com/watch?v=s2TIWIzCftM

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564964
ID: `f35710324e92e91a` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 0.34-115.64s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=0s
ID: `246af773034c719b` | Provenance: `original_transcript`

Hey Martin, how's it going? Hey Abby. Well, I'm having a European wine party with a group of friends soon, and we each want to buy a vintage wine from a small wine store in Paris. The website shows how many euros it is, but it doesn't convert to US dollars. You know, I think we could build you a new tool with Python that'll save you and your friends some conversion time. I'll show you how. Python is one of the most popular programming languages and growing. It's well suited for a number of use cases, including web applications, machine learning and big data. Cloud Run lets you use any runtime you want, making it easy to deploy Python in a serverless way. Cloud Run is also fully managed, meaning you don't have to worry about infrastructure scaling if your server starts getting a ton of traffic. That sounds awesome. Do I have to change my Python code to get it to run on Cloud Run? If you have an existing stateless Python app, all you need to do is add one file to deploy a service to Cloud Run. No code change is needed. We like to use Flask for small services like this because it's a lightweight framework that's easy to set up. Our service has the basics, an HTML file where we create a form to get user input, a simple CSS file, and an app.py file where we set routes and define functions. Okay, that looks exactly like the web apps I've built before. What is that extra file I need for Cloud Run? The last file we need to define is the Dockerfile. This allows us to customize the runtime of our container to suit our needs exactly. Containers are a way to isolate our application to make it run the same no matter where it's deployed. When creating a Dockerfile, we first need to specify a base Docker image with the from command. This is where we set our Python runtime.

### [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 115.64-222.24s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=115s
ID: `d982daf592d5c295` | Provenance: `original_transcript`

The copy command adds files from your docker client's current directory. The run command installs flask, gunicorn, and currency converter dependencies for our service. And finally, cmd is the command to start our application inside the container and binds it to a port. The app app at the end means import our app from the app.py file. What if I want to use a different version of Python? one of the advantages of cloud run is that you can run any python version you want as long as there is a base docker image available for it i can even use the newest version of python version 3.8 if i want to now that we have our docker file we can build our container with cloud build this bundles up our code along with everything we've added in our docker file and pushes it to the container registry a place to store container images and finally we deploy the surface to Cloud Run. It only takes two commands to get this service out to the world. In our terminal, we first build the container using the builds command, and then we deploy the service using the container image we just built. If we check out the Cloud Run section of Google Cloud Console, we now see our Cloud Run service. If we click the service, we can see important info, like metrics and the URL of our service. We can also redirect or split user traffic to previous revisions if we discover our latest revision has breaking change wow this sounds great let me test it out oh wait I think I'm doing something wrong I'm being taken to an error page how can I find out what's going on that's where cloud monitoring comes to the rescue everything that happens within this service is logged in cloud monitoring including errors you can see the logs of our service from the cloud monitoring powered logs tab I

### [video_transcript] Video s2TIWIzCftM
Source: https://www.youtube.com/watch?v=s2TIWIzCftM
Time: 222.24-277.3s | https://www.youtube.com/watch?v=s2TIWIzCftM&t=222s
ID: `7af626bdf306fdfe` | Provenance: `original_transcript`

I think this is showing a little too much info though. If I head to the metrics tab, I can see the latest errors filtering out all the other noise. Let's take a look. Hmm, looks like an error, a value error was triggered on line 20. Ah, I didn't account for submitting an empty string. Let's fix that, build and deploy one more time. Ah, that should do the trick. Awesome, looks like it's now working. Let me see how much this wine is going to cost me. oh I think I need to take some money out of my savings account oh no I'm sure it'll be worth it though but anyways thanks I can't wait to share this service with my friends I think it'll come in handy if you want to check out the code for this video look in the description below until next time

## 20. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/559/quizzes/564965

### [page] Application development, testing, and integration - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/quizzes/564965
ID: `7c9d6db404e57143` | Provenance: `extracted_page`

# Application development, testing, and integration - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/quizzes/564965

### Quiz

Previous

Next

## 21. Module review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564966

### [page] Application development, testing, and integration - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564966
ID: `45757f462cda8a68` | Provenance: `extracted_page`

# Application development, testing, and integration - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564966

Download document

Previous

Next

### [recovered_document] document: 564966
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564966
ID: `ce031bfb122a71aa` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Review:
Application 
development, testing, 
and integration
Let’s review the topics that were discussed in this module.

## Page 2

Proprietary + Confidential
In this module, you learned about:
Developing and testing your Cloud Run 
application
Managing service deployments and revisions
Integrating with Google Cloud services
01
02
03
In this module, we discussed what make an application a good fit for Cloud Run. 
You learned that you can use Cloud Run to run a containerized application which can 
be written in any programming language.
We discussed using Cloud Code with popular IDEs to easily create, deploy, and 
integrate your application with Google Cloud, and how you can test your application 
with Cloud Code, the gcloud CLI, or with Docker locally.
You learned how Cloud Run services are deployed and how you can split request 
traffic between multiple service revisions.
Finally, we discussed how you can integrate your application on Cloud Run with other 
Google Cloud services, such as Memorystore, Pub/Sub, and Cloud SQL.

## 22. Review course topics (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564967

### [page] Course review - Review course topics | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `e8f8d7b2682733e8` | Provenance: `extracted_page`

# Course review - Review course topics | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564967

Download document

Previous

Next

### [recovered_document] document: 564967
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `803d2cb5b25bd39d` | Provenance: `recovered_local_resource`

## Page 1

Review:
Developing 
Applications with 
Cloud Run on Google 
Cloud: Fundamentals
Congratulations on completing this fundamentals course on Developing Applications 
with Cloud Run on Google Cloud.
Let’s review the topics that were discussed and the skills you gained in this course.

## Page 2

Proprietary + Confidential
Cloud Run overview
Your container-based application 
handles web requests.
Cloud Run handles the serving of 
HTTPS requests to your 
application.
Run your application on Cloud Run 
as a service or as a job.
1
2
3
By completing this course, you learned about the Cloud Run resource model, and 
how a service that runs on Cloud Run can be invoked with HTTPS requests.
You also learned that Cloud Run runs your containerized application as a service or 
as a job.

## Page 3

Proprietary + Confidential
Container lifecycle
Serving requestsStarting
Starting Idle Shutting down Stopped
 We discussed the states in the lifecycle of a container running on Cloud Run, from 
starting to stopped and all the transitions between them.

## Page 4

### [recovered_document] document: 564967
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `570dbf71853db22f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Scaling configuration
1
2
3
Use the minimum instances setting to prevent 
Cloud Run from scaling to zero container 
instances.
Manage traffic load to your downstream 
services with the maximum instances setting.
To lower CPU, memory usage and related 
costs, control the number of requests 
processed by a container instance with the 
concurrency setting. 
We also discussed how Cloud Run automatically scales the number of container 
instances of your Cloud Run service, based on the number of requests to the service.
You learned about the different configuration settings to reduce service latency, 
improve performance with concurrency, and control throughput to downstream 
services that are used by your application.

## Page 5

Proprietary + Confidential
Access control
Checks 
authorization
IAM Policy
    IAM
Cloud resource
Attached to
You learned how to control access to your services on Cloud Run with IAM policies 
and with network settings.
To control access, you can add individual users or principals (identities) to a Cloud 
Run service or job with the desired roles and permissions.
To control network access to your service, configure Cloud Run ingress settings at the 
service level.

## Page 6

### [recovered_document] document: 564967
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `ebae6521c734ea53` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service identity and authentication
1
2
3
A service account is used to provide 
the Cloud Run service identity.
Use IAM policy bindings with 
predefined or custom roles to 
resources that your service needs to 
access.
Follow the principle of least privilege 
when granting permissions to access 
resources.
In the module on service identity and authentication, you learned about service 
accounts and how they can provide your Cloud Run service with its own identity. We 
discussed the role of the service account when accessing Google Cloud APIs and 
how they can be used for service to service communication.
We reviewed how resources in Google Cloud are organized hierarchically. You 
learned about policy bindings, how they are inherited by resources from their parents, 
and how they are used to allow or deny access to resources.
We also discussed the principle of least privilege that should be followed when 
granting roles and permissions to members including service accounts.

## Page 7

### [recovered_document] document: 564967
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `ff116d5afa0f238c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Is your application a good fit for Cloud Run?
Your service must listen for requests 
on the configured port, and return a 
response within a specified time.
Use Cloud Code with popular IDEs to 
easily create, deploy, and integrate 
applications with Google Cloud.
Test your application locally with 
Cloud Code, the gcloud CLI, or with 
Docker before deploying to Cloud Run.
1
2
3
In the final module, we discussed some of the criteria that you can use to decide 
whether your application is a good fit for Cloud Run.
As a service running on Cloud Run, your container must listen for requests on the 
configured port, and return a response within a specified time.
You also learned ways to build, and test your application before deploying it to Cloud 
Run.
With the source-based approach, you can build your source code with Buildpacks and 
deploy to Cloud Run.
You can use Cloud Code with popular IDEs to easily develop, deploy, and integrate 
your applications with Google Cloud.
You can also test your application locally with Cloud Code, the gcloud CLI, or with 
Docker before deploying to Cloud Run.

## Page 8

### [recovered_document] document: 564967
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564967
ID: `de75ae8a8e64ebbd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Service revisions
1
2
3
A service revision on Cloud Run is immutable.
Changing any service configuration settings 
results in the creation of a new revision.
You can split traffic between service revisions 
based on percentage of requests.
We also discussed how you deploy a service and manage service revisions on Cloud 
Run.
When you deploy a container image, Cloud Run creates a service revision. A service 
revision is immutable.
You learned that changing any configuration settings of your Cloud Run service 
results in the creation of a new revision. 
You can also split traffic between service revisions based on the percentage of 
requests received by the service.

## Page 9

Proprietary + Confidential
Integrating Google Cloud services
       Cloud Run
Service
1
2
Connect to supported Google Cloud services 
from your Cloud Run application with client 
libraries.
Connect to a Memorystore for Redis instance 
from your Cloud Run service with Serverless 
VPC Access.
Finally, we discussed how to integrate with supported Google Cloud services such as 
Pub/Sub from your Cloud Run application with client libraries.
And, how to connect to internal resources such as Memorystore from your Cloud Run 
service with Serverless VPC Access.

## Page 10

Proprietary + Confidential
What’s next?
Now that you’ve completed this course on Developing Applications with Cloud Run on 
Google Cloud, you might consider learning more about other services such as Google 
Kubernetes Engine, and about Service Orchestration and Choreography on Google 
Cloud.
Some of these courses are part of a set of courses and quests in the Cloud Developer 
learning path that you can subscribe to, and expand your knowledge and skills on 
Google Cloud.

