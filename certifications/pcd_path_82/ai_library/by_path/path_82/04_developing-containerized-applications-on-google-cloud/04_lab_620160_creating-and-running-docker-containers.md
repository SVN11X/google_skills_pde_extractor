# Creating and Running Docker Containers

- Module: Developing Containerized Applications on Google Cloud (`course_templates_530`)
- Submodule: `lab_620160` (kind: `lab`, order: 4)
- Chunks: 14 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/530/labs/620160

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

## [page] Overview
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

