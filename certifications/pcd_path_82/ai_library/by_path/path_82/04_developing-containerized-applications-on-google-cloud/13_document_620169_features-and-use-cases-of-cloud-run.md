# Features and use cases of Cloud Run

- Module: Developing Containerized Applications on Google Cloud (`course_templates_530`)
- Submodule: `document_620169` (kind: `document`, order: 13)
- Chunks: 11 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620169

## [page] Introduction to Cloud Run and Google Kubernetes Engine - Features and use cases of Cloud Run | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `a1f9c0e05a4f820e` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Features and use cases of Cloud Run | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620169

Download document

Previous

Next

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `b9528bb6b36f0c1d` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Introduction to Cloud Run
02 Features and use cases of Cloud Run
Let’s now discuss some of the use cases for Cloud Run.

## Page 2

Proprietary + Confidential
Serving a REST API with Cloud Run
Web 
requests
Client
Cloud Run 
service
Persist data
 PostgreSQL
REST API
A common use case for Cloud Run is to deploy a service that provides a REST API. 
You can use the service to provide an API, a website, or a web application.
If required, you can connect the service to a database to persist data handled by the 
API or web application.

## Page 3

Proprietary + Confidential
An ecommerce site on Cloud Run
Web 
requests
Client
PostgreSQL
Redis
Third party API
Cloud CDN Google Cloud Armor Cloud Run Service
Ecommerce
website
Redis
Improve 
performance
Filter inbound 
traffic using 
content-based 
rules
You can build a more complex public website, for example, an e-commerce site on 
Cloud Run.
In this case, you could also:
● Enable Cloud CDN to improve performance,
● Add Google Cloud Armor to filter malicious inbound traffic using content-based 
policies.
In the backend, you can connect with a relational database, a Redis store for user 
sessions, and connect with third-party APIs.

## Page 4

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `173a236cf4ea8578` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Microservices on Cloud Run
Web 
requests
Client
Frontend 
Cloud Run 
service
Products
 Cloud Run 
service
Orders
Cloud Run 
service
Products 
Cloud SQL
Orders
Cloud SQL
Redis 
Memorystore
User 
sessions
Service communication
Direct request/response or asynchronous 
through a message broker
You can deploy and run an application that is composed of many microservices on 
Cloud Run.
Services on Cloud Run can communicate with each other using REST APIs or gRPC. 
Using Pub/Sub, you can send and receive asynchronous messages between services 
with guaranteed delivery. Pub/Sub is well integrated with Cloud Run using push 
subscriptions. Pub/Sub forwards and optionally authenticates messages as HTTP 
requests to the endpoint of your Cloud Run service.

## Page 5

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `00da4e75dca24a3b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Event processing on Cloud Run
    Cloud 
       Storage
    Cloud 
 Run
        Pub/Sub
VM
(w GPU) 
Upload 
scan Storage 
event
Publish 
message: 
Scan 
converted
Process medical scan and 
convert to modern format
Detect 
anomalies
   Cloud 
Run
Pub/Sub 
event
Pub/Sub 
event
     Label and
watermark
   Cloud 
      Storage
Cloud Run integrates with various Google Cloud services such as Cloud Storage, 
Cloud Build, Pub/Sub, Eventarc, and others that generate events from your cloud 
infrastructure.
This enables you to build event processing workflows with Cloud Run. The example of 
such a workflow is shown.
When an image of a medical scan is uploaded to Cloud Storage, a Cloud Run service 
is triggered to process the scanned image and convert it into a modern format. The 
service then pushes a message to Pub/Sub that triggers another Cloud Run service 
to label and watermark the converted image, and another VM application that detects 
anomalies in the scan data. Both services generate output that is stored back in 
Cloud Storage.

## Page 6

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `551466a3482c3344` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Scheduling a Cloud Run service with Cloud Scheduler
Web requests
on a schedule
Cloud 
Scheduler
Supports configurable retires
and authentication
Cloud Run 
Service
You can use Cloud Scheduler to securely trigger a Cloud Run service on a schedule. 
Cloud Scheduler is a fully-managed cron job scheduler.
Some examples of scheduled services include generating invoices, or rebuilding a 
search index.
The limitation of running a scheduled job in the container itself is that the lifetime of a 
container is only guaranteed while it’s handling requests. If you schedule tasks on a 
container to run later, the container might be shut down or stopped by the time the 
task has to run.  
Note that the Cloud Run service must complete its task within the configured request 
timeout.

## Page 7

Proprietary + Confidential
Design HA applications with Cloud Run
Automatic scaling of the number of 
containers to handle all incoming 
requests.
1
2
3
Incremental application updates, 
switching traffic gradually with easy 
rollback.
Load balancing across zones and regions.
Cloud Run helps you design applications that are highly available. To support high 
availability, Cloud Run provides:
● Incremental application updates
● Autoscaling
● Load Balancing across zones and regions
Let’s review these features in more detail.

## Page 8

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `df7b359002e9fa98` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Incremental application updates with service revisions
Clients
A service revision is immutable 
and consists of a container 
image and service configuration
Revision
Container
image
Service
configuration
Cloud Run service
Revisions
 Revision A
 Revision B   
 Revision C
Newest
Older
Requests 90%
10%
A common cause of service disruptions is often application updates, which affect the 
availability of your application.
On Cloud Run, each deployment of your container image to a service creates a new 
revision.
A service revision is immutable and cannot be modified. If you make a change to your 
application and deploy it, Cloud Run creates a new revision of your service.
A service revision consists of:
● Your container image, and 
● The service configuration that includes settings such as environment 
variables, memory limits, and other configuration values.
You can reduce the impact of request processing failures by splitting request traffic 
between the new and previous revisions of your service, by specifying the percentage 
of requests that should be sent to the new revision. This lets you roll back to a 
previous stable revision if there is a high rate of request failures, or gradually send 
100% of request traffic to the new revision.

## Page 9

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `eec46de87722ac72` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Automatic scaling with Cloud Run
Cloud Run service
Service 
Revision
Container
Container
Container here
Clients
Container
Container here
Requests
To maintain the capacity to handle incoming requests to your service, Cloud Run 
automatically increases the number of container instances of a service revision when 
necessary. This feature is known as autoscaling.
Requests to a service revision are distributed across the group of container instances.
● If all container instances are busy, Cloud Run adds additional instances.
● When demand decreases, Cloud Run stops sending traffic to some instances 
and shuts them down. 
● Note that a container instance can receive many requests at the same time. 
With the concurrency setting, you can set the maximum number of requests 
that can be sent in parallel to a given container instance.
In addition to the rate of incoming requests to your service, the number of container 
instances is impacted by:
● The CPU utilization of existing instances when they are processing requests 
(with a target of 60% of utilization).
● The maximum concurrency setting.
● The minimum and maximum number of container instances setting.

## Page 10

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `420ad127b9e71f71` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Regions and zones
Region
Cloud Run 
service
Zone A
Zone BContainer
Zone CContainer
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
ContainerContainer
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

## Page 11

Proprietary + Confidential
Global Load Balancing
Region us-central1
Region europe-west1
Global
External 
Application 
Load 
Balancer
Cloud Run
Cloud Run
Multi-regional 
or global 
database
Cloud Storage 
Firestore 
Spanner

Client in
North 
America
Client in
Europe
Cloud Run integrates with the Google Cloud global external Application Load 
Balancer, which lets you expose a single, global IP address in front of multiple, 
regional, Cloud Run services. 
The global external Application Load Balancer routes requests from a client to the 
region closest to them. In addition to improving application availability, the global 
external Application Load Balancer decreases latency for clients worldwide.

## Page 12

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `323b3be81e225fa8` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Application portability
A container image contains your 
application and everything that 
your application needs to run.
Containers are inherently portable 
and run in any container-based 
environment.
The Cloud Run platform is 
compatible with Knative, which 
implements the same container 
runtime contract as Cloud Run. 
1
2
3
Portability is important for application developers. Here are a couple of use cases 
where portability is important:
● The application needs to run in a geographical region where Google Cloud 
has no physical presence, and you’re required to run it there (for data 
sovereignty).
● The developer wants to avoid vendor lock-in.
Applications on Cloud Run are portable in two ways: 
● Cloud Run uses containers. You already learned that containers can run 
anywhere, which makes your application inherently portable.
● The Cloud Run platform is API-compatible with Knative, an open source 
project, enabling serverless applications to easily run in Kubernetes-based 
environments.

## Page 13

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `c3425104907017ad` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Considerations when using Cloud Run
● Autoscaling costs
● Scaling mismatch with downstream systems
● Workload migration
There are some aspects of running your applications on Cloud Run which you should 
consider:
● If you deploy a service that scales up to many container instances, you will 
incur costs for running those containers. To limit the number of instances 
during autoscaling, you can set the maximum number of container instances 
for your Cloud Run service.
● If your Cloud Run service scales up to many container instances in a short 
period of time, your downstream systems might not be able to handle the 
additional traffic load. You’ll need to understand the throughput capacity of 
those downstream systems when configuring your Cloud Run service.
● As part of your application modernization strategy, you’ll need to create a 
migration plan and use tools to migrate VM-based workloads into containers 
that will run on Cloud Run or Google Kubernetes Engine.

## Page 14

## [recovered_document] document: 620169
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `bdd7c62bdba58aa0` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
1
2
3
4
Cloud Run runs and autoscales your 
application on-demand.
Use Cloud Run for applications that serve 
web requests, including microservices, event 
processing workﬂows, and scheduled tasks.
Automatic scaling, incremental application 
updates, and built-in load balancing help you 
build highly available applications.
Cloud Run is designed to make developers 
more productive.
In summary:
● Cloud Run runs and autoscales your application on-demand.
● Use Cloud Run for applications that serve web requests, including 
microservices, event processing workflows, and scheduled tasks or jobs.
● Automatic scaling, incremental application updates, and built-in load balancing 
help you build highly available applications.
● Cloud Run is designed to make developers more productive.

