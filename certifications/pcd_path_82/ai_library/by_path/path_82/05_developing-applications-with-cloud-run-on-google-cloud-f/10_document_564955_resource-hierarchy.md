# Resource hierarchy

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `document_564955` (kind: `document`, order: 10)
- Chunks: 4 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/559/documents/564955

## [page] Service identity and authentication - Resource hierarchy | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/559/documents/564955
ID: `296fbe2ad113b30a` | Provenance: `extracted_page`

# Service identity and authentication - Resource hierarchy | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/559/documents/564955

Download document

Previous

Next

## [recovered_document] document: 564955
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

## [recovered_document] document: 564955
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

## [recovered_document] document: 564955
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

