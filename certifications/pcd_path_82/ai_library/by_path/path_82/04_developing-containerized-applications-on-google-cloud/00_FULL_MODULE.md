# 04. Developing Containerized Applications on Google Cloud

- Path: `82` | Module ID: `course_templates_530`
- Submodules: 19 | Total chunks: 126

## Tabla de contenidos

- 00. Developing Containerized Applications on Google Cloud (`overview`, 1 chunks)
- 01. Course Introduction (`document`, 3 chunks)
- 02. Containers and container images (`document`, 10 chunks)
- 03. Building container images with Docker (`document`, 7 chunks)
- 04. Creating and Running Docker Containers (`lab`, 14 chunks)
- 05. Building container images with Buildpacks (`document`, 6 chunks)
- 06. Creating a Containerized Application with Buildpacks (`lab`, 8 chunks)
- 07. Continuous integration and delivery tools (`document`, 13 chunks)
- 08. Best Practices (`document`, 11 chunks)
- 09. Quiz (`quiz`, 1 chunks)
- 10. Module review (`document`, 2 chunks)
- 11. Introduction to Cloud Run (`document`, 6 chunks)
- 12. Deploying a Containerized Application on Cloud Run (`lab`, 10 chunks)
- 13. Features and use cases of Cloud Run (`document`, 11 chunks)
- 14. Introduction to Google Kubernetes Engine (`document`, 11 chunks)
- 15. Container-Optimized OS (`document`, 4 chunks)
- 16. Quiz (`quiz`, 1 chunks)
- 17. Module review (`document`, 3 chunks)
- 18. Course review (`document`, 4 chunks)

## 00. Developing Containerized Applications on Google Cloud (`overview`)
Sources: https://partner.skills.google/paths/82/course_templates/530

### [page] Developing Containerized Applications on Google Cloud
Source: https://partner.skills.google/paths/82/course_templates/530
ID: `5547070fe557a48d` | Provenance: `extracted_page`

# Developing Containerized Applications on Google Cloud

Origen: https://partner.skills.google/paths/82/course_templates/530

Course

# Developing Containerized Applications on Google Cloud

5 hours

Introductory

Updated 9 months ago

Start

48

In this course, you learn about containers and how to build, and package container images. The content in this course includes best practices for creating and securing containers, and provides an introduction to Cloud Run and Google Kubernetes Engine for application developers.

Earn a badge today!

## 01. Course Introduction (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620157

### [page] Course introduction - Course Introduction | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620157
ID: `a5c3a99c155fc749` | Provenance: `extracted_page`

# Course introduction - Course Introduction | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620157

Download document

Previous

Next

### [recovered_document] document: 620157
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620157
ID: `136a1e3d009277c4` | Provenance: `recovered_local_resource`

## Page 1

Developing Containerized 
Applications on Google Cloud

## Page 2

Containerization helps development teams move quickly, deploy applications 
efficiently, and operate at scale.

## Page 3

Developing 
Containerized 
Applications on 
Google Cloud
In the Developing Containerized Applications on Google Cloud course, learn about 
containers and how to build and package container images. In addition, this course 
provides an introduction to Cloud Run and Google Kubernetes Engine, two platforms 
for running containerized applications on Google Cloud.

## Page 4

Application Developers
Google 
Kubernetes 
Engine
Cloud 
Run
Cloud 
Build
This course was designed for application developers who want to learn how to build 
and run containerized applications using tools and services on Google Cloud.

## Page 5

Google Cloud console
gCloud CLI 
It is recommended that you have 
knowledge of:
Node.js or Python
HTTP and HTTP client tools
Before taking this course, it is recommended that you have knowledge of the Google 
Cloud console, gcloud CLI, and basic programming experience in Node.js or Python.
In addition, it is recommended that you have an understanding of HTTP, and 
experience with using HTTP client tools.

## Page 6

Learning Objective #01
Define containers and container 
images.
Through a series of reading materials and labs, you learn to define containers and 
container images.

## Page 7

Learning Objective #02
Build and package applications into 
container images.
Build and package applications into container images.

## Page 8

Learning Objective #03
Identify best practices that are used to 
create, test, and secure containers.
Identify best practices that are used to create, test, and secure containers.

## Page 9

### [recovered_document] document: 620157
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620157
ID: `0bf076638d31390e` | Provenance: `recovered_local_resource`

Learning Objective #04
Understand the basics of Cloud Run 
and Google Kubernetes Engine.
And understand the basics of Cloud Run and Google Kubernetes Engine.

## Page 10

Let’s get started!

## 02. Containers and container images (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620158

### [page] Introduction to containers - Containers and container images | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `8aefdaa7985b747b` | Provenance: `extracted_page`

# Introduction to containers - Containers and container images | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620158

Download document

Previous

Next

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `9d875ce8f0d56e08` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
01
Introduction to
containers
In this module, we introduce containers and container images, discuss some of their 
features, and how to build and run them.
You also do a couple of labs in which you build containers with Docker and Google 
Cloud’s buildpacks.

## Page 2

Proprietary + Confidential
Agenda
01 Containers and container images
Let’s first discuss what are containers and container images.

## Page 3

Proprietary + Confidential
What is a Container?
A container is a package of:
● Application code
● Dependencies
○ Programming language runtimes
○ Software libraries
A container is a package of your application code together with dependencies such as 
specific versions of programming language runtimes and libraries that are required to 
run your software services.

## Page 4

Proprietary + Confidential
Container image
Container image
Application
An archive with ﬁles
A container image represents a template that defines how a container instance will be 
realized at runtime.
A container image packages your application along with everything your application 
needs to run. 
For example, in a container image for a Java application, your application is packaged 
together with the appropriate Java Virtual Machine.

## Page 5

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `eaed50079a8fb1cf` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container image - archive of files
System library
Program
Source ﬁles
Resources (html ﬁles, images, data)
Container image
lib
exe
src
dataVM
exelib src
exe data data
Application
An archive with ﬁles
Practically, a container image is an archive with files that contains everything your 
application needs to run. 
A container image includes system libraries, executable programs, and resources, 
such as (but not limited to) html files, images, binary blobs, and your application 
source files. 
A container image can contain programs written in any programming language, for 
example Java, Python, JavaScript, PHP, or Go. It can include any binary dependency 
that you need. 
This packaging turns your code and resources into something that you can store, 
download, and send somewhere else.

## Page 6

Proprietary + Confidential
Container - runtime instance
Container image
VM
exelib src
exe data data
Application
Container
ProcessProcess
Run
When you run a container image, you execute one of the programs inside the 
container image. 
For example, if your container image contains a Java application, the program you 
execute is the Java Virtual Machine. 
A container represents the running processes of your application and only exists at 
runtime. If there are no running processes, there is no container.

## Page 7

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `6905721bea3468cd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container - file system and network stack
Container image
Container
ProcessProcess
Application
Container
ﬁle system
Networking
ve1
Run program
Copy ﬁles
Network stack
Virtual ethernet 
interface with 
local IP
Root mount point
Two other relevant things happen when a container runs: 
● The contents of the container image are used to seed a private file system for 
the container. (All files that the processes of your application see)
● The processes in the container have access to a virtual network interface with 
a local IP, so your application can bind to this interface and start listening on a 
port for incoming traffic.

## Page 8

Proprietary + Confidential
Remember
A container image is an archive with files.
A container image includes your 
application and everything that the 
application needs to run.
A container is a runtime instance of a 
container image.
1
2
3
Here are a few things to remember:
● A container image is an archive with files: it includes executables, system 
libraries, data files, and more. 
● A container image is self-contained. Everything that your application needs to 
run is inside the container image. If your application is a Node.js application, 
for example, your source files are in the image along with the Node.js runtime. 
● A container is a runtime instance of a container image and represents the 
running processes of your container.

## Page 9

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `47b588b7a5bcb63e` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Running containers
Run anywhere
Container image
Application
Google Cloud
Compute Engine
Cloud Run
Kubernetes
Local machine
Docker
Podman
After your application is packaged into a container image, you can run it anywhere. 
On Google Cloud, you can run containers on a Compute Engine in a virtual machine, 
or on a Kubernetes cluster, or on Cloud Run. On your local machine, you can use the 
Docker or Podman container runtimes. 
Docker is an open platform for developing, and running container-based applications.
Podman is an open source Linux tool that is used to build, and run applications using 
containers that are based on the Open Containers Initiative (OCI).
We discuss Cloud Run in more detail later in this course.

## Page 10

Proprietary + Confidential
Container images are archives
Container image
exelib src
exe data data
Application
exe lib
exe
exe
datalib
An archive with files
Your application
Everything your 
application needs 
to run
Container images 
hold applications 
and everything that 
they need to run.
As mentioned previously, a container image is an archive with files that includes your 
application and everything it needs to run. 
To discover the different types of files that you might find in a container image, let’s 
look at a very simple example application.

## Page 11

Proprietary + Confidential
Sample web application
Source Code
sample-app
package.json
server.js
index.html
What does this web 
application need to run?
Here’s a minimal Node.js sample web application. 
The application is made up of three files: server.js, package.json, and index.html. 
To learn what you need to run the application, let’s review the content in these files.

## Page 12

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `54c3084726d4b151` | Provenance: `recovered_local_resource`

Proprietary + Confidential
server.js file
const express = require (‘express’);
const app = express(); 
app.get(‘/’, (req, res) => { 
res.sendFile(_dirname + ‘/index.html’) 
});
app.listen (process.env.PORT || 8080); 
Library dependency
Responding to an 
HTTP request
Starting an 
HTTP server
server.js
The server.js file is the main file of the web application.
It refers to a library or module dependency (express), which is a web application 
framework for Node.js.
The Express module is used to create an endpoint that returns the contents of the 
index.html file. The app starts to listen for requests on port 8080.

## Page 13

Proprietary + Confidential
package.json file
package.json
 {
"name": "sample-node",
"Version": "0.0.1", 
"Dependencies": { 
 "express": "4.17.1" 
},
"scripts": { 
 "start": "node server.js" 
},
"Engines": { 
 "node": "12.11.0"
}
}
Library dependency
Starting the app
Required runtime
The package.json file is read by the tool npm (the Node.js package manager) to 
install dependencies. 
In addition to the application name and version, the package.json specifies the:
● Library dependency: which is the express module, with the exact version 
number, so that npm knows which version to download and install.  
● Start command: that instructs how to run the application with the node 
executable.
● Required Node.js runtime: that specifies the version of Node.js to use.

## Page 14

Proprietary + Confidential
index.html file
<html>
 <head>
   <title>HTML Test</title>
 </head>
 <body>
   <p><strong>Hello World!</strong></p>
 </body>
</html>
index.html
The index.html is a static HTML file that is returned by the web application on an 
HTTP request.

## Page 15

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `02a1d0b1d424c079` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Node.js web application
The application and everything it needs to run
Runtime Node.js
Library dependencies Installed with NPM
Source code JavaScript Static assets HTML, CSS, images
Conﬁguration Start “node server.js”
To summarize, this sample application requires these five components to run the 
application: 
● The runtime 
● Dependencies, which you need to install before you can run the app.
● The source code (javascript files),
● The index.html file (or static assets in general). In reality, you’re likely to have 
images, CSS files, and more HTML files. 
● Configuration, that includes a way to start the application. In this example, it’s 
“node server.js”, but it can also be more complicated.

## Page 16

Proprietary + Confidential
Python web application
The application and everything it needs to run
Runtime
Library dependencies Installed with pip
Source code Python Static assets HTML, CSS, images
Conﬁguration Start “python server.py”
Python
Most web applications written in Python have similar requirements.
Python is an interpreted language, so you need a runtime (Python) to run it. 
In Python applications, you specify dependencies with a requirements.txt file, and you 
usually install dependencies using the package manager pip. 
Your source code will be Python files, and the command to start your application is 
“python server.py” or something similar.

## Page 17

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `790eba85620b0303` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Java application
The application and everything it needs to run
Source code
Runtime Java Virtual Machine
Library dependencies Installed with Maven or Gradle
Java
Static assets HTML, CSS, images
Conﬁguration Start “java -jar app.jar”
Binaries Java class ﬁles
Compile
An application written in Java needs to be compiled first.
The source code is no longer required to run the application, but the compiled 
binaries are. You’ll need to compile the sources first.

## Page 18

Proprietary + Confidential
Go application
The application and everything it needs to run
Compile
Binaries Program ﬁles
Source code Library dependencies Go ﬁles Install with “go get”
Static assets HTML, CSS, images
Conﬁguration Run program
When building an application in Go, you install dependencies and compile them 
together with the source code to a binary.
You can also choose to embed the assets into the binary.

## Page 19

Proprietary + Confidential
Applications with system dependencies
System dependencies
Examples:
● A headless browser to turn html into a pdf
● Tools (curl, tar, zip)
● Additional system fonts 
● ImageMagick to process images
● OpenOffice to convert document formats
Some applications have dependencies on system tools that can’t be expressed as an 
application library dependency. 
Some application examples include:
● A headless browser
● Tools that you might want to use to download or process files
● Additional system fonts
● ImageMagick (a suite of open source programs that can be used to convert 
images from one format to another, and process them)
In development, you might also need additional tools to aid in debugging.

## Page 20

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `e5ed20a7c2930f16` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container image
The application and everything it needs to run
 System dependencies
Runtime
Configuration
Library dependencies
Source code Binaries Static assets
Container 
image
To summarize, the types of files you might need to run your application and be 
included in a container image are: 
● System packages
● A runtime
● Library dependencies
● Source code
● Binaries
● Static assets
● Configuration
Your application might not need everything on this list. Sometimes you might just have 
a single binary.
The last item is the container configuration. The container configuration details how to 
turn a container image into a container—a running process.
In the previous examples, the command needed to run the application was specified 
as ‘configuration,’ which is usually an important component. But there’s more!

## Page 21

Proprietary + Confidential
Container configuration
System packages
Runtime
Configuration
Dependencies
Source code Binaries Static assets How to start 
which program
1. Entrypoint “node server.js” 2. Environment variables
4. Working directory3. User
The command to be run when a container is started is called the entrypoint. Some 
other important settings are:
● Environment variables, which are used to pass configuration settings to your 
application.
● A working directory 
● The user to run the program with.
It’s important to set the user. If not set, the root user (or system administrator) is used 
as the default, which is not a best practice for security reasons.
When you start the container, you can override the values of application arguments 
and environment variables.

## Page 22

### [recovered_document] document: 620158
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `8badc81e23d87370` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
A container image contains your 
application and everything that your 
application needs to run.
A minimal container image has only one 
program file and a command to run it.
Some programming languages need a 
runtime (Java, Python, Node.js).
Your application might need additional 
system dependencies to work.
1
2
3
4
Here’s what’s important to remember about container images. 
A container image is a package which can include an entire runtime, source code, 
binaries, library dependencies, assets, and container configuration that specifies what 
program to start and how.
A minimal container image has only one program file and a command to run it.
Your application might need additional system dependencies to work that are also 
included in the image.
The container image is a self-contained package with your application and everything 
that it needs to run.

## 03. Building container images with Docker (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620159

### [page] Introduction to containers - Building container images with Docker | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `3a77387a681ae3b7` | Provenance: `extracted_page`

# Introduction to containers - Building container images with Docker | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620159

Download document

Previous

Next

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `ab88ee670e3a7936` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Containers and container images
02 Building container images with Docker
Now that you have an understanding of what a container image is, let’s discuss how 
to build and package an application into a container image.

## Page 2

Proprietary + Confidential
Build and package your application
Build and 
package
Install system dependencies
Install runtime
Package files into the container image
Download library dependencies
Compile binaries
Set container configuration
Container image
Source code
To build and package your application into a container image, perform these steps:
● Install any system dependencies (if your application depends on them).
● Install a runtime (for example Node.js or Python).
● Download your application’s dependencies (npm install, go get, pip install, or 
invoking your package manager of choice).
● Compile the binaries (or process / bundle the source code).
● Package the files into the image.
● Set the container configuration.

## Page 3

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `75a1310723dc3c9b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Docker and Buildpacks
Container image
Docker
Buildpacks
Dockerfile
Buildpacks handle it for you
Build and 
package
Using a script
On auto-pilot
Source code
Docker is an open platform that enables you to package and run applications in 
containers. It provides the tools to manage the lifecycle of your containers, from 
development and packaging to deployment.
Docker lets you express the application build process using a script, called a 
Dockerfile. Dockerfiles provide a low-level approach that offers flexibility at the cost of 
complexity.
The Dockerfile is a manifest that details how to turn your source code into a container 
image.
Buildpacks are another approach for building container images. They are different 
from Docker, and provide a convenient approach to building container images by 
using heuristics to build and package the source code. We also discuss how to use 
buildpacks in this module.

## Page 4

Proprietary + Confidential
Docker Build
Source code
Dockerfile
Container imageDocker Build
Let’s first dive into Docker. Docker is a container engine—you can use it to run 
containers on your local machine. You can also use it to build container images. 
Docker Build is a set of features and tools in Docker that enable you to build and 
package your applications into container images.
Docker Build takes your source code and a Dockerfile. You express the building and 
packaging of your source code using a set of instructions in the Dockerfile.

## Page 5

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `488ee23f60a38e5f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Sample Dockerfile
RUN npm install –production
FROM docker.io/library/node:16 AS build
WORKDIR /app
CMD [ "node", "server.js" ]
Dockerfile
COPY * /app
Here’s an example of a Dockerfile that builds a sample Node.js application into a 
container image. 
The instructions in the Dockerfile:
● Starts from a Node.js base image.
● Creates the application directory in the container file system.
● Copies the source code and other files to the container image.
● Installs the application dependencies excluding any devDependencies listed in 
the package.json file.
● Sets configuration to run the application when it starts. (node server.js)

## Page 6

Proprietary + Confidential
Dockerfile instructions
Container imageInstructions
Files
Copy ﬁles
Download a base image
Conﬁgure the image to start
Build the application
Conﬁguration
To understand how this works, it’s important to realize that with Docker you build your 
application inside the container image. 
You start with putting a container image on a stage, and every Dockerfile instruction 
changes that staged container image.
The general process is: 
● Start with a base image, which contains tooling to build your application. 
● Pull your source code and other required files into the container image.
● To build your application, run a program to update files in the image.
● Configure the image to start your application. 
Dockerfiles combine the building and packaging of a container image into a single 
process.

## Page 7

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `faeac6d4c58a96c7` | Provenance: `recovered_local_resource`

Proprietary + Confidential
The FROM instruction
Stage
Container image
Files
Container
conﬁguration
Registry (docker.io)
Download a container image
A base image comes 
pre-installed with tools that you 
need to build and run software.
Next instructions 
change the image
on this stage
Node
FROM
The FROM instruction downloads a base image from a registry and puts that on the 
stage, to be modified by subsequent instructions. 
Examples of base images are: 
● golang (it has tools to build go programs)
● nodejs (it has tools to install and build node programs)

## Page 8

Proprietary + Confidential
The COPY instruction
Stage
Container image
Files
Copy files
Docker calls this 
“Build context”
Source code
COPY
Container
conﬁguration
The COPY instruction pulls in source code. Docker has the concept of a “build 
context,” which is the set of files in the source code directory.
Use it to bring source code into the staged image that you’ve just downloaded with 
the FROM instruction.

## Page 9

Proprietary + Confidential
The RUN instruction
Stage
Container image
Files
Run program
ProcessProcess
Update ﬁles
RUN
Container
conﬁguration
The RUN instruction lets you run a program from the image, on the image. This 
means:
● The program file that you execute needs to be present in the container image.
● The only files accessible to the program are those that exist on the container 
image.
Examples of tasks that RUN is used for, include:
● Installing another system package that you need to build your application.
● Downloading library dependencies.
● Compiling your source code into binaries.

## Page 10

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `935b86afd0012c3b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Other instructions
Stage
Container image
Container configuration 
specifies how to start an 
image as a container.
Instructions that change 
container configuration 
include ENV, 
ENTRYPOINT, and USER.
 Container
conﬁguration
Finally, container configuration tells the container runtime (such as Docker, or Cloud 
Run), what program file to start from the container image, and with what parameters. 
There are several instructions that can change the container configuration. Examples 
include: 
ENTRYPOINT: points to the program file to start and run the container as an 
executable.
CMD: provides defaults for an executing container, that includes the command to run 
when the container is started. If the executable command is not specified, then the 
ENTRYPOINT instruction is required.
ENV: is used to set environment variables. 
WORKDIR: sets the working directory of the program.
USER: sets the user to use when starting the program.
A full reference of all Dockerfile instructions can be found here: 
https://docs.docker.com/engine/reference/builder/

## Page 11

### [recovered_document] document: 620159
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620159
ID: `d4babcd63321836c` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
The FROM instruction downloads a base
image to start from.
The COPY instruction pulls in files from the 
build context.
The RUN instruction lets you run a program 
from the container image, to update files.
Other instructions change the container
configuration.
1
2
3
4
Here’s what’s important to remember about Dockerfile instructions: 
You start with putting a container image on a stage, and every Dockerfile instruction 
changes that staged container image.
● The FROM instruction downloads a base image to start from. A base image 
can be ‘golang’ for example, and includes tools you need to build and run your 
software. 
● The COPY instruction pulls in files from the build context, which is usually the 
directory that contains the Dockerfile. 
● The RUN instruction lets you run a program from the container image, to 
change files in the image. 
● Other instructions change the container configuration, which points out which 
program file to start, and how.

## 04. Creating and Running Docker Containers (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/530/labs/620160

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `b56e269288855ea0` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/530/labs/620160

#### Checkpoints

Build a container image

Check my progress

/ 40

Modify the container and rebuild a container image

Check my progress

/ 20

Publishing a container image

Check my progress

/ 40

Build a container image

Check my progress

/ 40

Modify the container and rebuild a container image

Check my progress

/ 20

Publishing a container image

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Docker is an open platform for developing, shipping, and running applications in containers. Docker helps you build, test, and deploy code faster, and it shortens the cycle between developing and running code. Docker does this by combining kernel containerization features with workflows and tooling that helps you manage and deploy your applications.

Docker lets you express the application build process by using a script, called a Dockerfile. Dockerfiles provide a low-level approach that offers flexibility at the cost of complexity. The Dockerfile is a manifest that details how to turn your source code into a container image.

Docker containers can be directly used in Cloud Run and Kubernetes, which allows them to be run on these platforms with ease. After learning the essentials of Docker, you will have the skill set to start developing containerized applications.

## Objectives

In this lab, you learn how to:

- Build, run, and debug Docker containers.
- Push Docker images to Artifact Registry, Google Cloud's container image repository.
- Pull Docker images from Artifact Registry.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `1d48659c3b754762` | Provenance: `extracted_page`

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `9f168ef7a4c272e9` | Provenance: `extracted_page`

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

## Task 1. Set up your environment

You execute the shell commands in this lab in a separate VM that has been pre-provisioned for the lab.

1. To start an SSH session on the VM, in **Cloud Shell**, execute the following command:

gcloud compute ssh lab-vm --zone={{{project\_0.default\_zone| Zone}}}
2. When prompted, type **Y** to continue.
3. For the passphrase, type **Enter** to not use any.
4. Type **Enter** again.
5. Grant permissions to the student user on the socket used by Docker:

sudo chmod 666 /var/run/docker.sock
6. To set your Project ID and region environment variables, run the following commands:

PROJECT\_ID={{{project\_0.project\_id| Project}}}
   REGION={{{project\_0.default\_region| Region}}}
   Ensure that you run all the lab commands in the tasks below in the SSH session in Cloud Shell.

## Task 2. Build a container image

In this task, you create a Docker container image by using a Dockerfile.

### Create a Dockerfile

1. Create a test directory and change to it:

mkdir test && cd test
2. Create the `Dockerfile`:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `8315982e34666934` | Provenance: `extracted_page`

cat > Dockerfile <<EOF
   # Use an official Node runtime as the parent image
   FROM node:lts
   # Set the working directory in the container to /app
   WORKDIR /app
   # Copy the current directory contents into the container at /app
   COPY . /app
   # Make the container's port 80 available to the outside world
   EXPOSE 80
   # Run app.js using node when the container launches
   CMD ["node", "app.js"]
   EOF
   **Note:** In this step, you assemble the container image by first selecting a parent or base image.

This is specified with the *FROM* instruction and the official Docker image for Node version lts (long term support).

The *WORKDIR* instruction sets the working directory in the container for any additional instructions that follow in the Dockerfile. For this lab, we use the /app directory as the container's working directory.

The *COPY* instruction copies directories or files from the source location to the destination path of the container image file system. Here, we copy files from the current directory to /app.

The *EXPOSE* instruction exposes the container's port so that it accepts connections on that port, which in this lab is port 80.

Finally, the *CMD* instruction provides the node command to execute the application in the running container.

### Develop your application

Next, you write the code for your Node.js application. This application is a simple HTTP server that listens for requests on port 80, and responds with a static message.

1. Create the app.js file with your application source code:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `ce8b298db0e8f02a` | Provenance: `extracted_page`

cat > app.js <<EOF
   const http = require('http');
   const hostname = '0.0.0.0';
   const port = 80;
   const server = http.createServer((req, res) => {
   res.statusCode = 200;
   res.setHeader('Content-Type', 'text/plain');
   res.end('Welcome to your first Docker container!\n');
   });
   server.listen(port, hostname, () => {
   console.log('Server running at http://%s:%s/', hostname, port);
   });
   process.on('SIGINT', function() {
   console.log('Caught interrupt signal and will exit');
   process.exit();
   });
   EOF
   **Note:** The application also implements the SIGINT handler function to log a message and exit gracefully when the container is stopped.
2. Verify the contents of the application source file:

cat app.js

### Build the container image

In this subtask, you build the container image from the Dockerfile by using the `docker build` command.

1. Run the `docker build` command:

docker build -t my-app:0.1 .

A partial command output is below:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `03427671958017b1` | Provenance: `extracted_page`

=> [internal] load dockerignore
   => => transferring context: 2B
   => [internal] load build definition from Dockerfile
   => => transferring dockerfile: 394B
   => [internal] load metadata for docker.io/library/node:lts
   => [1/3] FROM docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => => resolve docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => => sha256:b7483c70b94e9fbb68e91d64456ee147d120488f876d69efeae815ba164e8b54 2.21kB / 2.21kB
   ...
   ...
   => [internal] load build context
   => => transferring context: 912B
   => [2/3] WORKDIR /app
   => [3/3] COPY . /app
   => exporting to image
   => => exporting layers
   => => writing image sha256:8cf51a1aba351cf505cd6d8eefa966b
   => => naming to docker.io/library/my-app:0.1
   **Note:** This command builds the container image from the instructions in the Dockerfile in the current directory and tags the resulting image with the specified name and version. Google recommends to specify a tag to distinguish newer image versions from older ones.
2. View the list of images that were built:

docker images

REPOSITORY TAG IMAGE ID CREATED SIZE
   my-app 0.1 8cf51a1aba35 10 minutes ago 997MB
   **Note:** The command lists the base *node* image and the *my-app* image that you built. The size of the image is relatively small compared to other virtual machine images.
   **Note:** It can take up to **5** minutes after the image is built for this objective to be verified. If you don't receive a score right away, wait a few minutes and click **Check my progress** again, or continue with **Task 3** and check again later.

To verify the objective, click **Check my progress**.
   Build a container image

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `4eb9ff26a5b8f994` | Provenance: `extracted_page`

## Task 3. Run and test the application

After the container image is successfully built, you can run your application and test it to ensure that it behaves as expected.

### Run the container

1. To run the container, execute the command:

docker run -p 8080:80 --name my-app -d my-app:0.1
   **Note:** The *docker run* command starts the container with the specified name. The -p argument maps the host's port 8080 to the container's port 80, enabling requests to reach the server at http://localhost:8080. The -d argument runs the container in the background.
2. To view a list of running containers, execute the command:

docker ps

CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
   46c209a1fd87 my-app:0.1 "docker-entrypoint.s…" 19 seconds ago Up 17 seconds 0.0.0.0:8080->80/tcp my-app

### Test the application

1. To test the application, send it a HTTP request by using the `curl` command:

curl http://localhost:8080
2. Verify the application response:

Welcome to your first Docker container!
3. Stop the container by executing the `docker stop` command:

docker stop [CONTAINER ID]

Replace [CONTAINER ID] with the value of the CONTAINER ID from the output of the command that was executed in the previous subtask.

## Task 4. Modify the container

You can have multiple versions of your containerized applications that share common layers in the image. In this task, you create another version of the containerized application and test both versions.

### Modify the application code

1. In the `test` directory, update the content of the `app.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `2375ccb8c07f4e95` | Provenance: `extracted_page`

cat > app.js <<EOF
   const http = require('http');
   const url = require('url');
   const hostname = '0.0.0.0';
   const port = 80;
   const server = http.createServer((req, res) => {
   res.statusCode = 200;
   res.setHeader('Content-Type', 'text/plain');
   console.log('Received request with URL: ?%s', req.url);
   var q = url.parse(req.url, true).query;
   res.end(q.user + ', Welcome to your first Docker container!\n');
   });
   server.listen(port, hostname, () => {
   console.log('Server running at http://%s:%s/', hostname, port);
   });
   process.on('SIGINT', function() {
   console.log('Caught interrupt signal and will exit');
   process.exit();
   });
   EOF
   **Note:** The modified application code adds the value of a *user* query parameter that is passed in the HTTP request in the application response.
2. Verify the contents of the modified application source file with the `cat` command:

cat app.js

### Rebuild the container image

1. Rebuild the image with a new tag:

docker build -t my-app:0.2 .
2. Verify the output of the `docker build` command:

=> [internal] load build definition from Dockerfile
   => => transferring dockerfile: 394B
   => [internal] load .dockerignore
   => => transferring context: 2B
   => [internal] load metadata for docker.io/library/node:lts
   => [1/3] FROM docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => [internal] load build context
   => => transferring context: 691B
   => CACHED [2/3] WORKDIR /app
   => [3/3] COPY . /app
   => exporting to image
   => => exporting layers
   => => writing image sha256:5fc2d7a43c4678da17daf204ef4b071f2da869ead758864622d90d880a40c24b
   => => naming to docker.io/library/my-app:0.2

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `f97430d10af7079f` | Provenance: `extracted_page`

As seen in the output, in the new container image only layers from Step 3 and below are modified because changes were made in the app.js source file.

### Run the new container

1. To run the new container, execute the command:

docker run -p 8080:80 --name my-app-2 -d my-app:0.2
2. To view a list of running containers, execute the command:

docker ps

CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
   7071749fe0f6 my-app:0.2 "docker-entrypoint.s…" 10 seconds ago Up 10 seconds 0.0.0.0:8081->80/tcp my-app-2

### Test the application

1. To test the application, send it a HTTP request by using `curl`:

curl http://localhost:8080?user=Learner
2. Verify the application response:

Learner, Welcome to your first Docker container!
   **Note:** The response contains the value of the *user* argument that was passed in the request to the container that is running the image version 0.2 of the application.

Click **Check my progress** to verify the objective.
   Modify the container and rebuild the container image.

## Task 5. Troubleshooting

There are some easy techniques to troubleshoot your containerized applications. We review some of these methods in this task.

### View container logs

1. First, retrieve the ID of the container whose logs you need to view:

docker ps
2. To view the container logs, run the `docker logs` command:

docker logs [CONTAINER ID]

Replace the CONTAINER ID with the initial characters of the container ID that uniquely identifies it from the output of the previous command. To tail the log's output as the container is running, use the -f option with the *logs* command.

Server running at http://0.0.0.0:80/
   Received request with URL: ?/?user=Learner

### Start a shell inside the container

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `67c313859a764e68` | Provenance: `extracted_page`

You can start an interactive shell inside a running container to troubleshoot it.

1. To start an interactive `Bash` session, run:

docker exec -it [CONTAINER ID] bash

root@7071749fe0f6:/app#
2. From within this shell, to troubleshoot issues, you can inspect the container file system and other data files that your application might use.

ls
3. Exit the `Bash` shell:

exit

### Examine container metadata

1. To view a container's metadata, run:

docker inspect [CONTAINER ID]

Here's a partial output from the command:

[
   {
   "Id": "7071749fe0f66b8b1953bbb6f28f159bd5dbeae079595675e2591d32d87ae5dc",
   "Created": "2023-02-23T18:08:34.286519913Z",
   "Path": "docker-entrypoint.sh",
   "Args": [
   "node",
   "app.js"
   ],
   "State": {
   "Status": "running",
   "Running": true,
   "Paused": false,
   "Restarting": false,
   "OOMKilled": false,
   "Dead": false,
   "Pid": 1099,
   "ExitCode": 0,
   "Error": "",
   "StartedAt": "2023-02-23T18:08:34.785098365Z",
   "FinishedAt": "0001-01-01T00:00:00Z"
   },
   "Image": "sha256:5fc2d7a43c4678da17daf204ef4b071f2da869ead758864622d90d880a40c24b",
   "ResolvConfPath": "/var/lib/docker/containers/7071749fe0f66b8b1953bbb6f28f159bd5dbeae079595675e2591d32d87ae5dc/resolv.conf",
   "HostnamePath": "/var/lib/docker/containers/
   ...
   ...
   }
   ]
   **Note:** By default, the *inspect* command provides detailed metadata information in a JSON array. You can filter the results with the *--format* argument to inspect specific fields in the output.

## Task 6. Publishing a container image

Artifact Registry is a Google Cloud service that is used to store and manage software artifacts in private repositories, including container images, and software packages.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `a45bb896ba62608f` | Provenance: `extracted_page`

In this task, you push your container images to Artifact Registry making them available for deployment to other environments such as staging, and production, which make up your software delivery lifecycle.

### Create an image repository

Before you can push any container images to Artifact Registry, you must first create a repository.

1. In the Google Cloud console, in the **Navigation menu** (), click **View all products**. Then, under **CI/CD** Categories, navigate to **Artifact Registry > Repositories**.
2. In the **Create repository** page, provide the following information, and leave the remaining settings as their defaults:

|  |  |
   | --- | --- |
   | **Property** | **Value** (type or select) |
   | **Name** | **my-repo** |
   | **Format** | **Docker** |
   | **Location type** | **Region** |
   | **Region** |  |
3. Click **Create**.

### Authenticate Docker to use the repository

Before you can push or pull images to or from the repository, you must configure Docker to authenticate requests to the repository in Artifact Registry.

1. To set up authentication to Docker repositories in the region , in the VM shell, run the following command:

gcloud auth configure-docker ${REGION}-docker.pkg.dev
2. When prompted, type **Y**.

The full name of the repository that you created is: -docker.pkg.dev//my-repo.

Docker image repository names use the format: *[location]-docker.pkg.dev* in Artifact Registry.

### Push the container to Artifact Registry

1. To push a container image to your private registry hosted by Artifact Registry, you need to first tag the image with the repository name:

docker build -t ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2 .
2. List the Docker images that you built:

docker images

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `13892b66a15f5dd0` | Provenance: `extracted_page`

REPOSITORY TAG IMAGE ID CREATED SIZE
   my-app 0.2 9b1ef4854d32 4 minutes ago 997MB
   us-east1-docker.pkg.dev/qwiklabs-gcp-02-7c092125ce3a/my-repo/my-app 0.2 9b1ef4854d32 4 minutes ago 997MB
   my-app 0.1 8cf51a1aba35 5 minutes ago 997MB
3. To push the image to Artifact Registry, run the following command:

docker push ${REGION}-docker.pkg.dev/$PROJECT\_ID/my-repo/my-app:0.2

The output of this command is similar to:

The push refers to repository [east1-docker.pkg.dev/qwiklabs-gcp-02-7c092125ce3a/my-repo/my-app]
   b29bce04ddbb: Pushed
   9ba0e19073ee: Pushed
   3c397285cb7e: Pushed
   a8d01c684adc: Pushed
   56c4ec92f013: Pushed
   4c92897e605e: Pushed
   0b6859e9fff1: Pushed
   11829b3be9c0: Pushed
   dc8e1d8b53e9: Pushed
   9d49e0bc68a4: Pushed
   8e396a1aad50: Pushed
   0.2: digest: sha256:383ffb5213f92e33dedb49042c0f070a9f76f263621226de20499dffd863b3df size: 2628
4. After the command completes, in the Google Cloud console, in the **Navigation menu** (), click **View all products**. Then, under the **CI/CD** Categories, navigate to **Artifact Registry > Repositories**.
5. Click the **my-repo** repository to display the **my-app** Docker container image.

Click **Check my progress** to verify the objective.
Publish a container image.

## Task 7. Pull and test the container image

In this task, you start with a fresh environment and then pull the container image from Artifact Registry to test it. To simulate another environment, you stop and remove all containers and images from your shell environment that were created in the previous tasks in this lab.

### Stop and remove containers

1. To stop all running containers, execute the following command:

docker stop $(docker ps -q)
2. To remove all containers, execute the following command:

docker rm $(docker ps -aq)

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `39ecc6d1482f2420` | Provenance: `extracted_page`

### Remove all container images

1. To remove the registry-tagged container image, execute the following command:

docker rmi ${REGION}-docker.pkg.dev/$PROJECT\_ID/my-repo/my-app:0.2
   **Note:** This command does not remove the container image from the registry.
2. To remove all other images, execute the following command:

docker rmi -f $(docker images -aq)
3. Verify that no container images exist in your VM environment:

docker images

REPOSITORY TAG IMAGE ID CREATED SIZE

You should now have a fresh host environment without any local images.

### Test the image

Test the image by pulling it from Artifact Registry.

1. To pull the image from Artifact Registry, execute the following command:

docker pull ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2
2. To list the image, execute the following command:

docker images
3. To run the container, execute the following command:

docker run -p 8080:80 -d ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2
4. To test the application, run:

curl http://localhost:8080?user=Learner
   **Note:** This task demonstrates container portability where you can run containerized applications on other VMs or environments with Docker, and without the need to install any application dependencies on the host machine. The container images can be hosted on public or private registries which should be accessible by Docker.

## Congratulations!

Congratulations on completing this lab on the fundamentals of creating containers with Docker. In this lab, you:

- Built container images with Docker and ran Docker containers.
- Pushed Docker images to Artifact Registry, Google Cloud's container image repository.
- Pulled Docker images from Artifact Registry and ran them in a fresh environment to verify container portability.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620160
ID: `0eea380a53bd644b` | Provenance: `extracted_page`

### Next Steps / Learn More

For more information about Docker, and Artifact Registry, view the documentation:

- [Docker documentation](https://www.docker.com/)
- [Docker command reference](https://docs.docker.com/reference/)
- [Artifact Registry](https://cloud.google.com/artifact-registry)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 11, 2026**

Previous

Next

## 05. Building container images with Buildpacks (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620161

### [page] Introduction to containers - Building container images with Buildpacks | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620161
ID: `846530074e71d0a9` | Provenance: `extracted_page`

# Introduction to containers - Building container images with Buildpacks | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620161

Download document

Previous

Next

### [recovered_document] document: 620161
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

### [recovered_document] document: 620161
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

### [recovered_document] document: 620161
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

### [recovered_document] document: 620161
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

### [recovered_document] document: 620161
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

## 06. Creating a Containerized Application with Buildpacks (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/530/labs/620162

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `083cc2f32e9871c0` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/530/labs/620162

#### Checkpoints

Configure your environment and project

Check my progress

/ 30

Build and run an application on Cloud Run

Check my progress

/ 70

Configure your environment and project

Check my progress

/ 30

Build and run an application on Cloud Run

Check my progress

/ 70

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Buildpacks are another approach for building container images and provide an alternate approach to turn your source code into a container image. Buildpacks are distributed and executed in images called builders. Each builder can have one or more buildpacks. A builder turns your source code into a container image. The buildpacks do the actual work to build and package the container image that you can deploy to Cloud Run or run with Docker locally.

You can create your own buildpacks, or use those provided by multiple vendors. Google Cloud's buildpacks allow developers to create and deploy containerized applications without the need to install Docker locally, or create a Dockerfile. Buildpacks are also built into Cloud Run to enable a source-based deployment workflow.

## Objectives

In this lab, you:

- Build an application with `pack`, a command-line tool that is used with builders to create container images from source code.
- Use the Google Cloud's buildpacks builder to build a container image.
- Run and test the container locally with Docker.
- Build and redeploy the container to Cloud Run.

## Setup

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `edf2c0312e69b532` | Provenance: `extracted_page`

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `d833503ca11f7d00` | Provenance: `extracted_page`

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

## Task 1. Configure your environment and project

In this task, you set environment variables, and configure your Cloud Shell environment.

### Configure your Cloud Shell environment

1. To set your project ID and region environment variables, in Cloud Shell, run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|us-central1}}}
2. Set the compute region in Cloud Shell:

gcloud config set compute/region $REGION

### Enable Google APIs

- To use Cloud Run, and the Google Translate API later in this lab, enable relevant APIs for your project:

gcloud services enable artifactregistry.googleapis.com run.googleapis.com translate.googleapis.com

Click **Check my progress** to verify the objective.
Enabled Google APIs

## Task 2. Build and run an application with Docker

In this task, you build a sample application with the `pack` command line tool and the Google Cloud's buildpacks builder.

### Develop the application

1. Create an `app` directory and change to it:

mkdir app && cd app
2. Copy the sample `python` application for this lab from Cloud Storage, and extract the contents from the archive:

gcloud storage cp gs://cloud-training/CBL513/sample-apps/sample-py-app.zip . && unzip sample-py-app
3. View the sample application files and source code:

ls sample-py-app

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `64a3520ab3d88728` | Provenance: `extracted_page`

cat sample-py-app/main.py
   Because the Python buildpack does not generate a default container entry-point for the application, we use a *Procfile* to configure the application's start command.

The application is written in Python and returns a sample welcome message in response to a request made to the application.

### Build the container

1. Change to the sample application directory:

cd sample-py-app
2. Update the `pack` binary in Cloud Shell:

(curl -sSL "https://github.com/buildpacks/pack/releases/download/v0.39.0/pack-v0.39.0-linux.tgz" | sudo tar -C /usr/local/bin/ --no-same-owner -xzv pack)
   [pack](https://buildpacks.io/docs/for-platform-operators/how-to/integrate-ci/pack/) is a command-line interface (CLI) tool used to build container images from application source code using Cloud Native Buildpacks (CNBs).
3. To build the container, run `pack`:

pack build --builder=gcr.io/buildpacks/builder sample-py-app

A partial output is similar to:

...
   ...
   [exporter] Setting default process type 'web'
   [exporter] Saving sample-py-app...
   [exporter] \*\*\* Images (9f9f9a48fd46):
   [exporter] sample-py-app
   [exporter] Adding cache layer 'google.python.pip:pip'
   [exporter] Adding cache layer 'google.python.pip:pipcache'
   Successfully built image sample-py-app
   **Note:** With *pack*, you did not need to write and provide a *Dockerfile*  to build the container image.
4. To view the images downloaded and built in your Cloud Shell host, run:

docker images

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `7bbaeafb21c69ec5` | Provenance: `extracted_page`

REPOSITORY TAG IMAGE ID CREATED SIZE
   gcr.io/buildpacks/builder latest 514fb6f1bbfe 29 hours ago 804MB
   gcr.io/buildpacks/gcp/run v1 22db1b5e48e3 29 hours ago 177MB
   buildpacksio/lifecycle 0.16.0 67e021546a3f 43 years ago 30.5MB
   sample-py-app latest 9f9f9a48fd46 43 years ago 571MB
5. Run the container locally in Docker by passing in the PORT environment variable to the application and binding the host's port 8080 to the container port:

docker run -it -e PORT=8080 -p 8080:8080 -d sample-py-app
   The application code listens on the port that is provided in the environment variable, in this case, port 8080.
6. Test the containerized application with the `curl` command:

curl http://localhost:8080/

You should see the following message as a response:

Welcome to this sample app, built with Buildpacks.

## Task 3. Build and run an application on Cloud Run

Typically, as a next step in your development and deployment lifecycle, you should push the container image that you built in the previous task to Artifact Registry, and then deploy the image to a container-based environment like Google Kubernetes Engine or Cloud Run.

In this task, you modify the sample application code, then build and deploy the containerized application directly from source with Cloud Run.

### Modify the application code

You modify the sample application code to use the Google Translation API that translates a piece of text from English to Spanish.

1. Edit the `main.py` file with an editor of your choice, for example, **vi** or **nano**. You can also click **Open Editor** from the Cloud Shell menu to edit the file.
2. Replace the entire contents of the `main.py` file with the code below:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `307c3d885aae1434` | Provenance: `extracted_page`

from flask import Flask, request
   import google.auth
   from google.cloud import translate
   app = Flask(\_\_name\_\_)
   \_, PROJECT\_ID = google.auth.default()
   TRANSLATE = translate.TranslationServiceClient()
   PARENT = 'projects/{}'.format(PROJECT\_ID)
   SOURCE, TARGET = ('en', 'English'), ('es', 'Spanish')
   @app.route('/', methods=['GET', 'POST'])
   def index():
   """ reset all variables """
   text = translated = None
   if request.method == 'POST':
   text = request.get\_json().get('text').strip()
   if text:
   data = {
   'contents': [text],
   'parent': PARENT,
   'target\_language\_code': TARGET[0],
   }
   """ handle older call for backwards-compatibility """
   try:
   rsp = TRANSLATE.translate\_text(request=data)
   except TypeError:
   rsp = TRANSLATE.translate\_text(\*\*data)
   translated = rsp.translations[0].translated\_text
   """ create context """
   context = {
   'trtext': translated
   }
   return context
   if \_\_name\_\_ == "\_\_main\_\_":
   """ Dev only: run python main.py and open http://localhost:8080 """
   import os
   app.run(host="localhost", port=int(os.environ.get('PORT', 8080)), debug=True)
   The application code uses the Google Translate API to translate a piece of text passed in a JSON request from English to Spanish.

### Build and deploy the container

1. To build and deploy the container on Cloud Run, execute the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `33fe6d326ea1e738` | Provenance: `extracted_page`

gcloud run deploy sample-py-app --source . --region=${REGION} --allow-unauthenticated
   The *allow-unauthenticated* option enables access to the service without requiring any authentication.
2. When prompted, type **Y** to accept the default repository that is created in Artifact Registry to store the container image.
3. When the command completes, a Cloud Run service named `sample-py-app` is created.

The command output is similar to:

Building using Buildpacks and deploying container to Cloud Run service [sample-py-app] in project [qwiklabs-gcp-00-0d56d42aca1a] region [asia-east1]
   OK Building and deploying new service... Done.
   OK Creating Container Repository...
   OK Uploading sources...
   OK Building Container... Logs are available at [https://console.cloud.google.com/cloud-build/builds/8bea2ded-4745-41f9-a82d-128e409daa20?project=34240880885].
   OK Creating Revision...
   OK Routing traffic...
   OK Setting IAM Policy...
   Done.
   Service [sample-py-app] revision [sample-py-app-00001-nec] has been deployed and is serving 100 percent of traffic.
   Service URL: https://sample-py-app-ulvp7xw3bq-de.a.run.app

### Test the Cloud Run service

1. Set an environment variable for the Cloud Run service that was created in the previous step:

SERVICE\_URL=$(gcloud run services describe sample-py-app --region=${REGION} --format="value(status.url)"); echo $SERVICE\_URL
2. To test the service, execute the `curl` command:

curl $SERVICE\_URL -H 'Content-Type: application/json' -d '{"text" : "Welcome to this sample app, built with Google Cloud buildpacks."}'

The service responds with the translated text:

{"trtext":"Bienvenido a esta aplicaci\u00f3n de muestra, creada con paquetes de compilaci\u00f3n de Google Cloud."}

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620162
ID: `b3f384d0e51f1834` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Deploy an application on Cloud Run

## Congratulations!

In this lab, you built an application with the `pack` command, and the Google Cloud's buildpacks builder to build a container image for a sample python application. You first ran and tested the container locally with Docker before rebuilding and deploying the container to Cloud Run.

### Next Steps / Learn More

For more information, view the documentation:

- [Google Cloud's buildpacks](https://cloud.google.com/docs/buildpacks/overview)
- [Cloud Run](https://cloud.google.com/run)

Learn about Google Cloud's buildpacks for different container platforms such as GKE, Anthos, and Container-Optimized OS:

- [Google Cloud's buildpacks github repository](https://github.com/GoogleCloudPlatform/buildpacks)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 12, 2026**

Previous

Next

## 07. Continuous integration and delivery tools (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620163

### [page] Introduction to containers - Continuous integration and delivery tools | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `5cb07de0d71517c7` | Provenance: `extracted_page`

# Introduction to containers - Continuous integration and delivery tools | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620163

Download document

Previous

Next

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `48fefee1ba50ce09` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Containers and container images
02 Building container images with Docker
03 Building container images with Buildpacks
04 Continuous integration and delivery tools
In this lesson, we review some of the tools to implement continuous integration and 
delivery (CI/CD) for your container images.

## Page 2

Proprietary + Confidential
Skaffold
● A tool to orchestrate continuous 
development, continuous integration (CI), and 
continuous delivery (CD) of your application 
code.
● A Google open source project
● Provides building blocks for creating CI/CD 
pipelines
● Uses portable, declarative configuration
Skaffold is a command-line tool that orchestrates continuous development, 
continuous integration (CI), and continuous delivery (CD) of container-based and 
Kubernetes applications.
It’s a Google open source project that provides declarative, portable configuration with 
a pluggable architecture.
Skaffold handles the workflow for building, and deploying your application, and 
provides building blocks for creating CI/CD pipelines. Skaffold can be used to 
continuously deploy containers to your local or remote Kubernetes cluster, Docker 
environment, or Cloud Run project.

## Page 3

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `e222b2a8308a78c9` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Skaffold workflow
Detect source 
code changes Build artifacts Test artifacts Tag artifacts
Render and 
deploy 
manifests
Cleanup 
images and 
resources
File sync
Tail logs and 
forward ports
Skaffold uses a multi-stage workflow.
When you start Skaffold, it collects source code changes in your project and builds 
artifacts with the tool of your choice. Skaffold supports various tools like Dockerfiles, 
Cloud Native Buildpacks and others for building your containers locally, and remotely 
with Google Cloud Build. For files that don’t need to be built, Skaffold supports 
syncing or copying changed files to a deployed container.
Once the artifacts are successfully built, they are tested, tagged, and pushed to the 
repository you specify. Skaffold lets you skip stages. For example, if you run 
Kubernetes locally with Minikube, Skaffold will not push artifacts to a remote 
repository.
In the test phase, you can run custom commands for unit and integration tests, 
validation, security scans, and structure tests on the container image. You can also 
tag your built image with different tag policies like gitCommit, sha256, and others that 
are supported by Skaffold.
Skaffold also helps you deploy the artifacts to your Kubernetes cluster using the tools 
you prefer.
To deploy your containers to Kubernetes, Skaffold supports the rendering of manifests 
using raw Yaml, or rendering tools helm, kpt, and kustomize. In this phase, Skaffold 
replaces untagged image names in the manifests with the final tagged image names, 
and might expand templates for helm, or calculate overlays for kustomize.
Skaffold supports kubectl, helm, and kpt to deploy your containers to Kubernetes, and

## Page 4

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `f228a1d125bba50c` | Provenance: `recovered_local_resource`

docker to deploy to a Docker runtime. Skaffold also supports deployment to Cloud 
Run with a valid Cloud Run yaml manifest.
Skaffold has built-in support for tailing logs for containers built and deployed by 
Skaffold when running in either dev, debug or run mode. There is also support for 
forwarding ports from exposed Kubernetes resources on your cluster to your local 
machine.
Skaffold also has cleanup functionality to delete Kubernetes resources, and Docker 
images.
 https://skaffold.dev/docs/pipeline-stages/

## Page 5

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `d20eb674374dfb12` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Skaffold configuration - skaffold.yaml
apiVersion: skaffold/v1beta13
kind: Config
build:
  artifacts:
    - image: skaffold-app
      context: app
      docker:
        dockerfile: Dockerfile
deploy:
  kustomize:
    paths:
      - overlays/dev
Build section 
defines how to 
build the image.
Deploy section 
defines how to 
deploy the image.
Skaffold requires a YAML configuration file (skaffold.yaml) that defines how your 
project is built and deployed.
By running the skaffold init command, you can get started with Skaffold using a wizard 
that generates the required skaffold.yaml file in the root of your project directory.
The skaffold.yaml defines your build and deploy configuration for your container and 
resources.
Here’s a partial sample skaffold.yaml file. Notice the Kubernetes-like YAML format 
specification.
The build section contains configuration that defines how the container image should 
be built. It has an artifacts section that defines the container images that comprise the 
application, and specifies the Dockerfile to be used to build the container image.
The deploy section contains configuration that defines how the container should be 
deployed. In this sample, the default deployment uses the Kustomize tool.
Kustomize is a tool that is used to generate Kubernetes manifests by combining a set 
of common YAML files in a base directory with one of more overlays. An overlay 
typically corresponds to a deployment environment, for example, dev, staging, or 
production.
Skaffold also supports a profiles section in the configuration file (not shown), that

## Page 6

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `de8e7f6483062af6` | Provenance: `recovered_local_resource`

defines build, test, and deployment configurations for different contexts or 
environments in your deployment pipeline, like staging or production. This enables 
you to easily manage different manifests for each environment, without repeating 
common configuration.
For more information on Skaffold and its commands, please refer to the 
documentation on the Skaffold website.

## Page 7

Proprietary + Confidential
Artifact Registry
Artifact Registry
● A Google Cloud service used to store and manage 
software artifacts like container images.
● Integrates with Cloud Build.
Artifact Registry is a service that is used to store and manage software artifacts in 
private repositories, including container images, and software packages. 
It’s the recommended container registry for Google Cloud. 
Artifact Registry integrates with Cloud Build to store the packages and container 
images from your builds.

## Page 8

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `6feacfeba92155cf` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Build
● A service that executes builds on Google Cloud.
● Imports source code from various repositories or 
cloud storage spaces.
● Produces artifacts such as Docker containers or 
Java archives.
● Works with a build configuration to:
○ Fetch dependencies.
○ Run unit and integration tests.
○ Perform static analyses.
○ Create artifacts with build tools.
Cloud Build is a service that executes your builds on Google Cloud. With Cloud 
Build, you can continuously build, test, and deploy your application using a 
CI/CD pipeline.
Cloud Build can import source code from various repositories or cloud storage 
spaces, execute a build to your speciﬁcations, and produce artifacts such as 
Docker containers or Java archives.
To provide instructions to Cloud Build, you create a build conﬁguration ﬁle that 
contains a set of tasks. These instructions can conﬁgure builds to fetch 
dependencies, run unit and integration tests, perform static analyses, and 
create artifacts with build tools (builders) like docker, gradle, maven, and 
others.

## Page 9

Proprietary + Confidential
Build process
Cloud Build:
● Automatically builds your code into a container image.
● Pushes the image to Artifact Registry.
Build Process:
● Executes in your project.
● The Cloud Build API must be enabled.
● Provides access to all build logs through Cloud 
Logging.
Cloud Build
Artifact 
Registry
The process of building a container image is entirely automatic and requires no direct 
input from you.
The Cloud Build API must be enabled for your project.
All the resources used in the build process execute in your own user project, and you 
have access to all the build logs through Cloud Logging.

## Page 10

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `9a2aba11ab9e77a2` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Features of Cloud Build
Write code in any programming language.
Use a build configuration file.
Store build artifacts in different registries and storage systems.
Integrate with different source code repositories.
Automatically build, test, and deploy your code.
Deploy to popular platforms.
With Cloud Build, you can build your applications written in Java, Go, Python, 
Node.js, or any programming language of your choice.
Cloud Build integrates with different source code repositories such as GitHub, 
Bitbucket, and GitLab. You can store your application source code in any of these 
repositories and use Cloud Build to automate building, testing, and deploying your 
code.
You can use Artifact Registry with Cloud Build to store build artifacts. You can also 
store artifacts in other storage systems such as Cloud Storage.
Cloud Build supports the deployment of your application code to popular deployment 
platforms such as Cloud Run, Google Kubernetes Engine, Cloud Functions, Anthos, 
and Firebase.

## Page 11

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `04e1b42d0faca8a6` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Build steps
steps:
- name: 'gcr.io/cloud-builders/docker'
args: ['build', 
'us-central1-docker.pkg.dev/${PROJECT_ID}/my-repo/my-image', '.']
- name: 'gcr.io/cloud-builders/docker'
args: ['push', 
'us-central1-docker.pkg.dev/${PROJECT_ID}/my-repo/my-image']
- name: 'gcr.io/google.com/cloudsdktool/cloud-sdk'
entrypoint: 'gcloud'
args: ['compute', 'instances', 'create-with-container', 'my-vm-name', 
'--container-image', 
'us-central1-docker.pkg.dev/${PROJECT_ID}/my-repo/my-image']
env:
- 'CLOUDSDK_COMPUTE_REGION=us-central1'
- 'CLOUDSDK_COMPUTE_ZONE=us-central1-a'
Here’s a basic build configuration file. The build configuration file is named 
cloudbuild.yaml and can be written in YAML or JSON format.
Instructions are written as a set of steps. Each step must contain a name field that 
specifies a cloud builder, which is a container image that runs common tools. In this 
sample, we have a build step with a docker builder, which is an image running 
Docker.
The args field of a step takes a list of arguments and passes them to the builder. The 
values in the args list are used to access the builder’s entrypoint. If the builder does 
not have an entrypoint, the first element in the args list is used as the entrypoint.
In the example shown:
1. The first build step builds a container image using the docker builder from 
source code located in the current directory.
2. The second build step uses the docker push command to push the image that 
was built in the previous step to Artifact Registry.
3. The third step uses the Cloud SDK with the gcloud entrypoint to create a 
Compute Engine instance from the container image.
There are additional fields that you can use to configure the build. For a complete list 
of fields, view the Cloud Build

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `ec3a86aaa6b1f03f` | Provenance: `recovered_local_resource`

documentation.

## Page 12

Proprietary + Confidential
Running builds with Cloud Build
gcloud builds submit command:
1. Uploads your application code, and other 
files in the current directory to Cloud 
Storage.
2. Initiates a build in the specified region.
3. Tags the image with the specified name.
4. Pushes the built image to Artifact Registry.
gcloud builds submit \ 
--region=us-central1 --tag \ 
$REPO/my-image .
Build with Dockerfile
gcloud builds submit \ 
--region=us-central1 \
--config=cloudbuild.yaml .
Build with configuration file
With Cloud Build, you can run builds manually or use build triggers.
To start a build manually, you use the Google Cloud gcloud CLI or Cloud Build API.
You can use a Dockerfile or a Cloud Build configuration file with the gcloud builds 
submit command.
The command first uploads your application source code and other files from the 
specified directory to Cloud Storage. It then builds the container image containing 
your application from the instructions specified in the Dockerfile or build configuration 
file, tags the image with the specified image name and pushes the image to the 
appropriate registry.
You can also use this command with Cloud Native Buildpacks to build a container 
image without a Dockerfile or build configuration file.
To use the Cloud Build API, you create a JSON request file containing the source 
code location, build steps, and other information. Then, submit a POST request to the 
/builds endpoint using Curl or other HTTP client and with the appropriate 
authentication credentials.

## Page 13

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `0ed3eaa06b8f02cf` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Build triggers
● Automatically run builds with Cloud Build 
triggers.
● Changes can be made to source code in:
○ Cloud Source Repositories
○ GitHub
○ Bitbucket
● A Dockerfile or Cloud Build configuration 
file is required.
You can run builds automatically with Cloud Build triggers.
A Cloud Build trigger automatically starts a build whenever you make any changes to 
your source code in a Google Cloud Source repository, GitHub, or Bitbucket 
repository. Build instructions must be supplied in a Dockerfile or Cloud Build 
configuration file.
You must first connect Cloud Build to your source repository before building the code 
in that repository. Repositories in Cloud Source Repositories are connected to Cloud 
Build by default. To connect an external repository hosted in GitHub or Bitbucket, 
follow the steps that are outlined in the documentation.

## Page 14

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `371de7a0d9a3c32a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Creating a Cloud Build trigger
To create a Cloud Build trigger, provide:
● The trigger name, description, and 
cloud region
● The trigger event
● Source repository and branch
● Build configuration
● Service account email
gcloud beta builds triggers 
create github \
--name=my-trigger \
--region=us-central1 \
--repo-name=repos \
--branch-pattern=".*" \
--build-config=cloudbuild.yaml \
--service-account=sa_email
Create a trigger for GitHub
Cloud Build triggers are created in the Google Cloud console or with the gcloud CLI.
To create a build trigger, you provide:
● The name, description, and cloud region for the trigger.
● The trigger event in the remote origin of your source code repository, which 
can be:
○ A commit or push to a particular branch
○ A commit or push that contains a specific tag
○ A commit to a pull request in GitHub.
● The source repository that contains your source code.
● A regular expression that identifies the source branch or tag.
● The location and type of your build configuration, which can be:
○ A Cloud Build configuration file in YAML or JSON format
○ A Dockerfile
○ Buildpacks
● The email associated with your service account, or the default Cloud Build 
service account.
For a complete list of build trigger configuration items, refer to the documentation.
The example shows how you can use the gcloud CLI to create a build trigger to

## Page 15

automatically build your source code that resides in a GitHub repository, when a push 
event occurs on any branch in the repository.
When using GitHub or Bitbucket repositories, you must first connect Cloud Build to 
your repository before building code in that repository. For more information on how to 
connect Cloud Build to source repositories, refer to the documentation.

### [recovered_document] document: 620163
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620163
ID: `4c209bfc4f6837ac` | Provenance: `recovered_local_resource`

## Page 16

Proprietary + Confidential
Other types of Cloud Build triggers
Invoke builds manually and 
deploy code to other 
environments.
Execute builds in response 
to Pub/Sub events.
Connect external source 
code management systems 
to Cloud Build.
Manual triggers Pub/Sub triggers Webhook triggers
You can also create triggers to invoke builds manually. Manual triggers enable you to 
create a pipeline to automatically fetch code from a hosted repository with a specific 
branch or tag, and then manually build and deploy that code to other environments.
Cloud Build Pub/Sub triggers enable you to execute builds in response to Pub/Sub 
events. For example, you can create a Pub/Sub trigger to automate builds in 
response to events on Artifact Registry, and Cloud Storage. Use cases for these types 
of events include pushing, tagging, or deleting images in the registry.
Cloud Build enables you to define webhook triggers which authenticate and process 
incoming webhook events to a custom URL. With this capability, you can connect 
external source code management systems (for example GitLab, Bitbucket.com) to 
Cloud Build and use a build configuration file to automate your build.
View the documentation for more information on using Cloud Build Pub/Sub triggers 
and webhook triggers.

## 08. Best Practices (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620164

### [page] Introduction to containers - Best Practices | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `d495c4cb60fef6e1` | Provenance: `extracted_page`

# Introduction to containers - Best Practices | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620164

Download document

Previous

Next

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `08899606f66b2dfc` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Containers and container images
02 Building container images with Docker
03 Building container images with Buildpacks
04 Continuous integration and delivery tools
05 Best practices
Let’s now discuss some of the best practices when building and securing containers.

## Page 2

Proprietary + Confidential
Container image size
DockerfileStage
Container image
Files
Container
configuration
950 Mb
Docker Build
The image size is large.
RUN npm install –production
FROM docker.io/library/node:16 AS build
WORKDIR /app
CMD [ "node", "server.js" ]
COPY * /app
In a previous lesson, we containerized a Node.js application with Docker.
The image that was created is almost 1 GB in size. What is the reason for this?

## Page 3

Proprietary + Confidential
Base image size
The image size is 
large.
Default user is root 
(system user).
950 Mb
Library
Configuration
Source code Static assets
For building software, 
not running.
Runtime
System dependencies 
Debian package manager (apt-get)
Tools (tar, curl, zip)
Version control (git, subversion, mercurial)
Build tools (GCC compiler, make)
Python Perl Bash
The Node.js runtime is approximately 80Mb, and the app and library dependencies 
are not more than 1 MB. What’s in the other 869 MB? 
As it turns out, this is because the image was based on the Docker Hub node 
image—which comes packed with the system packages you need to build software. 
Even the Debian package manager apt-get is included so you can install even more 
system packages. 
This base image is more suitable for building than for running software. In production, 
smaller images are better for security reasons. There might be security vulnerabilities 
in the additional system packages.

## Page 4

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `947eda70fb672420` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Improve security and image size with Distroless
Current image
 System dependencies
Runtime
Configuration
Dependencies
Source code Static assets
950 Mb
Distroless image
 Essential system dependencies
Runtime
Configuration
80 mb
Copy
The application 
& dependencies
The solution that Docker has for this problem is a multi-stage image build.
It involves downloading a new image after you’ve completed your initial build, and 
copying all application files, assets, and library dependencies.
We review this process with an image from the Distroless project that is optimized for 
running applications, as it contains only the application and its runtime (not build time) 
dependencies.

## Page 5

Proprietary + Confidential
An improved Dockerfile
Dockerﬁle
Stage distroless
image and copy 
application
RUN npm install –production
FROM docker.io/library/node:16 AS build
WORKDIR /app
COPY * /app
USER nonroot
FROM gcr.io/distroless/nodejs:16 AS run
WORKDIR /app
COPY --from=build /app /app
CMD [ "nodejs/bin/node", "server.js" ]
Here’s an improved version of the same example that you saw earlier. 
After running npm install, it has a repeated FROM instruction, this time from the 
Distroless project. 
The FROM instruction is followed by a COPY instruction, that pulls the application 
from the previously staged image onto the active stage. 
The Dockerfile includes additional container configuration, which sets the nonroot 
user - a user without system administrator permissions.

## Page 6

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `f12d37098cb10757` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Multi-stage build
Registry 
gcr.io Stage “Run”
Container image
Container
configuration
Active stage
Stage “Build”
Container image
Container
configuration
Distroless
Previous stage
Copy base image
Copy application 
and dependencies
2
3
1
Use multi-stage builds to create a minimal container image.
In a multi-stage build:
1. The first stage is built that contains the Node.js image along with the 
application code using the first set of FROM and COPY instructions.
2. The second FROM instruction stages a new container image from the 
Distroless project. 
3. The second COPY command copies the application and dependencies from 
the previous stage onto the active stage.

## Page 7

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `8d0e3ea76b51efc9` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
Base images are bloated with packages that 
you don’t need for running your application.
Distroless is a project that provides minimal 
runtime container images.
If you repeat the FROM instruction, you create 
a multi-stage build.
To finish a build, you copy the application and 
its dependencies into the final stage.
1
2
3
4
Here’s what’s important to remember about building secure and small container 
images with Dockerfiles.
Base images are bloated with packages that you don’t need for running your 
application, but do need to build your application. For example, they contain package 
managers and version control software. It’s a risk to add these binaries to the 
container image you deploy, because they might contain security vulnerabilities. 
Distroless is a project that provides minimal runtime container images. These images 
can’t be used to build your application, but do contain only a minimal set of system 
dependencies to run your application. 
If you repeat the FROM instruction, you create a multi-stage build.
To finish a build, you copy the application and its dependencies into the final stage.

## Page 8

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `64fb207d900113cd` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Process and signal handling
● Launch your container application 
process with the CMD or ENTRYPOINT 
instruction in your Dockerfile.
○ Allows the process to receive 
signals.
○ Enables graceful shutdown of the 
app when terminated.
● Register and implement signal handlers 
in your application code.
Process identifiers (PIDs) are unique identifiers that the Linux kernel gives to each 
process. The first process launched in a container gets PID 1.
Container platforms such as Docker, Kubernetes, and Cloud Run use signals to 
communicate with the processes inside containers, most notably to terminate them. 
Because these platforms can only send signals to the process that has PID 1 inside a 
container, you must launch your process with the CMD or ENTRYPOINT instruction in 
your Dockerfile. This allows the process to receive signals and gracefully shutdown 
the app when it’s terminated.
Also, because signal handlers aren't automatically registered for the process with PID 
1, you must implement and register these signal handlers in your application code.

## Page 9

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `99d3958e22ac19df` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Docker build cache
Dockerﬁle
 FROM debian:11 
Step 1 
Step 2 
Step 3 
Dockerﬁle
 FROM debian:11 
Step 1.1 
Step 2 
Step 3 
Dockerﬁle
 FROM debian:11 
Step 1 
Step 2 
Step 3 
Dockerﬁle
 FROM debian:11 
Step 1 
Step 2 
Step 3.1 
When building a container image, Docker steps through the instructions in your 
Dockerfile executing them in the specified order. Each instruction creates a layer in 
the resulting image. For each instruction, Docker looks for existing image layers in its 
cache that can be reused.
Docker can use its build cache for an image only if all previous build steps used it. By 
positioning build steps that involve frequent changes at the bottom of the Dockerfile, 
you can enable faster builds by utilizing the Docker build cache.
Because a new Docker image is usually built for each new version of your source 
code, add the source code to the image as late as possible in the Dockerfile.
In the example, if STEP 1 involves changes, Docker can reuse only the layers from 
the FROM debian:11 step. If STEP 3 involves changes, Docker can also reuse the 
layers for STEP 1 and STEP 2.

## Page 10

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `00fa0f1f37ac3295` | Provenance: `recovered_local_resource`

Proprietary + Confidential
More best 
practices
Build the smallest 
image possible
A smaller image reduces 
image upload and 
download times.
Run the app as a 
non-root user
Avoid running the app as 
root in the container.
Create images with 
common layers
Reduce container image 
build time by using 
common, standard, base 
images.
Remove 
unnecessary tools
To reduce the attack 
surface of your app, 
remove unnecessary tools 
and utilities from your 
container image.
Here are some additional best practices to follow when building container images:
● You should keep as few things as possible in your container image, ideally 
only your app, and remove any unnecessary tools or utilities. This reduces the 
attack surface of your app and protects it from potential harm from attackers.
● To prevent attackers from modifying root-owned files in your container image 
using a package-manager such as apt-get, avoid running the app as the root 
user inside the container. You must also disable or uninstall the sudo 
command. Also, consider launching the container in read-only mode.
● Build a smaller image to reduce image upload and download times. The 
smaller the image, the faster a node can download it. By referencing a smaller 
base image in the FROM instruction of your Dockerfile, you can control the 
overall size of the resulting container image.
● Provide developers within your organization with a set of common, standard, 
base images by downloading each base image only once. After the initial 
download, only the layers that make each container image unique are needed, 
thus reducing the amount of time needed to build the developer’s container 
image.

## Page 11

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `3163f7754e842103` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Vulnerability scanning
Artifact Registry
Container image
Container
conﬁguration
Container
Analysis
It’s a best practice to scan your container images for software vulnerabilities, and if 
found, rebuild the image to include any patches that fix the vulnerabilities, and then 
redeploy your container.
Container Analysis is a service that provides vulnerability scanning and metadata 
storage for containers on Google Cloud. The scanning service performs vulnerability 
scans on images in Artifact Registry, then stores the resulting metadata and makes it 
available for consumption through an API.
When enabled, this service can automatically scan your container image and is 
triggered when a new image is pushed to Artifact Registry. With the on-demand 
scanning API, you can also enable manual scans of container images that are stored 
in these registries or stored locally.
For more information on the Container Analysis service, view the documentation.

## Page 12

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `c4e2ab3b50285e79` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Automated patching
Using your continuous deployment process, deploy the rebuilt image to a staging 
environment. 
Configure a job or use Pub/Sub to get notified of vulnerabilities.
Trigger a rebuild of your image with the available fixes.
Store your images in Artifact Registry and enable vulnerability scanning.
Test the image, and trigger the deployment of the image to production.
To fix vulnerabilities that are discovered in your container image, it’s recommended to 
patch the image with an automated process using your continuous integration pipeline 
that was originally used to build the image.
To achieve this, here are a set of high-level steps:
1. Store your images in Artifact Registry and enable vulnerability scanning.
2. Configure a job to fetch vulnerability metadata from the Container Analysis 
service, and if a vulnerability is detected with available fixes, trigger a rebuild 
of your image. You can also use Pub/Sub integration to get notified of 
vulnerabilities and trigger a rebuild of your image.
3. Deploy the rebuilt image to a staging environment using your continuous 
deployment process.
4. Test the image in staging and check that the fixes are applied.
5. Trigger the deployment of the image to your production environment.

## Page 13

### [recovered_document] document: 620164
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620164
ID: `9f9652a10137b8c6` | Provenance: `recovered_local_resource`

Proprietary + Confidential
On-demand scanning
gcloud artifacts docker images 
scan <image> \ 
–-format='value(response.scan)' > 
scan.txt
● Grant the default Cloud Build service 
account the On-Demand Scanning 
Admin IAM role.
● To scan your image for vulnerabilities, 
run the gcloud artifacts docker images 
scan command.
● Exit the build if vulnerabilities are 
found with a specified severity level.
As part of your Cloud Build pipeline, you can use on-demand scanning to scan a 
container image for vulnerabilities after it’s built. If the scan detects vulnerabilities at a 
specified severity level, you can then block the upload of the image to Artifact 
Registry.
If the default Cloud Build service account is used for the build, grant it the 
On-Demand Scanning Admin IAM role: (roles/ondemandscanning.admin).
To scan your built container image for vulnerabilities, use the gcloud artifacts 
docker images scan command after the build step in your Cloud Build configuration 
file, and save the command output to a text file.
Exit the build if the scan command output indicates the desired severity level of any 
detected vulnerabilities. Otherwise continue with the build to push the built image to 
Artifact Registry.
For more information, view this tutorial for on-demand scanning.

## 09. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/530/quizzes/620165

### [page] Introduction to containers - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/quizzes/620165
ID: `b834b598b1956b46` | Provenance: `extracted_page`

# Introduction to containers - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/quizzes/620165

### Quiz

Previous

Next

## 10. Module review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620166

### [page] Introduction to containers - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620166
ID: `b1b239987d78ee93` | Provenance: `extracted_page`

# Introduction to containers - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620166

Download document

Previous

Next

### [recovered_document] document: 620166
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620166
ID: `fd72fbb9bbc681ef` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Review:
Introduction to
containers
Let’s briefly review the topics that were covered in this module.

## Page 2

Proprietary + Confidential
In this module, you learned about:
Containers and container images
Building container images with Docker
Building container images with buildpacks
Continuous integration and delivery tools
Best practices
01
02
03
04
05
You learned that a container image is an archive with files that includes executables, 
system libraries, data files, and more, and a container is a runtime instance of a 
container image that represents the running processes of your container.
We discussed how you can build a container image with Docker using the different 
instructions such as FROM, COPY, RUN, and others. These instructions download 
base images, copy your source files, build your application with dependencies, and 
set configuration to run your application.
You also learned about buildpacks, and how to use the pack command line tool to 
build container images with Google Cloud’s buildpacks.
We discussed tools like Skaffold, Cloud Build, and Artifact Registry that can be used 
to implement your CI/CD process to build, test, and deploy containers.
And, finally we introduced some best practices when building and running containers.

## 11. Introduction to Cloud Run (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620167

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Introduction to Cloud Run | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `10a2150a2d0100b4` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Introduction to Cloud Run | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620167

Download document

Previous

Next

### [recovered_document] document: 620167
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `e7b5f96f72c20480` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
02
Introduction to
Cloud Run and Google 
Kubernetes Engine
In this module, we introduce Cloud Run and Google Kubernetes Engine (GKE) for 
application development.

## Page 2

Proprietary + Confidential
Agenda
01 Introduction to Cloud Run
Let’s first discuss what is Cloud Run.

## Page 3

Proprietary + Confidential
What is Cloud Run?
● A managed compute platform
● Runs containers on Google’s 
infrastructure
● Supports source-based deployment that 
builds containers for you
● Build full-featured applications with other 
Google Cloud services
Cloud Run is a fully managed compute platform that lets you deploy and run 
containers directly on top of Google's scalable infrastructure.
If you can build a container image of your application code written in any language, 
you can deploy the application on Cloud Run.
You can use the source-based deployment option that builds the container for you, 
when developing your application in Go, Node.js, Python, Java, .NET Core, or Ruby.
Cloud Run works well with other services on Google Cloud, so you can build 
full-featured applications without spending too much time operating, configuring, and 
scaling your Cloud Run service.

## Page 4

### [recovered_document] document: 620167
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `2d22d7f860ca5695` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Run developer workflow
1 2 3
Write your code Build and package Deploy to Cloud Run
Container image
Application
Listen on a port and 
accept requests
Web application
Source code
The Cloud Run developer workflow is a three-step process:
1. First, you write your application using your favorite programming language. 
This application should start a server that listens for web requests. 
2. Second, you build and package your application into a container image. 
3. Finally, you deploy the container image to Cloud Run. 
You can deploy your container to Cloud Run using the Google Cloud console, the 
gcloud CLI, or declaratively from a YAML configuration file.
Cloud Run also supports the deployment of services using Terraform, a popular open 
source tool that is used to create and manage infrastructure as code.
Once you’ve deployed your container, you get a unique HTTPS URL. 
Cloud Run then starts your container on demand to handle requests, and ensures 
that all incoming requests are handled by dynamically adding and removing 
containers. 
Cloud Run is serverless. That means that you, as a developer, can focus on building 
your application, and not on building and maintaining the infrastructure that powers 
your application.

## Page 5

### [recovered_document] document: 620167
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `cada3154d5df34b2` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Cloud Run source-based workflow
1
Write your code
2
Deploy to Cloud Run
Source code
Container image
Buildpacks
Web application
For some use cases, a container-based workflow is great, because it gives you a 
great amount of transparency and flexibility.
If you build the container image yourself, you decide exactly which files are packaged 
in your container image. 
However, building an application is hard enough already, and adding containerization 
adds additional work and responsibilities.
If you’re just looking for a way to turn source code into an HTTPS endpoint by 
creating and deploying a containerized application in a secure, well-configured, and 
consistent manner, you can use Cloud Run.
With Cloud Run, you can use a container-based workflow, and a source-based 
workflow. 
If you use the source-based approach, you deploy your source code, instead of a 
container image. Using Buildpacks, Cloud Run then builds your source, and packages 
the application along with its dependencies into a container image for you.

## Page 6

Proprietary + Confidential
Cloud Run supports HTTPS
Cloud Run service
https:// ***.run.app
https://your.domain
HTTPS Cloud Run 
Proxy 
Client
ContainerHTTP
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

## Page 7

### [recovered_document] document: 620167
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `2fed59b1f79908aa` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Application on Cloud Run must handle web requests
Cloud Run requires your 
app to handle web requests.
Container
ProcessProcess Port 8080 (TCP)
A process running in a container has access to its own private, virtual network stack, 
so your application can always open a port and listen for incoming connections. 
Cloud Run expects your container to listen on port number 8080 to handle web 
requests. The port number 8080 is a configurable default, so if this port is unavailable 
to your application, you can change the application’s configuration to use a different 
port. 
You don’t need to provide an HTTPS server, Google’s infrastructure handles that for 
you.

## Page 8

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
One major advantage of Cloud Run is that it runs containers.
This means you can develop your applications in any programming language and run 
them on Cloud Run, as long as they can be compiled to a 64-bit Linux binary, and 
packaged in a container image.

## Page 9

### [recovered_document] document: 620167
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620167
ID: `39e78bdcb416ae4b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Pricing model
Billable
Non-billable
Handling requests
Container lifespan
Time
ShutdownStartup
The Cloud Run pricing model is unique; as you only pay for the system resources that 
are used while a container is handling requests, and when it’s starting or shutting 
down.
Cloud Run also supports a pricing model which charges you for the entire container 
lifecycle, with CPU always allocated to container instances even when there are no 
requests to your application. This model may be more economical for most steady 
state workloads.
The price of container time increases based on the number of vCPUs and memory 
allocated for the container.
For more information on the Cloud Run pricing model, view the documentation.

## Page 10

Proprietary + Confidential
Remember
Cloud Run runs and autoscales 
containers on-demand.
Your container-based application handles 
web requests.
You can use a source-based or 
container-based workﬂow.
Cloud Run handles the serving of HTTPS 
requests to your application.
Pay per use pricing model.
1
2
3
4
5
In summary:
● Cloud Run is a managed serverless product on Google Cloud that runs and 
autoscales containers on-demand.
● You can deploy any containerized application that handles web requests.
● You can employ a source-based or container-based workflow.
● Cloud Run handles HTTPS requests to your application.
● With the Cloud Run pricing model, you only pay for what you use.

## 12. Deploying a Containerized Application on Cloud Run (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/530/labs/620168

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `c1ce9ba776c5390a` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/530/labs/620168

#### Checkpoints

Enable Relevant APIs

Check my progress

/ 20

Build a container image with Cloud Build

Check my progress

/ 30

Deploy the container to Cloud Run

Check my progress

/ 30

Test the application on Cloud Run

Check my progress

/ 20

Enable Relevant APIs

Check my progress

/ 20

Build a container image with Cloud Build

Check my progress

/ 30

Deploy the container to Cloud Run

Check my progress

/ 30

Test the application on Cloud Run

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Run](https://cloud.google.com/run) is a fully managed compute platform that allows you to run stateless containers that are invocable with HTTP requests. You can deploy code written in any programming language on Cloud Run if you can build a container image from it. You can use the source-based deployment option that builds the container for you when developing your application in Go, Node.js, Python, Java, .NET Core, or Ruby.

Cloud Run is serverless, and runs your containers on Google's scalable infrastructure. It's built on Knative, and lets you choose to run your containers either fully managed with Cloud Run, or in your Google Kubernetes Engine cluster with Cloud Run on GKE.

Cloud Run works well with other services on Google Cloud, so you can build full-featured applications without spending too much time operating, configuring, and scaling your Cloud Run service.

## Objectives

In this lab, you:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `fb5b51058fb9c47a` | Provenance: `extracted_page`

- Use Cloud Build to create a Docker container image for your application.
- Deploy the container image to Cloud Run.
- Run and test the containerized application.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `13c39809d133f3aa` | Provenance: `extracted_page`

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

## Task 1. Configure your project and environment

In this task, you set environment variables for your Cloud Shell environment, and enable the relevant Google APIs for use in this lab.

1. Sign in to the Google Cloud console with your lab credentials, and open the **Cloud Shell** terminal window.
2. To set your project ID and region environment variables, in Cloud Shell, run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|Region}}}
3. To enable relevant APIs, run the following command:

gcloud services enable artifactregistry.googleapis.com \
   cloudbuild.googleapis.com \
   run.googleapis.com

To verify the objective, click **Check my progress**.
Enable relevant APIs.

## Task 2. Test the application locally

In this task, you copy a sample Node.js application. Then, you build and run it locally in your Cloud Shell environment.

### Copy the application

1. Create an `app` directory, and make it the current working directory:

mkdir app && cd app
2. To copy the app from Cloud Storage, and extract it's files, execute the following command:

gcloud storage cp gs://cloud-training/CBL515/sample-apps/sample-node-app.zip . && unzip sample-node-app

### Install application dependencies

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `a1e47140514d2d77` | Provenance: `extracted_page`

1. Change to the app directory:

cd sample-node-app
2. To view the application source code, view the contents of the `server.js` file in the top-level directory:

cat server.js
   This is the main application entry point. This sample application is a basic retail service that provides an API that returns product data when requests are made to the application over HTTP.
3. To install the app's dependency modules locally, execute the following command:

npm install

### Test the application

1. To run the app locally, execute the following command:

node server.js

You should see the following output:

Sample-node-app listening on port 8080!
2. To open a second **Cloud Shell** terminal window, in the Cloud Shell navigation bar, click ().
3. Test the sample API by making a few HTTP requests to the application:

curl http://localhost:8080/service/products | jq
   We use the command line tool *jq* to parse and format the JSON response from the application.

The application should respond with a list of products:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `33319e4ebbb26100` | Provenance: `extracted_page`

[
   {
   "id": "1YMWWN1N4O",
   "name": "Home Barista Kit",
   "description": "Always wanted to brew coffee with Chemex and Aeropress at home?",
   "picture": "static/img/products/barista-kit.jpg",
   "cost": 124,
   "categories": [
   "cookware"
   ]
   },
   {
   "id": "L9ECAV7KIM",
   "name": "Terrarium",
   "description": "This terrarium will look great in your white painted living room.",
   "picture": "static/img/products/terrarium.jpg",
   "cost": 36.45,
   "categories": [
   "gardening"
   ]
   },
   {
   "id": "2ZYFJ3GM2N",
   "name": "Film Camera",
   "description": "This camera looks like it's a film camera, but it's actually digital.",
   "picture": "static/img/products/film-camera.jpg",
   "cost": 2245,
   "categories": [
   "photography",
   "vintage"
   ]
   },
   {
   "id": "LS4PSXUNUM",
   "name": "Metal Camping Mug",
   "description": "You probably don't go camping that often but this is better than plastic cups.",
   "picture": "static/img/products/camp-mug.jpg",
   "cost": 24.33,
   "categories": [
   "cookware"
   ]
   },
   {
   "id": "9SIQT8TOJO",
   "name": "City Bike",
   "description": "This single-gear bike probably cannot climb the hills of San Francisco.",
   "picture": "static/img/products/city-bike.jpg",
   "cost": 789.5,
   "categories": [
   "cycling"
   ]
   },
   {
   "id": "6E92ZMYYFZ",
   "name": "Air Plant",
   "description": "Have you ever wondered whether air plants need water? Buy one and figure out.",
   "picture": "static/img/products/air-plant.jpg",
   "cost": 12.3,
   "categories": [
   "gardening"
   ]
   }
   ]
4. Make a second API request to fetch a specific product by ID:

curl http://localhost:8080/service/products/1YMWWN1N4O | jq

The application should respond with details about the specific product:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `56ad5f2287c58364` | Provenance: `extracted_page`

{
   "id": "1YMWWN1N4O",
   "name": "Home Barista Kit",
   "description": "Always wanted to brew coffee with Chemex and Aeropress at home?",
   "picture": "static/img/products/barista-kit.jpg",
   "cost": 124,
   "categories": [
   "cookware"
   ]
   }
5. To exit the application, in the first Cloud Shell terminal window, type Ctrl+C.

## Task 3. Containerize the application with Cloud Build

Cloud Build is a service that executes your builds on Google Cloud. With Cloud Build, you can continuously build, test, and deploy your application by using a continuous integration and delivery (CI/CD) pipeline.

To provide instructions to Cloud Build, you create a build configuration file that contains a set of tasks. These instructions can configure builds to fetch dependencies, run unit and integration tests, perform static analysis, and create artifacts with build tools like docker, gradle, maven, and others.

In this task, you use Cloud Build to build a Docker container for your application, and push the resulting container image to a repository in Artifact Registry.

### Create the repository

1. On the Google Cloud console title bar, in the **Search** field, type **Artifact Registry**, click **Search**, and then click **Artifact Registry**.
2. Click the **( Pin)** next to **Artifact Registry**.
3. Click **Create Repository**.
4. In the **Create repository** page, provide the following information, and leave the remaining settings as their defaults:

|  |  |
   | --- | --- |
   | **Name** | **my-repo** |
   | **Format** | **Docker** |
   | **Location type** | **Region** |
   | **Region** |  |
5. Click **Create**, and wait for the repository to be created.

### Authenticate Docker to use the repository

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `8f4211eed6eac799` | Provenance: `extracted_page`

Before you can push images to the repository, you must configure Docker to authenticate requests to the repository in Artifact Registry.

1. To set up authentication to Docker repositories in the region , in Cloud Shell, run the following command:

gcloud auth configure-docker ${REGION}-docker.pkg.dev
2. When prompted, type **Y**.

### Create the build configuration file

To provide instructions to Cloud Build, you create a build configuration file that contains a set of tasks. These instructions can configure builds to fetch dependencies, run unit and integration tests, perform static analysis, and create artifacts with builders like docker, gradle, maven, and others.

1. Set an environment variable for the repository name:

REPO=${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo
2. Create the build configuration file:

cat > cloudbuild.yaml <<EOF
   steps:
   - name: 'gcr.io/cloud-builders/docker'
   args: [ 'build', '-t', '${REPO}/sample-node-app-image', '.' ]
   images:
   - '${REPO}/sample-node-app-image'
   EOF
3. View the `cloudbuild.yaml` file:

cat cloudbuild.yaml
   The build step builds a container image by using the docker builder from source code and the Dockerfile which are located in the current directory. The built image is then pushed to the repository in Artifact Registry.

### Build the container

1. To build the container with **Cloud Build**, execute the following command:

gcloud builds submit --region=$REGION --config=cloudbuild.yaml

Here's similar (partial) output from the command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `5396dcfb29fa042b` | Provenance: `extracted_page`

...
   ...
   b3389e626b47: Pushed
   38610c0cfc18: Pushed
   latest: digest: sha256:b6007afa5e8fb05d8ac617ddf5fee8d58cc6ba8901038c97f8e360520c5fdbf4 size: 3051
   DONE
   ----------------------------------------------------------------------------------------------------------------------------------------
   ID: f803a828-dc50-41cb-bc94-71dfb8c83648
   CREATE\_TIME: 2023-02-28T18:28:41+00:00
   DURATION: 1M23S
   SOURCE: gs://qwiklabs-gcp-02-26de4317fac8\_cloudbuild/source/1677608919.352478-c157fa4ae8544b3dbba23b5f29145286.tgz
   IMAGES: asia-east1-docker.pkg.dev/qwiklabs-gcp-02-26de4317fac8/my-repo/sample-node-app-image (+1 more)
   STATUS: SUCCESS

Cloud Build first uploads your application source code and other files from the specified directory to Cloud Storage. It then builds the container image that contains your application from the instructions specified in the build configuration and Dockerfile, tags the image with the specified image name, and pushes the image to the repository in Artifact Registry.

### View build history

1. On the Google Cloud console title bar, in the **Search** field, type **Cloud Build**, click **Search**, and then click **Cloud Build**.
2. For **Region**, select .
3. Click the build ID for the build at the top of the list.

The details of the build, including the build log, are displayed.

### View the container image in Artifact Registry

1. After the build command completes, in the Google Cloud console, in the navigation menu (), click **Artifact Registry > Repositories**.
2. Click the **my-repo** repository to display the **sample-node-app-image** container image.

To verify the objective, click **Check my progress**.
Build a container image with Cloud Build.

## Task 4. Deploy the container to Cloud Run

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `dc5721c8210f3367` | Provenance: `extracted_page`

With the container image built, you can now deploy it to Cloud Run. There are two approaches for deploying to Cloud Run:

- [Managed Cloud Run](https://cloud.google.com/run): A fully managed service model where the entire container lifecycle is managed by Cloud Run. You use this approach in this lab.
- [Cloud Run on Anthos](https://cloud.google.com/run/docs/gke/setup): Cloud Run with an extra layer of control, which lets you bring your own clusters and pods from GKE.

In this task, you deploy your container image to the fully managed Cloud Run service on Google Cloud.

1. To deploy the container image, in Cloud Shell, execute the following command:

gcloud run deploy sample-node-app --image ${REPO}/sample-node-app-image --region $REGION --allow-unauthenticated
   The *allow-unauthenticated* option enables access to the service without requiring any authentication.
2. After the command completes, in the Google Cloud console, in the navigation menu () click **Cloud Run**.
3. To display the details of the Cloud Run service, click the **sample-node-app** service name.

To verify the objective, Click **Check my progress**.
Deploy the container image to Cloud Run.

## Task 5. Test the application on Cloud Run

1. To verify that the service is running, and available to accept requests, in Cloud Shell, execute the following command:

gcloud run services list

The output of the command is similar to:

✔
   SERVICE: sample-node-app
   REGION: asia-east1
   URL: https://sample-node-app-dduno3adrq-uc.a.run.app
   LAST DEPLOYED BY: student-04-329a97f025fd@qwiklabs.net
   LAST DEPLOYED AT: 2023-02-28T22:21:04.803928Z
2. Extract the service URL into an environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/530/labs/620168
ID: `d119e76e68395070` | Provenance: `extracted_page`

SERVICE\_URL=$(gcloud run services describe sample-node-app --region=$REGION --format='value(status.url)'); echo "SERVICE\_URL=$SERVICE\_URL"
3. Invoke `curl` with the service's `service/products` endpoint and pipe the output to the `jq` command to format the response:

curl ${SERVICE\_URL}/service/products | jq

The output should be similar to that received from the application when you run it locally in an earlier task.

To verify the objective, click **Check my progress**.
Test the application that is deployed on Cloud Run.

## Congratulations!

In this lab, you:

- Used Cloud Build to create a Docker container image for your application, and deployed the container image to Cloud Run.
- You also tested the application locally and on Cloud Run to verify that it works as expected.

### Next Steps / Learn More

For more information, view the documentation on:

- [Cloud Build](https://cloud.google.com/build/docs/overview)
- [Cloud Run](https://cloud.google.com/run/)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 12, 2026**

**Lab Last Tested November 12, 2026**

Previous

Next

## 13. Features and use cases of Cloud Run (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620169

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Features and use cases of Cloud Run | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620169
ID: `a1f9c0e05a4f820e` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Features and use cases of Cloud Run | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620169

Download document

Previous

Next

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

### [recovered_document] document: 620169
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

## 14. Introduction to Google Kubernetes Engine (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620170

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Introduction to Google Kubernetes Engine | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `2989c1f1779074e7` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Introduction to Google Kubernetes Engine | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620170

Download document

Previous

Next

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `ee5e1cbb6be4138f` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Introduction to Cloud Run
02 Features and use cases of Cloud Run
03 Introduction to Google Kubernetes Engine
Let’s now discuss what is Google Kubernetes Engine.

## Page 2

Proprietary + Confidential
Google Kubernetes Engine (GKE)
Google Kubernetes Engine (GKE) is a fully managed Kubernetes service. Kubernetes 
is an open source container orchestration system for automating software 
deployment, scaling, and management. Originally designed by Google, the project is 
now maintained by the Cloud Native Computing Foundation (CNCF).
Google Kubernetes Engine provides a managed environment for deploying, 
managing, and scaling your containerized applications on Google infrastructure.
The GKE environment consists of multiple machines or nodes (specifically, Compute 
Engine instances) that are grouped together to form a cluster.

## Page 3

Proprietary + Confidential
Benefits of Google Kubernetes Engine (GKE)
There is a lot of work that goes into managing a container orchestration system like 
Kubernetes, from installation and provisioning to upgrades, scaling and meeting 
service level agreements (SLAs).
With Google Kubernetes Engine, you gain the benefit of advanced cluster 
management features that include:
● Easy cluster creation and management.
● Load balancing.
● Automatic scaling.
● Automatic upgrades of your cluster node software.
● Automatic repair to maintain node health and availability.
● Logging and monitoring with Google Cloud’s operations suite for cluster 
visibility.

## Page 4

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `cae62cdd2b8152b2` | Provenance: `recovered_local_resource`

Proprietary + Confidential
GKE Cluster architecture - Control plane
A GKE cluster consists of one or more control planes and worker machines called 
nodes. The control plane and nodes make up the Kubernetes cluster orchestration 
system. GKE manages the entire underlying infrastructure of clusters, including the 
control plane, nodes, and all system components. 
The control plane manages everything that runs on all of the cluster's nodes. The 
control plane schedules container workloads and manages the workloads' lifecycle, 
scaling, and upgrades. The control plane also manages network and storage 
resources for those workloads. The control plane and nodes communicate with each 
other using Kubernetes APIs.
The control plane is the unified endpoint for your cluster and runs the Kubernetes API 
server process (kube-apiserver) to handle API requests. To interact with the control 
plane, you make Kubernetes API calls using:
● HTTP/gRPC requests.
● Command-line clients such as kubectl, or the Google Cloud console.
The API server process is the hub for all communication for the cluster. All internal 
cluster components such as nodes, system processes, and application controllers act 
as clients of the API server.

## Page 5

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `2825dada1b8f5e43` | Provenance: `recovered_local_resource`

Proprietary + Confidential
GKE Cluster architecture - Nodes
Nodes are Compute Engine virtual machines (VMs) that run your containerized 
applications and other workloads.
A node runs the services necessary to support the containers that make up your 
cluster's workloads. These include the runtime and the Kubernetes node agent 
(kubelet), which communicates with the control plane, and is responsible for starting 
and running containers that are scheduled on the node.
A pod is the smallest deployable compute unit that you can create and manage in 
Kubernetes. A pod is a group of one or more containers with shared storage and 
network resources and a specification for how to run the containers.
Pods are not usually created directly, but instead are created using Kubernetes 
workload resources such as Deployments or Jobs.
Pods are ephemeral, disposable entities. When a Pod is created, it’s scheduled to run 
on a node in the cluster. The Pod remains on that node until it finishes execution, the 
Pod object is deleted, the Pod is evicted for lack of resources, or the node fails.

## Page 6

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `ecbf2b2cda3ad903` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Kubernetes Deployment
A Kubernetes Deployment:
Is a declarative way to create and manage 
pods and ReplicaSets in Kubernetes.
Defines a desired state of the pods in a 
cluster.
Is created using a YAML file (manifest) that 
specifies:
- A ReplicaSet with the number of pods.
- A selector label for choosing which pods 
to include in the deployment.
- Pods with their labels and containers in a 
template.
kind: Deployment
apiVersion: v1.1
Metadata:
name: frontend
spec:
replicas: 4
selector:
role: web
template:
metadata:
name: web
labels:
role: web
spec:
containers:
- name:  my-app
  image: my-app
- name:  nginx-ssl
  image: nginx
  ports: 
  - containerPort: 80
  - containerPort: 443
deployment
deployment name
number of pod replicas
pod selector
pod label
containers
1
2
3
With Kubernetes, you make API requests to specify the desired state for the objects in 
your cluster. Kubernetes attempts to constantly maintain that state.
Kubernetes lets you configure objects in the API either imperatively or declaratively.
A Deployment is a declarative way to create and manage pods in Kubernetes. It 
defines a ReplicaSet that specifies the desired number of pod replicas needed. The 
purpose of a ReplicaSet is to maintain a stable set of replica pods running at any 
given time.
The Deployment Controller in Kubernetes changes the actual state of the deployment 
to the desired state at a controlled rate.
A deployment is defined using a YAML file that specifies the desired number of pods 
and a selector label that identifies the pods to be included in the deployment. It also 
includes a specification that identifies the containers that will run in the pod.
The example Deployment manages 4 pod replicas with the role label set to “web.”

## Page 7

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `30aa2f3519186a8b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Kubernetes Service
node node node
A Kubernetes Service:
Is a network abstraction that provides a stable 
endpoint for a group of pods.
Allows other pods to reference its member 
pods as a unit and communicate with them.
Uses selectors to determine what pods they 
operate on. 
Provides a stable (fixed) IP address that lasts 
for the life of the service.
Provides load balancing across its member 
pods.
pod podpod
backend service
pod
frontend service
pod pod
1
2
3
4
5
In Kubernetes, a service is a network abstraction that defines a logical set of pods 
and a policy by which to access them. 
The set of pods targeted by a service is usually determined by a selector.
A service has a fixed IP address that lasts for the life of the service, even as the IP 
addresses of it’s member pods change.
Because a pod is ephemeral, its IP address changes as it is deleted and re-created. 
Therefore it doesn't make sense to use Pod IP addresses directly. 
Clients call the service IP address instead, and their requests are load-balanced 
across the pods that are members of the service.
The example shows a frontend service and a backend service of an application that is 
running on Kubernetes cluster. The member pods of the frontend service 
communicate with the pods in the backend service using its’ fixed IP address.

## Page 8

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `e8154d712d90651b` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Kubernetes Service manifest
A Kubernetes service is defined using a 
YAML file. 
The service definition file contains:
- kind of resource - Service
- service name
- pod selector
- service type
- source and target ports
kind: Service
apiVersion: v1.1
metadata:
name: frontend-svc
spec:
selector:
role: web
type: LoadBalancer
ports:
- name: http
  protocol: TCP
  port: 80
  targetPort: 80
service
service  name
pod selector
Load balancer
ports
1
2
Like other Kubernetes resources, a service is defined in a manifest file in yaml format.
In the example shown, the kind of resource is specified as a Service. The service is 
given a name; in this example it’s named frontend-svc. 
The service also has a selector set to the role: web. This selects all pods that have a 
role label set to web to be part of the frontend service.
The service type defined is LoadBalancer. A Load balancer service is externally 
accessible and can be reached by clients that know the DNS name or IP address of 
the service. In addition to LoadBalancer, two other types of services that are 
commonly used in Kubernetes are ClusterIP and NodePort. For a full list of service 
types view the documentation.
External clients call the service by using the load balancer's IP address and the TCP 
port specified by port value in the yaml. The request is forwarded to one of the 
member pods on the TCP port specified by the targetPort value.

## Page 9

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `ef5d1cb8baac4084` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Kubernetes Volume
container container
volume 
/mnt/vol
A volume in Kubernetes is a directory that is 
accessible to all of the containers in a pod.
A pod specifies the volumes that it contains, the 
path where containers mount the volume, the 
storage medium, and other information.
Ephemeral volume types have the same lifetimes 
as their enclosing pods, are created when the pod 
is created, and are removed when a pod is 
terminated.
Volume types backed by durable storage exist 
independent of the pod. Their data is preserved 
when the pod is terminated.
pod1
2
3
4
A Kubernetes Volume is a directory that is accessible to all of the containers in a pod. 
To use a volume, a pod specifies what volumes to provide for the pod and where to 
mount those into containers. After the volume is mounted, the containers in the pod 
are brought online and the rest of pod initialization is completed.
There are many different types of volumes in Kubernetes. ConfigMaps and Secrets, 
are types of volumes that are coupled to the life of the pod and cease to exist when 
the pod ceases to exist. Alternatively, a PersistentVolume has a lifecycle of its own, 
independent of the pod.
For full list of volume types and more information on their usage in GKE, view the 
documentation.
In addition to the Deployment, ReplicaSet, Service, Volume resource types, 
Kubernetes supports the DaemonSet, StatefulSet, Jobs, and others, including custom 
resource types. To learn more about these resource types, refer to the Kubernetes 
documentation.

## Page 10

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `caae8af3c3bc4cd3` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Developing applications for GKE
Cloud
Code
Code
Repository
Cloud
Build
Artifact
Registry GKE
kubectl
Now that you have some knowledge of what Kubernetes and GKE is, let’s discuss 
how you can develop and run your applications on Google Kubernetes Engine.
We start with developing your application code. You can use any source code editor 
or IDE for this, but to make the development process more efficient, you should use 
consider using tools that let you validate your code changes in the developer 
workspace.
Cloud Code is a set of IDE plugins for popular IDEs that make it easier to create, 
deploy, and integrate applications with Google Cloud. Cloud Code has built-in 
capabilities such as Kubernetes and Cloud Run explorers which enable you to 
visualize, and monitor your cluster resources.
With Code Repository, Cloud Build, and Container or Artifact Registry, and other 
Google Cloud tools such as Google Cloud Deploy and Skaffold, you can set up a 
continuous integration and continuous delivery pipeline that deploys your application 
to Google Kubernetes Engine.
Using the kubectl CLI, you can manage your Kubernetes cluster resources and 
application workloads.

## Page 11

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `fbec629cf75c6e5a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Development and deployment workflow
Trigger
Develop
Cloud Code
Build and Test
Cloud Build
Commit
Source 
Repository
Deploy
Cloud Deploy
Container image
Artifact Registry
Artifacts
Cloud Storage
Staging
GKE
Production
GKE
Approve
Manage
Monitor
Using Google Cloud tools, your development and deployment workflow would involve 
these steps:
1. Use Cloud Code or other editors to create your application source, and store 
your code in a source code repository such as Cloud Source Repositories, 
GitHub, or other.
2. Build your application using Cloud Build. Cloud Build lets you set up a CI 
pipeline that can be triggered from a commit to your source code repository. 
When a change is committed to the source repository, Cloud Build:
i. Rebuilds the application container image.
ii. Stores the image in Artifact Registry.
iii. Stores any build artifacts in a Cloud Storage bucket.
iv. Run tests on the container.
v. Calls Google Cloud Deploy to deploy the container to a staging 
environment which contains a GKE cluster.
3. If the build and tests are successful, use Cloud Deploy to promote the 
container to a production environment after approval.
4. Manage your application on GKE.
5. Monitor the performance of your application with Google Cloud's operations 
suite that includes integrated monitoring and logging for your application.
https://cloud.google.com/architecture/app-development-and-delivery-with-cloud-code-
gcb-cd-and-gke

## Page 12

### [recovered_document] document: 620170
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620170
ID: `8093c2b3da84c507` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Remember
Google Kubernetes Engine provides a managed 
environment for deploying, managing, and scaling 
your containerized applications.
A GKE cluster consists of one or more control planes 
and worker machines called nodes.
The control plane schedules container workloads and 
manages the workloads' lifecycle on the nodes.
A pod is a group of one or more containers, and is the 
smallest deployable compute unit in Kubernetes.
In Kubernetes, you configure various kinds of objects 
in the API either imperatively or declaratively.
1
2
3
4
5
In summary:
● Google Kubernetes Engine is a fully managed Kubernetes service that 
provides a managed environment for deploying, managing, and scaling your 
containerized applications on Google infrastructure.
● A GKE cluster consists of one or more control planes and worker machines 
called nodes. A zonal cluster has a single control plane running in one zone, 
while a regional cluster has multiple replicas of the control plane, running in 
multiple zones within a given region.
● The control plane schedules container workloads and manages the workloads' 
lifecycle, scaling, upgrades, network, and storage resources.
● A pod is a group of one or more containers, and is the smallest deployable 
compute unit that you can create and manage in Kubernetes.
● In Kubernetes, you configure various kinds of objects in the API either 
imperatively or declaratively.

## 15. Container-Optimized OS (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620171

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Container-Optimized OS | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620171
ID: `cdac17327dbda122` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Container-Optimized OS | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620171

Download document

Previous

Next

### [recovered_document] document: 620171
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620171
ID: `7ecb912d5e26596a` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Agenda
01 Introduction to Cloud Run
02 Features and use cases of Cloud Run
03 Introduction to Google Kubernetes Engine
04 Container-Optimized OS
In this section, we briefly discuss Container-Optimized OS, which is another operating 
system for running containerized applications.

## Page 2

Proprietary + Confidential
Container-Optimized OS
Optimized for running Docker containers.
1
2
3
An operating system image for Compute Engine 
VMs  to run containerized applications.
Maintained by Google and based on the 
open source Chromium OS project.
Container-Optimized OS is:
In addition to Cloud Run and Google Kubernetes Engine, Google Cloud offers 
Container-Optimized OS, an operating system that you can use to run containerized 
applications.
Container-Optimized OS is an image for Compute Engine VMs that is optimized for 
running Docker containers.
Container-Optimized OS is maintained by Google and is based on the open source 
Chromium OS project. With Container-Optimized OS, you can start your Docker 
containers on Google Cloud quickly, and run them efficiently, and securely.

## Page 3

### [recovered_document] document: 620171
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620171
ID: `69103be8a375cc4f` | Provenance: `recovered_local_resource`

Proprietary + Confidential
Container-Optimized OS - Benefits and Limitations
Limitations:
Benefits:
 A package manager is not included.
Non-containerized applications are not 
supported.
Third-party kernel modules or drivers 
cannot be installed.
Not supported outside of Google 
Cloud.
Run containers when VM is created.
Reduced attack surface
Default security settings
Automatic updates
Here are some features and benefits of Container-Optimized OS:
● Run containers out of the box: Container-Optimized OS instances come 
pre-installed with the Docker runtime and cloud-init. With a 
Container-Optimized OS instance, you can bring up your Docker container at 
the same time you create your VM, with no on-host setup required.
● Smaller attack surface: Container-Optimized OS has a smaller footprint, 
reducing your instance's potential attack surface.
● Locked-down by default: Container-Optimized OS instances include a 
locked-down firewall and other security settings by default.
● Automatic Updates: Container-Optimized OS instances are configured to 
automatically download weekly updates in the background; only a reboot is 
necessary to use the latest updates.
There are also some limitations of Container-Optimized OS:
● A package manager is not included, so you'll be unable to install software 
packages directly on an instance. However, you can use CoreOS toolbox to 
install and run debugging and admin tools in an isolated container.
● Container-Optimized OS does not support execution of non-containerized 
applications.
● The Container-Optimized OS kernel is locked down, so you'll be unable to 
install third-party kernel modules or drivers.
● Container-Optimized OS is not supported outside of the Google Cloud

## Page 4

● environment.

## Page 5

### [recovered_document] document: 620171
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620171
ID: `c32d67a64012de4a` | Provenance: `recovered_local_resource`

Proprietary + Confidential
When to use Container-Optimized OS
Might not be the right choice if:
Consider using when you need:
 Your application is not containerized.
Your containerized application depends 
on kernel modules, drivers, and other 
packages that are not available.
Your image and application must be 
supported on platforms other than 
Google Cloud.
To run Docker containers with minimal 
setup. 
A secure operating system with a small 
footprint to run containers.
To run Kubernetes on Compute Engine 
instances.
You should consider using Container-Optimized OS as the operating system for your 
Compute Engine instance if:
● You need to run Docker containers with minimal setup.
● You need a secure operating system with a small footprint to run containers.
● You need to run Kubernetes on your Compute Engine instances.
Container-Optimized OS may not be the right choice if:
● Your application is not containerized, or your containerized application 
depends on kernel modules, drivers, and other additional packages that are 
not available in Container-Optimized OS.
● You want your image and application to be fully supported on platforms other 
than Google Cloud.
Compute Engine provides images for other popular operating systems, including 
images that are optimized for containers. To learn about other operating systems that 
you can use to run containerized applications on Google Cloud, view the 
documentation.

## 16. Quiz (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/530/quizzes/620172

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Quiz | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/quizzes/620172
ID: `228a205a0fc08147` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Quiz | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/quizzes/620172

### Quiz

Previous

Next

## 17. Module review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620173

### [page] Introduction to Cloud Run and Google Kubernetes Engine - Module review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620173
ID: `3305a4648756269e` | Provenance: `extracted_page`

# Introduction to Cloud Run and Google Kubernetes Engine - Module review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620173

Download document

Previous

Next

### [recovered_document] document: 620173
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620173
ID: `288775fade9e30bf` | Provenance: `recovered_local_resource`

## Page 1

Proprietary + Confidential
Review:
Introduction to
Cloud Run and Google 
Kubernetes Engine
Let’s review the topics that were discussed in this module.

## Page 2

Proprietary + Confidential
GKE or Cloud Run ?
● Rich ecosystem of Kubernetes 
tools and vendors
● Offers advanced scalability and 
configuration
● Full control of container 
orchestration, networking, 
storage, logging, monitoring.
● Supports stateful use cases.
● No need to manage 
clusters.
● Low level of control is not 
required.
● Improves developer 
productivity.
● Scalable, serverless 
platform for stateless 
applications.
But first, let’s briefly discuss how you can choose to use Google Kubernetes Engine 
or Cloud Run.
To take advantage of the rich ecosystem of tooling and third party vendors around 
Kubernetes, you should consider adopting GKE. 
GKE offers advanced scalability and configuration, and keeps you in control over all 
aspects of your container orchestration including networking, storage, logging and 
monitoring.
GKE also supports stateful use cases of your application.
If you don’t need this level of control, and you want to deploy your services without 
worrying about managing clusters, while keeping developer productivity a top priority, 
you should pick Cloud Run.
Cloud Run is a scalable, serverless platform for stateless containerized applications 
and microservices. Since it deploys and run containers, you can develop your code in 
any language, and use tools and frameworks to build your application into container 
images that can be deployed on Cloud Run.
Cloud Run and GKE work well together. You can always change course later with 
limited effort.
Blog post.

## Page 3

### [recovered_document] document: 620173
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620173
ID: `d8bd7e7623e5dbd5` | Provenance: `recovered_local_resource`

Proprietary + Confidential
In this module, you learned about:
Cloud Run
Use cases for Cloud Run
Google Kubernetes Engine
Container-Optimized OS
01
02
03
04
In this module, we first introduced you to Cloud Run.
Cloud Run is a managed serverless product on Google Cloud that runs and 
autoscales containers on-demand. You can deploy any containerized application to 
Cloud Run that handles web requests. To build and deploy container images, you can 
employ a source-based or container-based workflow. Cloud Run handles HTTPS 
requests to your application.
We also discussed some of the scenarios for using Cloud Run such as, REST APIs, 
ecommerce websites, microservices, and event-based workflows.
You learned about Google Kubernetes Engine (GKE), which is a fully managed 
Kubernetes service. GKE provides a managed environment for deploying, managing, 
and scaling your containerized applications using Google infrastructure.
The GKE environment consists of multiple machines or nodes that are grouped 
together to form a cluster. A cluster contains of a control plane and worker nodes that 
run pods. A pod is a group of one or more containers that run your application.
You also learned about Container-Optimized OS, which is an image for Compute 
Engine VMs that is optimized for running Docker containers.

## 18. Course review (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620174

### [page] Course review - Course review | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620174
ID: `9b94a58f60aad1b4` | Provenance: `extracted_page`

# Course review - Course review | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620174

Download document

Previous

Next

### [recovered_document] document: 620174
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620174
ID: `6f6064a6dd3971d5` | Provenance: `recovered_local_resource`

## Page 1

Review: Developing 
Containerized 
Applications on 
Google Cloud
Congratulations on completing this course on Developing Containerized Applications 
on Google Cloud.
Let’s review the topics that were discussed and the skills you gained in this course.

## Page 2

Build container images
With Docker
Build a container 
image with a 
Dockerfile.
With Buildpacks
Build a container 
image with Google 
Cloud’s buildpacks.
By completing this course, you learned about containers, and container images. You 
learned how to build and package container images for your application with Docker, 
and with Google Cloud’s buildpacks.

## Page 3

### [recovered_document] document: 620174
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620174
ID: `85c3cbd384c6307c` | Provenance: `recovered_local_resource`

Continuous integration and delivery
Skaffold
Command line tool 
used to continuously 
deploy containers to 
your local or remote 
Kubernetes cluster, 
Docker environment, 
or Cloud Run project.
Cloud Build
Service to 
continuously build, 
test, and deploy your 
application using a 
CI/CD pipeline.
Artifact
 Registry
Service to store and 
manage container 
images in private 
repositories. 
We discussed tools like Skaffold, Cloud Build, and Artifact Registry that can be used 
to implement your CI/CD process to build, test, and deploy containers.
Skaffold handles the workflow for building, and deploying your application, and 
provides building blocks for creating CI/CD pipelines. Skaffold can be used to 
continuously deploy containers to your local or remote Kubernetes cluster, Docker 
environment, or Cloud Run project.
Cloud Build is a service that executes your builds on Google Cloud. With Cloud 
Build, you can continuously build, test, and deploy your application using a 
CI/CD pipeline.
Artifact Registry is a service that is used to store and manage software artifacts in 
private repositories, including container images, and software packages. Artifact 
Registry integrates with Cloud Build to store the packages and container images from 
your builds.

## Page 4

Best practices
● Remove unnecessary tools, and build the 
smallest image possible.
● Run the application as a non-root user.
● Create container images with common layers.
● Scan your container images for software 
vulnerabilities
By completing this course, you have the knowledge to implement best practices when 
building your container images, and securely running your containerized applications.

## Page 5

### [recovered_document] document: 620174
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620174
ID: `ed3cf5fb64dc354c` | Provenance: `recovered_local_resource`

Cloud Run
● Fully managed compute 
platform for deploying and 
running containers.
● Improves developer 
productivity.
● Scalable, serverless 
platform for stateless 
applications.
We discussed Cloud Run, a fully managed compute platform that lets you deploy and 
run containers directly on top of Google's scalable infrastructure.
Cloud Run works well with other services on Google Cloud, so you can build 
full-featured applications without spending too much time operating, configuring, and 
scaling your Cloud Run service.

## Page 6

Google Kubernetes Engine
● Managed Kubernetes service
● Offers advanced scalability and 
configuration
● Full control of container 
orchestration, networking, 
storage, logging, monitoring.
● Supports stateful use cases.
We also discussed Google Kubernetes Engine, a managed Kubernetes service for 
deploying, managing, and scaling your containerized applications on Google 
infrastructure.

## Page 7

What’s next?
Now that you’ve completed this course on developing containerized applications on 
Google Cloud, you might consider learning more about other services such as Cloud 
Run, Google Kubernetes Engine, and about Service Orchestration and Choreography 
on Google Cloud.
Some of these courses are part of a set of courses in the Professional Cloud 
Developer Certification Learning Path that you can subscribe to, and expand your 
knowledge and skills on Google Cloud.

