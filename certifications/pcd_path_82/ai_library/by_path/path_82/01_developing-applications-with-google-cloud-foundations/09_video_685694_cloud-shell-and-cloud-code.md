# Cloud Shell and Cloud Code

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685694` (kind: `video`, order: 9)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685694, https://www.youtube.com/watch?v=uHDJwxtIB1g

## [page] Getting started with Google Cloud development - Cloud Shell and Cloud Code | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685694
ID: `96fcc7135260aa5b` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Cloud Shell and Cloud Code | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685694

Previous

Mark as completed
Next

## [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 0.0-112.36s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=0s
ID: `de764cf02e4516ab` | Provenance: `whisper_hq`

Finally, we look at Cloud Shell and Cloud Code. Cloud Shell is a free admin machine with browser-based command line access that is used from the Google Cloud console. It provides you with a temporary virtual machine instance that has five gigabytes of persistent disk storage. When you start Cloud Shell, it provisions a compute engine virtual machine that runs a Debian-based Linux operating system. Cloud Shell instances are provisioned on a per-user, per-session basis. The instances persist only while your Cloud Shell session is active and terminate after an hour of inactivity. When a new instance needs to be provisioned, it retains the persistent disk that was used with the previous instance. The Google Cloud SDK comes pre-installed in Cloud Shell with built-in authorization to your Google Cloud projects and resources. Cloud Shell comes with a built-in code editor based on Thea that you can use to browse directories and view and edit files within your VM. You can use Cloud Code to help you develop your cloud applications in your favorite integrated development environment or IDE. Cloud Code is a set of IDE plugins that make it easier to create, deploy, and debug cloud applications for Google Cloud. Cloud Code is available for the Cloud Shell Editor, Visual Studio Code, and the JetBrains IDEs which include IntelliJ for Java and PyCharm for Python development. Cloud Code streamlines common workflows within the IDE by merging non-trivial tasks into a simple user interface inside your IDE. Cloud Code integrates with Secret Manager, which is Google Cloud's service for securely storing passwords, keys, certificates, and other sensitive data. This integration lets you manage your sensitive data within the IDE. You can also manage cloud APIs from the IDE.

## [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 112.36-223.76s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=112s
ID: `301501b685fb2ac1` | Provenance: `whisper_hq`

You can browse the available cloud APIs and see Cloud Client Library documentation specific to your programming language. You can also find and copy code samples that use the cloud APIs. Cloud Code for Kubernetes lets you develop your Kubernetes application in your IDE. You can run and debug your applications in a local cluster or on Google Kubernetes Engine or GKE. Cloud Code's Kubernetes Explorer provides you with an easy way to visualize and manage your Kubernetes resources within the IDE. You don't need to remember the associated CLI commands. For example, you can right-click on a pod and stream its logs or open an interactive terminal. If you have developed or deployed Kubernetes applications, you know that YAML configuration files for Kubernetes can be complex and require detailed schemas. Cloud Code's YAML authoring assistance simplifies the process of creating and editing these configuration files by providing autocomplete and inline documentation. Cloud Code also works with Cloud Run. Google Cloud's fully managed serverless product with auto-scaling that scales down to zero. You can use Cloud Code to develop your Cloud Run service and then use the Cloud Run emulator to run and debug it locally. When you're ready to deploy your service, you can deploy it from the IDE. You can also use Cloud Run Explorer to manage your Cloud Run services from the IDE. The gcloud CLI includes local emulators for several of the Google Cloud services that you can use in your applications. you can use the gcloud beta emulators command to install and manage emulators. You do not need to change your application code when you switch between using a local emulator and the Google Cloud Service. When you set specified environment variables, cloud client libraries used by your application

## [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 223.76-313.96s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=223s
ID: `17922c43f551ca68` | Provenance: `whisper_hq`

will automatically connect to the local emulator instead of the Google Cloud Service. The local emulators let you develop your code without requiring a connection to the corresponding services, and you will not consume project resources. Local emulators are currently available for Bigtable, Firestore, Firestore in Datastore mode, PubSub, and Spanner. Cloud Workstations provides fully managed and secure cloud-based development environments for Google Cloud. Instead of requiring your developers to install software and run setup scripts, you can create a workstation configuration that specifies your environment in a reproducible way. Developers can access fast and consistent development environments anytime and anywhere using a browser, SSH, or a local IDE. Cloud Workstations supports any code editors and applications that can be run in a container. IT admins can easily provision, scale, manage, and secure cloud development environments for all developers on the team. Environments are consistent, no matter where the developers are located or what type of computer and network they use. Cloud Workstations runs on ephemeral compute engine VMs and can be started or stopped on demand or when the IDE is idle to improve cost savings. The IDE runs on customer-owned VMs and persistent disks inside the customer VPC, ensuring that the developer machines and code are secure.

