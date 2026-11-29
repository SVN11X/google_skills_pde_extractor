# Service accounts and identity

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `document_564954` (kind: `document`, order: 9)
- Chunks: 9 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564954

## [page] Service identity and authentication - Service accounts and identity | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564954
ID: `ba49bf4899b410bf` | Provenance: `extracted_page`

# Service identity and authentication - Service accounts and identity | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564954

Download document

Previous

Next

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

## [recovered_document] document: 564954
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

