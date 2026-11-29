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