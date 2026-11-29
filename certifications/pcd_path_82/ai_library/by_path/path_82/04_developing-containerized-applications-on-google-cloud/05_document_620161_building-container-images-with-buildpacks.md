# Building container images with Buildpacks

- Module: Developing Containerized Applications on Google Cloud (`course_templates_530`)
- Submodule: `document_620161` (kind: `document`, order: 5)
- Chunks: 6 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620161

## [page] Introduction to containers - Building container images with Buildpacks | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `846530074e71d0a9` | Provenance: `extracted_page`

# Introduction to containers - Building container images with Buildpacks | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620161

Download document

Previous

Next

## [recovered_document] document: 620161
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `19888b792f91dd45` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Containers and container images
02 Building container images with Docker
03 Building container images with Buildpacks
Let’s discuss how you can create container images with Buildpacks.

## Page 2

Proprietary + Confidential
Buildpacks
Deploy to Cloud Run
Source code
Container image
Buildpacks
Application
Buildpacks are a way to turn source code into a container image without writing a 
Dockerfile.
Buildpacks provide developers with a convenient way to work with container images, 
without thinking about the complexities that come with building them. 
You can create your own Buildpacks, or use those provided by multiple vendors.
Buildpacks are built into Cloud Run to enable a source-based deployment workflow.

## Page 3

## [recovered_document] document: 620161
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `9e1ab35478fb39c0` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Builders
Buildpack
Builder
Python 
source code
Node.js 
source code
Go 
source code
Java 
source code
Container image
Container image
Container image
Container image
Buildpacks are distributed and executed in OCI images called builders. Each builder 
can have one or more buildpacks.
OCI stands for the Open Container Initiative, a Linux Foundation project that was 
started in 2015 to design open standards for operating-system-level virtualization of 
Linux containers.
A builder turns your source code into a container image. The buildpacks do the actual 
work to build and package the container image.
Builders can support source code written in multiple languages. In this example, the 
builder can build and package a Python, Node.js, Go, and a Java application into a 
container image. 
If a builder starts to process a source directory, it executes two phases of a buildpack:
1. The detect phase
The detect phase runs against your source code to determine if a buildpack is 
applicable or not. Once a buildpack is detected to be applicable, the builder 
proceeds to the build phase. If detection fails, the build phase for a specific 
buildpack is skipped.
For example, to pass the detect phase:
a. A Python buildpack may look for a requirements.txt or a setup.py file.
b. A Node buildpack may look for a package-lock.json file.

## Page 4

## [recovered_document] document: 620161
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `fcb65ecd146ed93f` | Provenance: `recovered_local_resource`

1. The build phase: 
The build phase runs against your source code to set up the build-time and 
run-time environment, download dependencies and compile your source code 
(if needed), and set appropriate entry point and startup scripts. 
For example:
a. A Python buildpack may run pip install -r requirements.txt if it detected 
a requirements.txt file.
b. A Node buildpack may run npm install if it detected a package-lock.json 
file.

## Page 5

Proprietary + Confidential
Builders
Install Node.js
Run npm install
After detection, some 
buildpacks activate
and build, while others 
do not.
Set container 
conﬁguration
Builder
Node.js 
source code Container image
Let’s look at an example.
After the builder runs the detect phase, suitable buildpacks activate and perform a 
build, while others do not. 
In this example, three buildpacks activate to build a directory with a Node.js project.
1. One buildpack installs the Node.js runtime.
2. Another buildpack runs npm install.
3. The final buildpack configures the resulting image to start the Node.js runtime.
The result is a container image that you can deploy to Cloud Run or run with Docker 
locally.

## Page 6

## [recovered_document] document: 620161
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `1fe4473755783f7c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Pack
Shell
Container image
Build and 
packageSource code
$: pack build 
--builder gcr.io/buildpacks/builder:v1 
--path ./source-dir 
sample-app
Pack is a command line tool. It needs a builder to turn a 
source directory into a container image.
As a developer, it’s easy to use Buildpacks.
With the command line tool “pack”, you can use a builder to turn source code into a 
container image. 
Pack is a tool that is maintained by the Cloud Native Buildpacks project to support the 
use of buildpacks.
The example shows how to use pack to build a source directory using the Google 
Cloud’s buildpacks builder that’s built into Cloud Run.
By running this command on your local machine, you can reproduce the container 
image in a similar manner as Cloud Run does in Google Cloud.
For more information on using Google Cloud’s buildpacks, view the documentation.

## Page 7

Proprietary + Confidential
Choice of builders
Google Cloud’s buildpacks
Paketo Buildpacks Heroku Buildpacks
The command-line tool pack can work with all of them.
Pack
There are many projects that use the buildpacks standard to create their own 
builders. You can choose to use a builder from any of these projects.
Some examples are: 
Paketo Buildpacks: This is a Cloud Foundry Foundation project, which is dedicated to 
maintaining vendor-neutral governance. 
Heroku Buildpacks: Heroku is a well known platform as a service product that makes 
it easy to build cloud native applications.
Regardless of what buildpack you use to build your container image - Cloud Run can 
run it. 
Google Cloud’s buildpacks are built into Cloud Run.

## Page 8

## [recovered_document] document: 620161
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `98c741337a36459d` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Google Cloud’s buildpacks
● The builder is used internally by App 
Engine, Cloud Functions, and Cloud Run.
● The builder supports Go, Java, Node.js, 
Python, and .NET Core.
● The project is open source.
● Source code deployed to Cloud Run is 
built with Google Cloud’s buildpacks.
Google Cloud’s buildpacks are used internally by App Engine, Cloud Functions, and 
Cloud Run.
The Google Cloud’s buildpacks builder supports applications written in Go, Java, 
Node.js, Python, and .NET Core. 
You can deploy source code, and container images to Cloud Run. Cloud Run builds 
source code with Google Cloud’s buildpacks.
Google Cloud’s buildpacks are optimized for security, speed, and reusability.
github.com/GoogleCloudPlatform/buildpacks

## Page 9

Proprietary + Confidential
Remember
Buildpacks are a way to create a container 
image from source code without writing a 
Dockerfile.
Buildpacks are distributed and executed in 
OCI images called builders. Each builder can 
have one or more buildpacks.
Builders can support source code written in 
multiple languages.
Use the command line tool pack with a 
builder to turn source code into a container 
image.
1
2
3
4
Here’s what’s important to remember about building container images with 
Buildpacks: 
● Buildpacks are a way to turn source code into a container image without 
writing a Dockerfile.
● Buildpacks are distributed and executed in OCI images called builders. Each 
builder can have one or more buildpacks.
● Builders can support source code written in multiple languages.
● With the command line tool “pack”, you can use a builder to turn source code 
into a container image.

