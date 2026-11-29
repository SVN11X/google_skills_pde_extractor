# Principle of least privilege

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `document_564956` (kind: `document`, order: 11)
- Chunks: 5 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564956

## [page] Service identity and authentication - Principle of least privilege | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564956
ID: `8b1e45ec33fbc2ab` | Provenance: `extracted_page`

# Service identity and authentication - Principle of least privilege | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564956

Download document

Previous

Next

## [recovered_document] document: 564956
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

## [recovered_document] document: 564956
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

## [recovered_document] document: 564956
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

## [recovered_document] document: 564956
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

