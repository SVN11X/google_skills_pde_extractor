# 07. Serverless Data Processing with Dataflow: Foundations

- Path: `16` | Module ID: `course_templates_218`
- Submodules: 26 | Total chunks: 60

## Tabla de contenidos

- 00. Serverless Data Processing with Dataflow: Foundations (`overview`, 1 chunks)
- 01. Course Introduction (`video`, 2 chunks)
- 02. Beam and Dataflow Refresher (`video`, 2 chunks)
- 03. Beam Portability (`video`, 3 chunks)
- 04. Runner v2 (`video`, 2 chunks)
- 05. Container Environments (`video`, 2 chunks)
- 06. Cross-Language Transforms (`video`, 2 chunks)
- 07. Quiz (`quiz`, 1 chunks)
- 08. Dataflow (`video`, 2 chunks)
- 09. Dataflow Shuffle Service (`video`, 2 chunks)
- 10. Dataflow Streaming Engine (`video`, 2 chunks)
- 11. Flexible Resource Scheduling (`video`, 2 chunks)
- 12. Quiz (`quiz`, 1 chunks)
- 13. IAM (`video`, 5 chunks)
- 14. Quotas (`video`, 4 chunks)
- 15. Quiz (`quiz`, 1 chunks)
- 16. Data Locality (`video`, 4 chunks)
- 17. Shared VPC (`video`, 2 chunks)
- 18. Private IPs (`video`, 2 chunks)
- 19. CMEK (`video`, 3 chunks)
- 20. Setup IAM and Networking for your Dataflow Jobs (`lab`, 6 chunks)
- 21. Quiz (`quiz`, 1 chunks)
- 22. Course Summary (`video`, 4 chunks)
- 23. Additional Resources (`document`, 2 chunks)
- 99. Your Next Steps (`badge`, 1 chunks)
- 99. Google Cloud Learning | Evaluation (`survey`, 1 chunks)

## 00. Serverless Data Processing with Dataflow: Foundations (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/218

### [page] Serverless Data Processing with Dataflow: Foundations
Source: https://www.skills.google/paths/16/course_templates/218
ID: `3ed6cb2f34c08886` | Provenance: `extracted_page`

# Serverless Data Processing with Dataflow: Foundations

Origen: https://www.skills.google/paths/16/course_templates/218

Course

# Serverless Data Processing with Dataflow: Foundations

3 hours

Intermediate

Updated 6 months ago

Start

108

This course is part 1 of a 3-course series on Serverless Data Processing with Dataflow. In this first course, we start with a refresher of what Apache Beam is and its relationship with Dataflow. Next, we talk about the Apache Beam vision and the benefits of the Beam Portability framework. The Beam Portability framework achieves the vision that a developer can use their favorite programming language with their preferred execution backend. We then show you how Dataflow allows you to separate compute and storage while saving money, and how identity, access, and management tools interact with your Dataflow pipelines. Lastly, we look at how to implement the right security model for your use case on Dataflow.

Earn a badge today!

## 01. Course Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520329, https://www.youtube.com/watch?v=iCILVzFonR4

### [page] Introduction - Course Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520329
ID: `ae3069ff1e9ce0eb` | Provenance: `extracted_page`

# Introduction - Course Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520329

Previous

Mark as completed
Next

### [video_transcript] Video iCILVzFonR4
Source: https://www.youtube.com/watch?v=iCILVzFonR4
Time: 0.3-109.4s | https://www.youtube.com/watch?v=iCILVzFonR4&t=0s
ID: `d1191ba540b53b59` | Provenance: `whisper_hq`

Hi, and welcome to the first installment of the Serverless Data Processing with Dataflow series, Dataflow Foundations. My name is Mehran Nazir, and I'm a product manager with Dataflow. The Serverless Data Processing with Dataflow core series builds on the concepts covered in the data engineering specialization. We introduced core Dataflow principles when exploring how to build batch data pipelines on Google Cloud. We also covered streaming basics, concepts like windowing, triggers, and watermarks while learning how to build resilient streaming systems using Dataflow. This course series expands on those concepts with three additional courses, Foundations, which will cover the fundamentals of the Apache Beam and Dataflow model, Developing Pipelines, which will provide a comprehensive review of the Apache Beam SDK, and Operations, which will equip learners with the tools to run your Dataflow pipelines at scale. In this course, we will do a deep dive on foundations. Let's review the outline for the Dataflow Foundations course. First, we will do a quick refresh on the Apache Beam programming model and Google's Dataflow managed service. Next, we will learn about the Beam Portability Framework, which allows users to write pipelines in their preferred programming language and run on their desired execution engine. In the next module, we will learn about Dataflow's premium backends that separate compute and storage for maximum performance. We will then explore how IAM, quotas, and permissions work together to enable Dataflow pipelines. Finally, we will review the main security features that are available with Dataflow and how to implement them. To conclude, we will summarize the main concepts covered in the Foundations course.

## 02. Beam and Dataflow Refresher (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520330, https://www.youtube.com/watch?v=7k3NJfGXpoE

### [page] Introduction - Beam and Dataflow Refresher | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520330
ID: `e133e6a443714ae8` | Provenance: `extracted_page`

# Introduction - Beam and Dataflow Refresher | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520330

Previous

Mark as completed
Next

### [video_transcript] Video 7k3NJfGXpoE
Source: https://www.youtube.com/watch?v=7k3NJfGXpoE
Time: 0.16-91.44s | https://www.youtube.com/watch?v=7k3NJfGXpoE&t=0s
ID: `80d99de2f8fd38c4` | Provenance: `whisper_hq`

Hi, I'm Federico Patota, a cloud consultant here at Google. In this section, we will revisit some concepts on the relationship between Apache Beam and Dataflow, and we will see why customers value Dataflow so much. Apache Beam is an open-source unified programming model to define both batch and streaming processing pipelines. To create a pipeline, you can use the Beam SDK of the language of your choice to build a program that defines your data processing pipeline. BIM SDKs use the same classes to represent both batch and streaming data sources, and the same transforms to operate on that data. We will talk more about this in the next course on developing pipelines. A pipeline can be run locally on your computer, remotely on a virtual machine in a data center, or by using the services of a cloud provider. To decide which will be the engine powering your pipeline, you need to specify a runner. Each runner has its own configuration and it is associated with a backend service. As you might know already, Dataflow is one of the runners available in Apache Beam. It is a fully managed data processing service with automated provisioning and management of processing resources. Dataflow includes resource autoscaling and dynamic work rebalancing to maximize resource usage and automatically optimize your pipeline execution. It is part of the Google Cloud ecosystem and uses horizontal services like logging and monitoring. Dataflow allows you to separate compute and storage resources. We will cover this more in detail in another module of this course.

## 03. Beam Portability (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520331, https://www.youtube.com/watch?v=mEt-T951mUY

### [page] Beam Portability - Beam Portability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520331
ID: `803a4819fe9550b2` | Provenance: `extracted_page`

# Beam Portability - Beam Portability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520331

Previous

Mark as completed
Next

### [video_transcript] Video mEt-T951mUY
Source: https://www.youtube.com/watch?v=mEt-T951mUY
Time: 0.32-114.92s | https://www.youtube.com/watch?v=mEt-T951mUY&t=0s
ID: `60c383434c73b606` | Provenance: `whisper_hq`

Hi and welcome back! Now you will learn about BIM Portability. This module is made up of four sections. In this video we talk about the BIM Portability framework. To better understand the purpose of BIM Portability we can start with the vision behind it. The BIM vision is to provide a comprehensive portability framework for data processing pipelines. One that allows you to write your pipeline once in the programming language of your choice and run it with minimal effort on the execution engine of your choice with apache beam you can define your pipeline in popular languages like java python go sql with beam you also have the flexibility to move your data processing pipeline from your on-premise environment to dataflow on google cloud or any other clouds there is no vendor lock-in at the same time we believe that dataflow offers the most compelling experience across all of the runners the portability framework is a language agnostic way of representing and executing beam pipelines it introduces well-defined language neutral data structures and protocols between the sdks and the runners this interoperability layer is called portability api and enables you to use the language of your choice with the runner of your choice thus ensuring that sdks and runners can work with each other uniformly moreover because docker containerization is used you can customize the execution environment running on the worker nodes of the backend service portability brings several additional benefits let's review them together with portability every runner can work with every supported language containerization allows us a configurable hermetic worker environment. You can have multi-language pipelines and cross-language transforms because of the language agnostic representation of pipelines

### [video_transcript] Video mEt-T951mUY
Source: https://www.youtube.com/watch?v=mEt-T951mUY
Time: 114.92-132.48s | https://www.youtube.com/watch?v=mEt-T951mUY&t=114s
ID: `44560833734b2392` | Provenance: `whisper_hq`

and the isolated environment of each operation. And all of this will bring you a faster delivery of new features available in the SDKs because with portability, every time a new functionality is added to a supported language, it will automatically be available to all the orders.

## 04. Runner v2 (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520332, https://www.youtube.com/watch?v=T_zvtYU09n0

### [page] Beam Portability - Runner v2 | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520332
ID: `de55c6eeca4df1b0` | Provenance: `extracted_page`

# Beam Portability - Runner v2 | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520332

Previous

Mark as completed
Next

### [video_transcript] Video T_zvtYU09n0
Source: https://www.youtube.com/watch?v=T_zvtYU09n0
Time: 0.16-34.48s | https://www.youtube.com/watch?v=T_zvtYU09n0&t=0s
ID: `d8fdc1504efc3ee5` | Provenance: `whisper_hq`

Let's talk about Dataflow Runner v2. To use the portability features mentioned earlier, you must use the Dataflow Runner v2. This new version of the Dataflow Runner uses a more efficient and portable worker architecture based on the Apache Beam portability framework. As we will discuss in detail in a moment, it supports custom containers, multi-language pipelines, and cross-language transforms. This runner is packaged together with the Dataflow Shuffle service and the streaming engine that you will see more in-depth in the next module. To enable it, please refer to Dataflow official documentation.

## 05. Container Environments (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520333, https://www.youtube.com/watch?v=oazNZHmB6_Y

### [page] Beam Portability - Container Environments | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520333
ID: `7168826ade5aa5ce` | Provenance: `extracted_page`

# Beam Portability - Container Environments | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520333

Previous

Mark as completed
Next

### [video_transcript] Video oazNZHmB6_Y
Source: https://www.youtube.com/watch?v=oazNZHmB6_Y
Time: 0.32-89.72s | https://www.youtube.com/watch?v=oazNZHmB6_Y&t=0s
ID: `d80055d2b1af9bc6` | Provenance: `whisper_hq`

In this video we'll look at container environments. The Beam SDK runtime environment can be containerized with Docker to isolate it from other runtime systems. Each user operation has an associated environment in which to execute. Typically, supported SDKs provide a default environment that you can further customize. Because of containerization you can benefit from ahead-of-time installation, you can include arbitrary dependencies and even further customization is possible now let's see how you can run your pipeline with custom containers to use this feature you need to have the apache beam sdk version 2.25.0 or later installed if you want to test your pipeline locally you also need to have docker installed to create a custom container image create a docker file in which you specify the apache beam image as the parent image then add your own customizations after creating your custom docker file you need to build the image and push it to a container registry to do so you need to specify your project the name of the image repository the tag that you want to associate with your image and the image registry host name then you can use either cloud or Docker to build the image and push it to a container registry like gcr.io. Finally, you can launch your Dataflow job by referencing the regular parameters and the location of the custom container image.

## 06. Cross-Language Transforms (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520334, https://www.youtube.com/watch?v=yZw9gVpCm6g

### [page] Beam Portability - Cross-Language Transforms | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520334
ID: `eada02827645d008` | Provenance: `extracted_page`

# Beam Portability - Cross-Language Transforms | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520334

Previous

Mark as completed
Next

### [video_transcript] Video yZw9gVpCm6g
Source: https://www.youtube.com/watch?v=yZw9gVpCm6g
Time: 0.37-84.23s | https://www.youtube.com/watch?v=yZw9gVpCm6g&t=0s
ID: `d1fe21521c90db47` | Provenance: `whisper_hq`

In this video we look at cross-language transforms. With the language-agnostic representation of pipelines and the possibility to specify the environment of each operation, you are no longer limited to a single language in a given pipeline. Portability makes it possible for you to run multi-language pipelines that leverage the respective benefits of the individual SDKs. For example, you can now write a Python pipeline while using IEO connectors that were are only available in Java. Or if you want to use a TensorFlow extended block of code for a machine learning model in your Java pipeline, you can now use a cross-language transform. Let's go through an example together. The code you see represents a part of a Python streaming pipeline. The read from Kafka transform imported from the Apache Beam IO Kafka module is a cross-language transform implemented using the Beam Java SDK. Under the hood, to make Java transforms available to a Dataflow Python pipeline, the Apache Beam Python SDK starts up a local Java service on your computer to create and inject the appropriate Java pipeline fragments into your Python pipeline. Then, the SDK downloads and stages the necessary Java dependencies needed to execute these transforms. And at runtime, the Dataflow workers will execute the Python and Java code simultaneously to run your pipeline.

## 07. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/218/quizzes/520335

### [page] Beam Portability - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/quizzes/520335
ID: `b4009116267f5c93` | Provenance: `extracted_page`

# Beam Portability - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/quizzes/520335

### Quiz

Previous

Next

## 08. Dataflow (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520336, https://www.youtube.com/watch?v=v0D8x62w4Zo

### [page] Separating Compute and Storage with Dataflow - Dataflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520336
ID: `f208d616e8e71d92` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520336

Previous

Mark as completed
Next

### [video_transcript] Video v0D8x62w4Zo
Source: https://www.youtube.com/watch?v=v0D8x62w4Zo
Time: 0.16-83.76s | https://www.youtube.com/watch?v=v0D8x62w4Zo&t=0s
ID: `b48d5c38c6043bd0` | Provenance: `whisper_hq`

now let's discuss how to separate compute and storage with dataflow this module contains four sections in this video we talk about dataflow dataflow allows you to execute your beam pipelines on google cloud there are several reasons why our customers love dataflow so much first it's because it is fully managed and auto-configured second dataflow optimizes the graph execution by fusing operations efficiently and by not waiting for previous steps to finish before starting a new one unless there is a dependency involved third auto scaling happens step by step in the middle of a pipeline job as a job needs more resources it receives them automatically you don't have to manually scale resources to match job needs and you don't pay for vm resources that aren't being used dataflow will turn down the workers as the job demand decreases all of this happens while maintaining strong streaming semantics aggregations like sums and counts are correct even if the input source send duplicate records as we mentioned in a previous course dataflow can also handle late arriving records with intelligent watermarking now let's talk about how to separate compute and storage and save money and time with dataflow Shuffle Service, Dataflow Streaming Engine, and Flexible Resource Scheduling.

## 09. Dataflow Shuffle Service (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520337, https://www.youtube.com/watch?v=dV9RkG-3nh0

### [page] Separating Compute and Storage with Dataflow - Dataflow Shuffle Service | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520337
ID: `6df64fc985a7fd36` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow Shuffle Service | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520337

Previous

Mark as completed
Next

### [video_transcript] Video dV9RkG-3nh0
Source: https://www.youtube.com/watch?v=dV9RkG-3nh0
Time: 0.16-78.88s | https://www.youtube.com/watch?v=dV9RkG-3nh0&t=0s
ID: `01821ecbefeeef16` | Provenance: `whisper_hq`

In this video, we look at the Dataflow Shuffle service. A shuffle is a Dataflow-based operation behind transforms such as group-by-key, co-group-by-key, and combine. The Dataflow shuffle operation partitions and groups data by key in a scalable, efficient, fault-tolerant manner. Currently, Dataflow uses a shuffle implementation that runs entirely on worker virtual machines and consumes worker CPU, memory, and persistent disk storage. The service-based Dataflow shuffle feature, available for batch pipelines only, moves the shuffle operations out of the worker VMs and into the Dataflow service backend. With the Dataflow shuffle service you will have faster execution time of batch pipelines for the majority of the job types. The worker nodes will benefit from a reduction in consumed CPU, memory and persistent disk storage resources. And your pipelines will have better autoscaling because the worker nodes VMs no longer hold any Shuffle data and can therefore be scaled down earlier. Also, because of the service, you will get better fault tolerance. An unhealthy VM holding Dataflow Shuffle data will not cause the entire job to fail, which would happen without the feature. See the Dataflow official documentation to learn how to enable the Dataflow Shuffle service for your batch pipelines.

## 10. Dataflow Streaming Engine (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520338, https://www.youtube.com/watch?v=t_aWDwOYcwQ

### [page] Separating Compute and Storage with Dataflow - Dataflow Streaming Engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520338
ID: `0fec0b3a983a23f2` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Dataflow Streaming Engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520338

Previous

Mark as completed
Next

### [video_transcript] Video t_aWDwOYcwQ
Source: https://www.youtube.com/watch?v=t_aWDwOYcwQ
Time: 0.16-67.72s | https://www.youtube.com/watch?v=t_aWDwOYcwQ&t=0s
ID: `af5466781633e3a7` | Provenance: `whisper_hq`

In this video, we look at the Dataflow streaming engine. Just like the shuffle component in batch, the streaming engine offloads the window state storage from the persistent disks attached to worker VMs to a backend service. It also implements an efficient shuffle for streaming cases. Luckily, no code changes are required. Worker nodes continue running your user code that implements data transforms and transparently communicate with the streaming engine to source state. With the Dataflow streaming engine, you will have a reduction in consumed CPU, memory, and persistent disk storage resources on the worker VMs. Streaming Engine works best with smaller worker machine types, like N1 standard 2, and does not require persistent disks beyond a smaller worker boot disk. This leads to a lower resource and quota consumption. With Streaming Engine, your pipeline will be more responsive to variations in incoming data volume. Finally, you will have improved supportability, since you don't need to redeploy your pipelines to apply in service updates. To activate Dataflow Streaming Engine, see Dataflow official documentation.

## 11. Flexible Resource Scheduling (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520339, https://www.youtube.com/watch?v=MJNXqM7ie7Y

### [page] Separating Compute and Storage with Dataflow - Flexible Resource Scheduling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520339
ID: `0a7fba5562cb797b` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Flexible Resource Scheduling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520339

Previous

Mark as completed
Next

### [video_transcript] Video MJNXqM7ie7Y
Source: https://www.youtube.com/watch?v=MJNXqM7ie7Y
Time: 0.4-61.28s | https://www.youtube.com/watch?v=MJNXqM7ie7Y&t=0s
ID: `dfabd0f37af18c87` | Provenance: `whisper_hq`

now let's talk about flexible resource scheduling or in short flexrs flexrs helps you reduce the cost of your batch processing pipelines because you can use advanced scheduling techniques and the dataflow shuffle service and leverage a mix of preemptible and normal virtual machines when you submit a flexrs job the dataflow service places the job into a queue and submits it for execution within six hours from job creation. This makes FlexRS suitable for workloads that are not time critical such as daily or weekly jobs that can be completed within a certain time window. As soon as you submit your FlexRS job, Dataflow reports a job ID and performs an early validation run to verify execution parameters, configurations, quota, and permissions. In case of failure, The error is reported immediately and you don't have to wait for a delayed execution. To enable FlexRS, please refer to Dataflow official documentation.

## 12. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/218/quizzes/520340

### [page] Separating Compute and Storage with Dataflow - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/quizzes/520340
ID: `f27f413a6d9eefb5` | Provenance: `extracted_page`

# Separating Compute and Storage with Dataflow - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/quizzes/520340

### Quiz

Previous

Next

## 13. IAM (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520341, https://www.youtube.com/watch?v=vCJEJ7BL4BU

### [page] IAM, Quotas, and Permissions - IAM | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520341
ID: `102fbe71e310bd33` | Provenance: `extracted_page`

# IAM, Quotas, and Permissions - IAM | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520341

Previous

Mark as completed
Next

### [video_transcript] Video vCJEJ7BL4BU
Source: https://www.youtube.com/watch?v=vCJEJ7BL4BU
Time: 0.43-124.09s | https://www.youtube.com/watch?v=vCJEJ7BL4BU&t=0s
ID: `54b5c2b4166b29b2` | Provenance: `whisper_hq`

Hello there! My name is Omar Ismail, a Solutions Developer at Google Cloud. In this module, we talk about the different IAM roles, quotas, and permissions required to run Dataflow, Google's batch and streaming analytics service based on Apache Beam. In this video, we learn how IAM provides access to the different Dataflow resources. You have your Beam code and now you want to run it on Dataflow. Let us look at what happens when your Beam code is submitted. When the pipeline is submitted, it is sent to two places. The SDK uploads your code to cloud storage and sends it to the Dataflow service. The Dataflow service does a few things. It validates and optimizes the pipeline. It creates the compute engine virtual machines in your project to run your code. It deploys the code to the VMs, and it starts to gather monitoring information for display. When all that is done, the VMs will start running your code. At each of the stages we mentioned, user submission of code, data flow validating the pipeline, and the VM running, IAM plays a role in determining whether to continue the process. We will briefly explain how IAM comes into play at each stage. Three credentials determine whether a Dataflow job can be launched. The first credential that is checked is the user role. When you submit a code, whether you are allowed to submit it is determined by the IAM role set to your account. On Google Cloud, your account is represented by your email address. For example, when I submit a Dataflow job, it is done via omar at mysuccessfulcompany.com. Three user roles can be assigned to each user or group. Each role is made up of a set of permissions that determine how much access each user or group has to the different Dataflow resources.

### [video_transcript] Video vCJEJ7BL4BU
Source: https://www.youtube.com/watch?v=vCJEJ7BL4BU
Time: 124.09-242.77s | https://www.youtube.com/watch?v=vCJEJ7BL4BU&t=124s
ID: `abb43be977c7ce25` | Provenance: `whisper_hq`

The first role you can assign to a user or group is the Dataflow Viewer role. If you want a user or group to be able to only view Dataflow jobs, assign them the Dataflow Viewer role. This role prevents submitting, updating, and cancelling jobs. It allows users who have the role to only view Dataflow jobs either in the UI or by using the command line interface. The next role you can assign to a user or group is the Dataflow Developer role. This role is ideal for a person who is responsible for managing pipelines that are running. For a job to run on Dataflow, the user must be able to submit the job to Dataflow, stage files to cloud storage, and view the available Compute Engine quota. If a user only has the Dataflow developer role, they can view and cancel jobs that are currently running, but they cannot create jobs because the role does not have permissions to stage the files and view the Compute Engine quota. You can use the Dataflow Developer role as a building block to compose custom roles. For example, if you also want to be able to create pipelines, you can create a role that has the permissions from the Dataflow Developer role plus the permissions required to stage files to a bucket and to view the Compute Engine quota. The last role you can assign to a user or group is the Dataflow Admin role. Use this role to provide a user or group with the minimum set of permissions that allow both creating and managing Dataflow jobs. The Dataflow admin role allows a user or group to interact with Dataflow and stage files in an existing cloud storage bucket and view the Compute Engine quota. The second credential Dataflow uses is the Dataflow service account. Dataflow uses the Dataflow service account to interact between your project and Dataflow.

### [video_transcript] Video vCJEJ7BL4BU
Source: https://www.youtube.com/watch?v=vCJEJ7BL4BU
Time: 242.77-367.23s | https://www.youtube.com/watch?v=vCJEJ7BL4BU&t=242s
ID: `ad3e15fd7e1bd5e4` | Provenance: `whisper_hq`

For example, to check project quota, to create worker instances on your behalf, and to manage the job during job execution. When you run your pipeline on Dataflow, it uses the service account, service-projectnumberatdataflowserviceproducerprod.iam.gserviceaccount.com. This account is automatically created when the Dataflow API is enabled. It is assigned the Dataflow service agent role and has the necessary permissions to run a Dataflow job in your project. In our job overview diagram, the Dataflow service account is responsible for the interaction happening here between your project and Dataflow. The last credential used to run Dataflow jobs is the controller service account. The controller service account is assigned to the compute engine VMs to run your Dataflow pipeline. By default, workers use your project's Compute Engine Default Service account as the controller service account. This service account, project-number-compute at developer.gservices.com, is automatically created when you enable the Compute Engine API for your project from the API's page in the Google Cloud Console. The Compute Engine Default Service account has broad access to your project's resources, which makes it easy to get started with Dataflow. However, for production workloads, we recommend that you create a new service account with only the roles and permissions that you need. At a minimum, your service account must have the Dataflow worker role and can be used by adding the service account email flag when launching a Dataflow pipeline. When using your own service account, you might also need to add additional roles to access different Google Cloud resources. For example, if your job reads from BigQuery, your service account must also have a role like the BigQueryDataViewer role.

### [video_transcript] Video vCJEJ7BL4BU
Source: https://www.youtube.com/watch?v=vCJEJ7BL4BU
Time: 367.23-374.59s | https://www.youtube.com/watch?v=vCJEJ7BL4BU&t=367s
ID: `dc6506d7530e392a` | Provenance: `whisper_hq`

Let us review. In our job overview diagram, where would the controller service account be?

## 14. Quotas (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520342, https://www.youtube.com/watch?v=MZN1Jfm-w8U

### [page] IAM, Quotas, and Permissions - Quotas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520342
ID: `3dbf19475e28d6bf` | Provenance: `extracted_page`

# IAM, Quotas, and Permissions - Quotas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520342

Previous

Mark as completed
Next

### [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 0.0-130.46s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=0s
ID: `967cdaa2f1485e09` | Provenance: `whisper_hq`

In the second section of this module, we look at the quotas to consider when running Dataflow. Let's get started. One of the quotas that Dataflow consumes is CPU. CPU quota is the total number of virtual CPUs across all of your VM instances in a region or zone. Any Google Cloud product that creates a compute engine VM, such as Dataproc, GKE, or AI Notebooks, consumes this quota. CPU quota can be viewed in the UI on the IAM quota page. For example, right now, I am consuming 219 CPUs in the North America Northeast 1 region. Say you want to start a data flow job with 100 workers. If the VM size selected is N1 standard 1, meaning 1 CPU core per VM, the CPU usage will be 100. If the VM size selected is N1 standard 8, that would mean 800 CPUs are needed. If the limit is 600, the job will display an error because the CPU limit has been exceeded. Another quota to consider is the number of in-use IP addresses in each region. The in-use IP address quota limits the number of VMs that can be launched with an external IP address for each region in your project. Like the CPU quota, this quota is shared across all Google Cloud products that create VMs with an external IP address. When you launch a Dataflow job, the default setting is for the VM to launch with an external IP address. Jobs that access APIs and services outside Google Cloud require internet access. However, if your job does not need to access any external APIs or services, you can launch the Dataflow job using internal IPs only, which saves money and conserves the in-use IP address quota. In our next module, we will show you how to launch VMs with internal IPs only. Unlike the CPU quota, the in-use IP address quota is independent of the machine type.

### [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 130.46-272.48s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=130s
ID: `38ed8d980fd1d606` | Provenance: `whisper_hq`

There is no difference between launching 150 N1 standard 1s versus 150 N1 standard 8s. In the slide image here, the in-use IP address limit for a few regions is 575. In the previous slide for CPU quota, the maximum number of CPUs per region was 600. When you launch a Dataflow job, the more restrictive quota takes precedence. Let us look at quotas for persistent disks. You can choose between two different types of persistent disks when running Dataflow jobs. You can launch jobs with either legacy hard disk drives or modern solid-state drives. Each disk type has a limit per region that can be used. For example, in the image shown here, Google Cloud products in my project that use HDDs in North America Northeast 1 are consuming 23.5 terabytes of disk space out of the available 102.4 terabytes. To specify the disk type, set the worker disk type flag to the prefix shown in the image, and end it with either pd-ssd or pd-standard. Use pd-standard for hard disk drives and pd-ssd for solid state drives. In the slide example, we set the disk type to ssd using both Python and Java. When you launch a batch pipeline, the ratio of VMs to PDs is one-to-one. For each VM, only one persistent disk is attached. For jobs running shuffle on worker VMs, the default size of each persistent disk is 250 gigabytes. If the batch job is running using shuffle service, the default persistent disk size is 25 gigabytes. Recall that Dataflow Shuffle moves the shuffle operation out of the worker VMs and into the Dataflow service backend, which is why the default persistent disk size attached to the VM is smaller. Note that you can use the disk size GB flag to override the default persistent disk size for batch pipelines using either Shuffle on VM or Dataflow Shuffle.

### [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 272.48-377.4s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=272s
ID: `e39ca3da8e901598` | Provenance: `whisper_hq`

shuffle. Streaming pipelines, however, are deployed with a fixed pool of persistent disks. Each worker must have at least one persistent disk attached to it, while the maximum is 15 persistent disks per worker instance. As with batch jobs, streaming jobs can be run either on the worker VMs or on the Dataflow backend. When you run a job using the Dataflow backend, the feature that is used is Dataflow's streaming engine. Streaming engine moves pipeline execution out of the worker VMs and into the Dataflow service backend. For jobs launched to execute in the worker VMs, the default persistent disk size is 400 gigabytes. Jobs launched using streaming engine have a persistent disk size of 30 gigabytes. Just like with batch pipelines, these default persistent disk limits can be overridden using the disk size GB flag. It is important to note that the amount of disk allocated in a streaming pipeline is equal to the max num workers flag. For example, if you launch a job with three workers initially and set the maximum number of workers to 25, 25 disks will count against your quota and not three. To set the maximum number of workers that a pipeline can use, use the maxnum workers flag. This cannot be above 1,000. When you launch a streaming job that does not use Streaming Engine, the flag maxnum workers is required. For streaming jobs that do not use Streaming Engine, the maxnum workers flag is optional. The default is 100.

## 15. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/218/quizzes/520343

### [page] IAM, Quotas, and Permissions - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/quizzes/520343
ID: `ef2543e566cd7dd5` | Provenance: `extracted_page`

# IAM, Quotas, and Permissions - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/quizzes/520343

### Quiz

Previous

Next

## 16. Data Locality (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520344, https://www.youtube.com/watch?v=fFn2mf1TIrc

### [page] Security - Data Locality | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520344
ID: `72fb7897a83ae549` | Provenance: `extracted_page`

# Security - Data Locality | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520344

Previous

Mark as completed
Next

### [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 0.32-121.9s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=0s
ID: `2ab3f43a6e3344f3` | Provenance: `whisper_hq`

Hey there! My name is Omar Ismail, a solutions developer at Google Cloud. In this module, we talk about the different ways you can enhance security while running Dataflow. We discuss four security features in this module. Let us get started with data locality. Data locality ensures that all data and metadata stay in one region. When you launch a Dataflow job, A backend exists in a Google managed project that deploys and controls your pipeline. As we discussed in the IAM module, the Dataflow service account communicates between your project and the Dataflow backend. The Dataflow backend exists in a few regions across the globe and can be different from the region in which your workers run. What metadata is transferred between your project and the regional endpoint? There are regular health checks from the workers, workers requesting a work item, and the regional endpoint responding with a work item, the worker item status, and autoscaling events. Unexpected events are also transferred to the regional endpoint. For example, unhandled exceptions in user code, jobs that failed to launch because of permissions, worker item failures, and errors from another related system, such as Compute Engine. These items are stored at the regional endpoint and are visible to you on the Dataflow UI, along with any other info you see in the UI, such as pipeline parameter values, job name, job ID, and start time. There are a couple of reasons for specifying a regional endpoint. The first is to support your project's security and compliance needs. For example, if you work for a bank in certain countries, regulatory rules mandate that data does not leave the country of operation. These rules can be met by specifying the regional endpoint.

### [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 121.9-240.18s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=121s
ID: `aa237192c0f167f8` | Provenance: `whisper_hq`

You can also specify a regional endpoint to minimize network latency and network transport costs. If your pipeline sources, sinks, and staging locations are all in the same region, you will not be charged for network egress because all the info remains in the same region. If you have a pipeline with workers in North America Northeast and its regional endpoint is set to US Central 1, your network egress charge will increase because of the metadata that is transferred between your project and the regional endpoint. In the next couple of slides, we will show you how to specify the regional endpoint you want the dataflow service to run in. If you want to use a supported regional endpoint and have no zone preference within the region, Specify the region flag only. In this case, the regional endpoint automatically selects the best zone based on available capacity. In Apache Beam 2.15 and greater, specifying this flag is mandatory. If you need worker processing to occur in a specific zone of a region that has a regional endpoint, specify both region and worker zone flags. Use the region flag to specify the regional endpoint, and use the worker zone flag to specify the specific zone within that region. If you need worker processing to occur in a specific region that does not have a regional endpoint, specify both region and worker region flags. Use the region flag to specify the supported regional endpoint that is closest to the region where the worker processing must occur. Use worker region flag to specify a region where worker processing must occur. Compared to the scenarios on the two previous slides, specifying a different region for the regional endpoint and the worker has the potential to create greater latency.

### [video_transcript] Video fFn2mf1TIrc
Source: https://www.youtube.com/watch?v=fFn2mf1TIrc
Time: 240.18-251.96s | https://www.youtube.com/watch?v=fFn2mf1TIrc&t=240s
ID: `06209db5c5faa984` | Provenance: `whisper_hq`

It is important to note that even if no regional endpoint exists in a region you want your data to be kept in, only metadata is transferred. Your application data stays in that region.

## 17. Shared VPC (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520345, https://www.youtube.com/watch?v=9Rhs482l8vU

### [page] Security - Shared VPC | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520345
ID: `6e144dc93ae6f5a3` | Provenance: `extracted_page`

# Security - Shared VPC | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520345

Previous

Mark as completed
Next

### [video_transcript] Video 9Rhs482l8vU
Source: https://www.youtube.com/watch?v=9Rhs482l8vU
Time: 0.0-108.62s | https://www.youtube.com/watch?v=9Rhs482l8vU&t=0s
ID: `288db97184da32ec` | Provenance: `whisper_hq`

Another security feature you can use with Dataflow is Shared VPC. Dataflow can run in networks that are either in the same project or in a separate project, which we call the host project. When a network exists in a host project, we call the networking setup Shared VPC. Shared VPC lets organization admins delegate administrative responsibilities such as creating and managing instances to others while maintaining centralized control over network resources like subnets, routes, and firewalls. When set to run in a shared VPC, Dataflow works in either a default or custom network. network. The default network is the one automatically set by Google Cloud when you create a project. A custom network is one where you create the network and define the regions and the subnets in the network. When setting the number of workers to use, remember to have enough IP addresses available. For example, if you have a subnet with a slash 29 subnet and no other VMs running in it, The maximum number of Dataflow workers that you can launch is 4. Finally, the Dataflow service account needs the compute network user role in the host project, on either a project level or subnet level. We show the difference between using the network and subnetwork flags here. In the Python example, the Dataflow service account has the compute network role set at the project level and the user wants to deploy to the default network. In the Java example, the Dataflow service account's permissions are defined at the subnet level and the user is launching the job in a custom subnet.

## 18. Private IPs (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520346, https://www.youtube.com/watch?v=eRxjBww2n8Y

### [page] Security - Private IPs | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520346
ID: `c1d68add6bfdbda3` | Provenance: `extracted_page`

# Security - Private IPs | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520346

Previous

Mark as completed
Next

### [video_transcript] Video eRxjBww2n8Y
Source: https://www.youtube.com/watch?v=eRxjBww2n8Y
Time: 0.0-97.8s | https://www.youtube.com/watch?v=eRxjBww2n8Y&t=0s
ID: `be8d070ac388a392` | Provenance: `whisper_hq`

Another security feature you can use with Dataflow is disabling external IP usage. This blocks the workers from accessing the internet, thus securing your data processing infrastructure. By not using public IP addresses for your Dataflow workers, you also lower the number of public IP addresses you consume against your in-use IP address quota. With public IPs turned off, you can still perform administrative and monitoring tasks. on Dataflow. By default, the Dataflow service assigns workers both public and private IP addresses. When you turn off public IP addresses, the Dataflow pipeline can access resources only in the following places. Another instance in the same VPC network, a shared VPC network, or a network with VPC network peering enabled. If your pipeline is communicating with other Google services and APIs and is in a custom network, private Google access must be enabled for the subnetwork your worker will be launched in. If you disable private Google access and have no other way of reaching the internet, such as Cloud NAT, the VM instances can no longer reach Google Cloud APIs and services. To use private IPs only, two flags need to be added. The first flag to specify is either the network or sub-network the workers should run in. The second flag, no use public IPs, lets Dataflow know that you want to launch the workers with internal IP addresses only.

## 19. CMEK (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520347, https://www.youtube.com/watch?v=ebLagAockpo

### [page] Security - CMEK | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520347
ID: `9f49a9e6b9c31bc5` | Provenance: `extracted_page`

# Security - CMEK | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520347

Previous

Mark as completed
Next

### [video_transcript] Video ebLagAockpo
Source: https://www.youtube.com/watch?v=ebLagAockpo
Time: 0.05-128.27s | https://www.youtube.com/watch?v=ebLagAockpo&t=0s
ID: `7139c686feab4f41` | Provenance: `whisper_hq`

The last security feature we look at is CMEK. CMEK stands for Customer Managed Encryption Key. During a Dataflow job's lifecycle, different storage locations are used to store data. When a Dataflow job is created, a cloud storage bucket is used to store binary files containing pipeline code. A cloud storage bucket is also used to temporarily store, export, or import data. While the job is running, persistent disks attached to Dataflow workers are used for persistent disk-based shuffle and streaming state storage. If a batch job is using Dataflow shuffle, the backend stores the batch pipeline state during execution. If a job is using Dataflow streaming engine, the backend stores the streaming pipeline state during execution. By default, when data is stored in any of these locations, a Google-managed key is used to encrypt the data. CMEK allows you to encrypt data at rest using one of your symmetric keys stored in Google Cloud Key Management System. This means that you can use CMEK in any of the data storage locations mentioned. When your pipeline starts and the data is loaded into the worker memory, data keys used in key-based operations, such as windowing, grouping, and joining, will be decrypted using your CMEC keys. For an additional layer of security, you can hash or transform the key. Job metadata is encrypted with Google Encryption. Job metadata includes the following. user-supplied data such as job names, job parameter values, and pipeline graphs, and system-generated data such as job IDs and IP addresses of workers. Using CMEC requires both the Dataflow service account and the controller agent service account to have the cloud KMS crypto key encryptor-decryptor role. To use CMEC, two flags need to be specified.

### [video_transcript] Video ebLagAockpo
Source: https://www.youtube.com/watch?v=ebLagAockpo
Time: 128.95-176.77s | https://www.youtube.com/watch?v=ebLagAockpo&t=128s
ID: `d0f9830f34bd1e58` | Provenance: `whisper_hq`

First, specify the cloud storage path for Dataflow to stage temporary files created during the execution of the pipeline using the temp location flag. Second, specify the location of the key in Google's key management service using the Dataflow KMS key flag. When you launch a job that uses CMEC, the region for your key and the regional endpoint for your Dataflow job must be the same. Global or multi-regional keys will not work. The bucket selected to temporarily store data must also be in the same region as the key. If you override the pipeline's worker region or zone to a different region than the region associated with your keys, regional keys will not work.

## 20. Setup IAM and Networking for your Dataflow Jobs (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/218/labs/520348

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `88240a56836b73bc` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/218/labs/520348

#### Checkpoints

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

Create a Cloud Storage bucket

Check my progress

/ 10

Launch a Dataflow job

Check my progress

/ 10

Launch in Private IPs

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn to set up IAM permissions and use private IP addresses for your Datafow jobs.

### Objectives

- Use IAM permissions that affect whether a job can be launched.
- Use Private IP addresses for your Dataflow jobs.

## Setup and requirements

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `fc6e598b55e897ae` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a Cloud Storage bucket

1. In Cloud Shell, to set up your variables, run the following command:

PROJECT=`gcloud config list --format 'value(core.project)'`
   USER\_EMAIL=`gcloud config list account --format "value(core.account)"`
   REGION={{{ project\_0.default\_region | "REGION" }}}
2. Create a Cloud Storage bucket:

gcloud storage buckets create gs://$PROJECT --project=$PROJECT

Click **Check my progress** to verify the objective.
Create a Cloud Storage bucket.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `ab75821ec835153d` | Provenance: `extracted_page`

## Task 2. Launch a Dataflow job

In this task, you try to run a Dataflow job. It will initially fail because of the lack of IAM permissions. After you assign the required role, the job runs successfully.

1. Firstly, verify the IAM roles associated with the account:

gcloud projects get-iam-policy $PROJECT \
   --format='table(bindings.role)' \
   --flatten="bindings[].members" \
   --filter="bindings.members:$USER\_EMAIL"
2. Attempt to launch a Dataflow job:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs

This will fail as expected because of missing IAM permissions.

3. Add the Dataflow Admin role to the user account:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/dataflow.admin
4. Launch the Dataflow job again:

gcloud dataflow jobs run job1 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs
5. On the Google Cloud console title bar, type **Dataflow** in the Search field, then click **Dataflow** in the **Products & Pages** section.

Please wait for about 5 minutes for your job to complete before you proceed.

Click **Check my progress** to verify the objective.
Launch a Dataflow job.

## Task 3. Launch in private IPs

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `f93894d5f49edaa7` | Provenance: `extracted_page`

In this task, you first try to launch a Dataflow job with the **--disable-public-ips** directive. It will fail in the first attempt because the network does not have Private Google Access (PGA) turned on. You configure PGA and re-run the command to launch the job.

1. In Cloud Shell, to launch a Dataflow job using the **--disable-public-ips** directive, run the following command:
   gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips

This job will fail as expected because PGA is not turned on.

2. To verify, go to the **Google Cloud console**, on the **Navigation menu**, click **Dataflow > Jobs**, and notice that job2 failed.
3. Click on **job2**, then scroll to the bottom to click on "SHOW" next to *Logs* to see the cause of error.
4. In Cloud Shell, run the following commands to give the user the required role to enable PGA, and then enable PGA:

gcloud projects add-iam-policy-binding $PROJECT --member=user:$USER\_EMAIL --role=roles/compute.networkAdmin
   gcloud compute networks subnets update default \
   --region=$REGION \
   --enable-private-ip-google-access
5. Repeat step 1:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `17e68380a880666b` | Provenance: `extracted_page`

gcloud dataflow jobs run job2 \
   --gcs-location gs://dataflow-templates-{{{ project\_0.default\_region | "REGION" }}}/latest/Word\_Count \
   --region $REGION \
   --worker-machine-type e2-standard-2 \
   --staging-location gs://$PROJECT/tmp \
   --parameters inputFile=gs://dataflow-samples/shakespeare/kinglear.txt,output=gs://$PROJECT/results/outputs --disable-public-ips
6. In the **Google Cloud console**, on the **Navigation menu**, click **Compute Engine > VM Instances**, and notice that the VM launched has no external IP address.

**Note:** The VM instance will be deleted once the job status will change to succeeded.

Click **Check my progress** to verify the objective.
Launch in Private IPs.

## Congratulations!

This concludes the lab. In the lab, you used the correct IAM roles to launch a Dataflow job. Next, you changed the subnet to Private Google Access and launched the VMs that do not use an external IP address as part of your Dataflow job.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/218/labs/520348
ID: `24acb5dcaf6c1003` | Provenance: `extracted_page`

Previous

Next

## 21. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/218/quizzes/520349

### [page] Security - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/quizzes/520349
ID: `43d05edc64e1c3f8` | Provenance: `extracted_page`

# Security - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/quizzes/520349

### Quiz

Previous

Next

## 22. Course Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/218/video/520350, https://www.youtube.com/watch?v=ifv7vuTUVeM

### [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520350
ID: `cad1d505e9cb5595` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520350

Previous

Mark as completed
Next

### [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 0.51-113.43s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=0s
ID: `30c2ed86b1f91ee3` | Provenance: `whisper_hq`

Hi, it's Mehran again. Congratulations. You've made it to the end of the Foundations course of Serverless Data Processing with Dataflow. Let's recap what you've learned. In this course, we started with the refresher of what Apache Beam is and its relationship with Dataflow. Apache Beam is an open source programming model with a unified approach for batch and streaming pipelines so that you don't have to manage multiple data processing architectures. No more Lambda architectures. Dataflow is a fully managed distributed data processing engine for Apache Beam pipelines integrated within the Google Cloud ecosystem. Dataflow automates the provisioning and orchestration of worker machines and uses techniques like horizontal autoscaling and dynamic work rebalancing to achieve the lowest total cost of ownership. Next, we talked about the Apache Beam vision and the benefits of the Beam portability framework. Thanks to the interoperability layer introduced by the Portability API, Dataflow pipelines can leverage new features such as custom containers and multi-language pipelines. The Beam Portability Framework achieves the vision that a developer can use their favorite programming language with their preferred execution backend. Dataflow's Runner v2 implementation offers this portable architecture on Dataflow and can be enabled via a pipeline option without rewriting a single line of code. Another aspect that we looked at is how Dataflow allows you to separate compute and storage while saving money. The Shuffle service helps batch pipelines scale seamlessly to hundreds of terabytes without any tuning required by offloading the Shuffle operation from worker VMs onto the Dataflow service back end. Because operations are carried out on a service back end,

### [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 113.43-220.31s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=113s
ID: `bdebd2301f2e03cd` | Provenance: `whisper_hq`

Pipelines consume less CPU, memory, and persistent storage. The same principle applies for streaming pipelines with Streaming Engine, which offloads Windows state storage from the persistent disk attached to workers onto a backend service. This significantly improves autoscaling and data latency and also reduces the resource footprint for your streaming pipeline. We finished this module with Flexible Resource Scheduling, or FlexRS, that can help you save in costs for your batch pipelines by using a combination of preemptible VMs and our Shuffle backend. And the best thing about all of these features is that you can enable them for your pipelines without rewriting a line of code. All you need to do is pass in a parameter when you deploy the pipeline. We reviewed how identity, access, and management tools interact with your Dataflow pipelines. We learned about different predefined roles for Dataflow users and the different service accounts used to run Dataflow pipelines. Then we looked at which quotas apply to Dataflow jobs, specifically vCPUs, IPs, and persistent disks. Every capacity planning exercise that involves Dataflow workloads should involve estimating consumption needs for these resources. Lastly, we looked at how to implement the right security model for your use case on Dataflow. We learned how to comply with data locality requirements by specifying the region and zone parameters in your job. And we learned about how to run Dataflow jobs with various VPC configurations. We learned how to prevent data exfiltration by disabling public IPs on your Dataflow workers. We ended our discussion on security by covering data encryption on Dataflow. By default, all data at rest is encrypted with Google-managed keys, but Dataflow's integration

### [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 220.31-234.05s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=220s
ID: `4fb1a39ebdce1710` | Provenance: `whisper_hq`

with Cloud Key Management Service allows you to bring your own encryption keys to ensure the maximum level of security. I hope you enjoyed this course, and you'll be able to put into practice what you've learned.

## 23. Additional Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/218/documents/520351

### [page] Summary - Additional Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/documents/520351
ID: `8c9b6a1d3d71ba59` | Provenance: `extracted_page`

# Summary - Additional Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/documents/520351

Download document

Previous

Next

### [recovered_document] document: 520351
Source: https://www.skills.google/paths/16/course_templates/218/documents/520351
ID: `89226f5586ae330d` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this course (grouped by
module).
Course Intro & Dataﬂow basics
●
Video:
What is Dataﬂow?
●
Readings: Dataﬂow Under the Hood series
○
The origin story
○
Understanding Dataﬂow techniques
○
Comparing Dataﬂow with other tools
Beam Portability
●
Runner v2
●
Container environments
●
Cross-language transformations
Separating Compute & Storage with Dataﬂow
●
Dataﬂow Shuﬄe Service
●
Dataﬂow Streaming Engine
●
Flexible Resource Scheduling
IAM, Quotas & Permissions
●
Dataﬂow advanced access control
●
Quotas & limits
Security
●
Dataﬂow security & permissions

## 99. Your Next Steps (`badge`)
Sources: https://www.skills.google/paths/16/course_templates/218/badge

### [page] Your Next Steps
Source: https://www.skills.google/paths/16/course_templates/218/badge
ID: `239501a5fda69630` | Provenance: `extracted_page`

# Your Next Steps

Origen: https://www.skills.google/paths/16/course_templates/218/badge

## Your Next Steps

You've completed Serverless Data Processing with Dataflow: Foundations!

Previous

Next

## 99. Google Cloud Learning | Evaluation (`survey`)
Sources: https://www.skills.google/paths/16/course_templates/218/course_surveys/0

### [page] Google Cloud Learning | Evaluation
Source: https://www.skills.google/paths/16/course_templates/218/course_surveys/0
ID: `7761b2e62789598c` | Provenance: `extracted_page`

# Google Cloud Learning | Evaluation

Origen: https://www.skills.google/paths/16/course_templates/218/course_surveys/0

# Google Cloud Learning | Evaluation

Started: Tue Nov 3 21:01:58 2026

---

Previous

Next

