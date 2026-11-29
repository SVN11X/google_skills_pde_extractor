# Resource model

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `document_564948` (kind: `document`, order: 3)
- Chunks: 5 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564948

## [page] Fundamentals of Cloud Run - Resource model | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564948
ID: `0d66112327c05e30` | Provenance: `extracted_page`

# Fundamentals of Cloud Run - Resource model | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564948

Download document

Previous

Next

## [recovered_document] document: 564948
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

## [recovered_document] document: 564948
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

## [recovered_document] document: 564948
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

## [recovered_document] document: 564948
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

