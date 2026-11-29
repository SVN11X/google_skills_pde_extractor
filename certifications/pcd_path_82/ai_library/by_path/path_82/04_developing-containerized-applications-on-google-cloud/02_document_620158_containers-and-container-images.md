# Containers and container images

- Module: Developing Containerized Applications on Google Cloud (`course_templates_530`)
- Submodule: `document_620158` (kind: `document`, order: 2)
- Chunks: 10 | Kinds: page, recovered_document
- Sources: https://partner.skills.google/paths/82/course_templates/530/documents/620158

## [page] Introduction to containers - Containers and container images | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/530/documents/620158
ID: `8aefdaa7985b747b` | Provenance: `extracted_page`

# Introduction to containers - Containers and container images | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/530/documents/620158

Download document

Previous

Next

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

## [recovered_document] document: 620158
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

