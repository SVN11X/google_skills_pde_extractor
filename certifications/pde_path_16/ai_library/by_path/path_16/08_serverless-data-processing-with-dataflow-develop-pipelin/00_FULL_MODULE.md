# 08. Serverless Data Processing with Dataflow: Develop Pipelines

- Path: `16` | Module ID: `course_templates_229`
- Submodules: 61 | Total chunks: 282

## Tabla de contenidos

- 00. Serverless Data Processing with Dataflow: Develop Pipelines (`overview`, 1 chunks)
- 01. Course Introduction (`video`, 4 chunks)
- 02. Beam Basics (`video`, 3 chunks)
- 03. Utility Transforms (`video`, 2 chunks)
- 04. DoFn Lifecycle (`video`, 4 chunks)
- 05. Serverless Data Processing with Dataflow - Writing an ETL pipeline using Apache Beam and Dataflow (Java) (`lab`, 22 chunks)
- 06. Serverless Data Processing with Dataflow - Writing an ETL Pipeline using Apache Beam and Dataflow (Python) (`lab`, 19 chunks)
- 07. Quiz 1 - Beam Concepts Review (`quiz`, 1 chunks)
- 08. Module Resources (`document`, 2 chunks)
- 09. Windows (`video`, 5 chunks)
- 10. Watermarks (`video`, 6 chunks)
- 11. Triggers (`video`, 6 chunks)
- 12. Serverless Data Processing with Dataflow - Batch Analytics Pipelines with Dataflow (Java) (`lab`, 15 chunks)
- 13. Serverless Data Processing with Dataflow - Batch Analytics Pipelines with Dataflow (Python) (`lab`, 12 chunks)
- 14. Serverless Data Processing with Dataflow - Using Dataflow for Streaming Analytics (Java) (`lab`, 14 chunks)
- 15. Serverless Data Processing with Dataflow - Using Dataflow for Streaming Analytics (Python) (`lab`, 14 chunks)
- 16. Quiz 2 - Windows, Watermarks Triggers (`quiz`, 1 chunks)
- 17. Module Resources (`document`, 2 chunks)
- 18. Sources & Sinks (`video`, 3 chunks)
- 19. TextIO & FileIO (`video`, 3 chunks)
- 20. BigQueryIO (`video`, 3 chunks)
- 21. PubsubIO (`video`, 2 chunks)
- 22. KafkaIO (`video`, 2 chunks)
- 23. BigtableIO (`video`, 2 chunks)
- 24. AvroIO (`video`, 2 chunks)
- 25. Splittable DoFn (`video`, 2 chunks)
- 26. Quiz 3 - Sources & Sinks (`quiz`, 1 chunks)
- 27. Module Resources (`document`, 2 chunks)
- 28. Beam schemas (`video`, 3 chunks)
- 29. Code examples (`video`, 2 chunks)
- 30. Serverless Data Processing with Dataflow - Branching Pipelines (Java) (`lab`, 13 chunks)
- 31. Serverless Data Processing with Dataflow - Branching Pipelines (Python) (`lab`, 10 chunks)
- 32. Quiz 4 - Schemas (`quiz`, 1 chunks)
- 33. Module Resources (`document`, 2 chunks)
- 34. State API (`video`, 4 chunks)
- 35. Timer API (`video`, 3 chunks)
- 36. Summary (`video`, 3 chunks)
- 37. Quiz 5 - State and Timers (`quiz`, 1 chunks)
- 38. Module Resources (`document`, 2 chunks)
- 39. Schemas (`video`, 3 chunks)
- 40. Handling un-processable data (`video`, 2 chunks)
- 41. Error handling (`video`, 2 chunks)
- 42. AutoValue code generator (`video`, 2 chunks)
- 43. JSON data handling (`video`, 2 chunks)
- 44. Utilize DoFn lifecycle (`video`, 2 chunks)
- 45. Pipeline Optimizations (`video`, 3 chunks)
- 46. Serverless Data Processing with Dataflow - Advanced Streaming Analytics Pipeline with Dataflow (Java) (`lab`, 18 chunks)
- 47. Serverless Data Processing with Dataflow - Advanced Streaming Analytics Pipeline with Dataflow (Python) (`lab`, 17 chunks)
- 48. Quiz 6 - Best Practices (`quiz`, 1 chunks)
- 49. Module Resources (`document`, 2 chunks)
- 50. Dataflow and Beam SQL (`video`, 6 chunks)
- 51. Windowing in SQL (`video`, 2 chunks)
- 52. Beam DataFrames (`video`, 4 chunks)
- 53. Quiz 7 - Dataflow SQL & DataFrames (`quiz`, 1 chunks)
- 54. Module Resources (`document`, 2 chunks)
- 55. Beam Notebooks (`video`, 5 chunks)
- 56. Quiz 8 - Beam Notebooks (`quiz`, 1 chunks)
- 57. Module Resources (`document`, 2 chunks)
- 58. Course Summary (`video`, 4 chunks)
- 99. Your Next Steps (`badge`, 1 chunks)
- 99. Google Cloud Learning | Evaluation (`survey`, 1 chunks)

## 00. Serverless Data Processing with Dataflow: Develop Pipelines (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/229

### [page] Serverless Data Processing with Dataflow: Develop Pipelines
Source: https://www.skills.google/paths/16/course_templates/229
ID: `2b99182f2693689b` | Provenance: `extracted_page`

# Serverless Data Processing with Dataflow: Develop Pipelines

Origen: https://www.skills.google/paths/16/course_templates/229

Course

# Serverless Data Processing with Dataflow: Develop Pipelines

21 hours

Advanced

Updated 5 months ago

Start

404

In this second installment of the Dataflow course series, we are going to be diving deeper on developing pipelines using the Beam SDK. We start with a review of Apache Beam concepts. Next, we discuss processing streaming data using windows, watermarks and triggers. We then cover options for sources and sinks in your pipelines, schemas to express your structured data, and how to do stateful transformations using State and Timer APIs. We move onto reviewing best practices that help maximize your pipeline performance. Towards the end of the course, we introduce SQL and Dataframes to represent your business logic in Beam and how to iteratively develop pipelines using Beam notebooks.

Earn a badge today!

## 01. Course Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607609, https://www.youtube.com/watch?v=LUockM4IAQ8

### [page] Introduction - Course Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607609
ID: `50d23560707c1656` | Provenance: `extracted_page`

# Introduction - Course Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607609

Previous

Mark as completed
Next

### [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 0.42-114.48s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=0s
ID: `c660c30fc833cd39` | Provenance: `whisper_hq`

Hi, and welcome to the second installment of the Serverless Data Processing with Dataflow series, Developing Pipelines on Dataflow. My name is Mehran Nazeer, and I'm a product manager with Dataflow. If you've been following the data engineering progression thus far, you've learned about different Google Cloud services that you can use for your data processing needs. You might have picked to go deeper on Dataflow, Google Cloud's unified batch and streaming processing engine that's serverless, fast, and cost-effective. If you've taken the Dataflow Foundations course, the first part of this course series, you likely understand Dataflow's IAM, quotas, and security model, as well as hold a conceptual grasp of the Beam Portability Framework and how Dataflow separates compute and storage with Shuffle and Streaming Engine. If you remember, there are three ways to launch a Dataflow pipeline. One, launching a template using the Create Job Wizard in Cloud Console. You don't have to write code with this option. All you have to do is select your desired template from a dropdown menu, fill out a few fields, and your job can be deployed. We covered this workflow briefly in the Building Batch Pipelines course in the Data Engineering curriculum. Two, authoring a pipeline using the Apache Beam SDK and launching from your development environment. This can mean writing a pipeline using the Java SDK in an interactive development environment like IntelliJ, or using a read eval print loop workflow with the Python SDK using a Jupyter Notebook. We introduced the building blocks of the Apache MSDK in the data engineering course. And three, writing a SQL statement and launching it in the Dataflow SQL UI. Dataflow SQL lets you launch Dataflow jobs using the familiar semantics of SQL.

### [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 114.48-235.09s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=114s
ID: `020f7486ab16b2bf` | Provenance: `whisper_hq`

It includes streaming extensions that allow you to express logic for handling data in real time. In this second installment of the Dataflow course series, we're going to be diving deeper on number two, developing pipelines using the Beam SDK, and we'll dedicate one module to number three, Dataflow SQL. Developing your pipelines using the SDK allows you to tap into the full suite of possibilities afforded by the Beam model and is often the choice of our most advanced users. Let's take a look at what we'll be covering in the Developing Pipelines with Dataflow course. We will first spend some time refreshing the concepts covered in earlier courses. More specifically, we will be reviewing the building blocks of the Beam programming model. We will then review windows, watermarks, and triggers introduced in our Building Streaming Analytics Systems course and expanded upon in this course. Next, we will review sources and sinks, which represent the extract and the load of your extract transform load or ETL pattern. From there, we'll introduce schemas, which give developers a way to express structured data in their beam pipelines. In the next module, we will cover state and timers. These powerful primitives unlock new use cases by giving developers fine-grained control over in-flight data. After we have laid the foundations of the Beam SDK, we will discuss best practices and review common patterns that maximize performance for your Dataflow pipelines. We will dive into two domain-specific languages, SQL and DataFrames. We'll explore how SQL is implemented with Beam and Dataflow, then examine Beam DataFrames, an API that gives developers a similar interface to the popular Pandas open source project. Our last module will cover Beam Notebooks, an interface for Python developers

### [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 235.09-245.17s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=235s
ID: `61406f6aee2cca61` | Provenance: `whisper_hq`

to onboard onto the Beam SDK and develop their pipelines iteratively in a Jupyter Notebook environment. We'll wrap up the course with a summary of all the concepts covered.

## 02. Beam Basics (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607610, https://www.youtube.com/watch?v=YVxAIeQwVgY

### [page] Beam Concepts Review - Beam Basics | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607610
ID: `f787d06636e64a36` | Provenance: `extracted_page`

# Beam Concepts Review - Beam Basics | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607610

Previous

Mark as completed
Next

### [video_transcript] Video YVxAIeQwVgY
Source: https://www.youtube.com/watch?v=YVxAIeQwVgY
Time: 0.51-128.85s | https://www.youtube.com/watch?v=YVxAIeQwVgY&t=0s
ID: `280ebb98a3f9f00f` | Provenance: `whisper_hq`

Hello! My name is Israel Erraiz and I work as a strategic cloud engineer at Google. In this video you will learn the main concepts of Apache Beam and how to apply them to write your own data processing pipelines. Let's start with the main concepts of Apache Beam. The genius of Beam is that it provides abstractions that unify traditional batch programming concepts and stream processing concepts. batch programming and stream processing is a big innovation in data engineering. The four main concepts are peak transforms, peak collections, pipelines, and pipeline runners. A pipeline identifies the data to be processed and the actions to be taken on the data. The data is held on a distributed data abstraction called a peak collection. A A p-collection is immutable. Any change that happens in a pipeline receives one p-collection as input and creates a new p-collection as output. It doesn't change the incoming p-collection. The actions are contained in an abstraction called a p-transform. A p-transform handles input, transformation, and output of the data. The data in a p-collection is passed along a graph from one p-transform to another. Pipeline runners are analogous to container hosts, such as Kubernetes Engine. The identical pipeline can be run on a local computer, in a virtual machine in a data center, or in a service in the cloud, such as Dataflow. The only differences are scale and access to platform-specific services, for instance, Google Cloud Storage. Immutable data is one of the key differences between batch programming and stream processing. The assumption in the von Neumann architecture was that data would be operated on and changed in place. This was very memory efficient, and this made sense when memory was expensive and scarce.

### [video_transcript] Video YVxAIeQwVgY
Source: https://www.youtube.com/watch?v=YVxAIeQwVgY
Time: 128.85-150.21s | https://www.youtube.com/watch?v=YVxAIeQwVgY&t=128s
ID: `07fd4364c75cd3b8` | Provenance: `whisper_hq`

So making a copy of data was expensive. Nowadays, in distributed systems, immutable data where each transform results in a new copy means that there is no need to coordinate access control or sharing of the original ingested data, so it enables or at least it simplifies distributed processing.

## 03. Utility Transforms (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607611, https://www.youtube.com/watch?v=4jESr1MDAMU

### [page] Beam Concepts Review - Utility Transforms | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607611
ID: `5a76ef63addc5b6a` | Provenance: `extracted_page`

# Beam Concepts Review - Utility Transforms | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607611

Previous

Mark as completed
Next

### [video_transcript] Video 4jESr1MDAMU
Source: https://www.youtube.com/watch?v=4jESr1MDAMU
Time: 0.08-109.36s | https://www.youtube.com/watch?v=4jESr1MDAMU&t=0s
ID: `88985585ae6ef3f4` | Provenance: `whisper_hq`

Apache Bean comes with a set of transforms that you can use as the building blocks of your pipeline. Let's learn about those transforms. By combining these blocks you can build complex processing logic that is applied at scale by Dataflow. ParDo lets you apply a function to each one of the elements of a P collection. GroupByKey and Combine are similar. With GroupByKey you put all the elements with the same key together in the same worker. If your group is very large, or your data is very skewed, you have a so-called hotkey, and you are going to apply a commutative and associative operation, you can use combine instead. Combine will make the transformation in a hierarchy of several steps. For large groups, this will have much better performance than group-by-key. Co-group-by-key lets you join two peak collections by a common key. You can create a left or right outer joint, inner joints and so on using Cogroup by key. Flatten also receives two or more input P-collections and fuses them together. But please do not confuse flatten with joints or with Cogroup by key. If two P-collections contain exactly the same type, they can be fused together in just one P-collection using the flatten transform. transform. However, with joins and with co-group by key, you have two p-collections but typically with different value types that share a common key. Partition is in a way the opposite of flatten. It divides your p-collection into several output p-collections by applying a and a function that assigns a group ID to each element in the input P collection.

## 04. DoFn Lifecycle (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607612, https://www.youtube.com/watch?v=juDY2t6cKRA

### [page] Beam Concepts Review - DoFn Lifecycle | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607612
ID: `c2b4c00087f74d1c` | Provenance: `extracted_page`

# Beam Concepts Review - DoFn Lifecycle | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607612

Previous

Mark as completed
Next

### [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 0.0-125.46s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=0s
ID: `90bf9512d20b263d` | Provenance: `whisper_hq`

One of the main features of Apache Bean is the richness of possibilities that you can implement in a Pardue and a Do function. Pardue seems like a simple map or filter, but it is actually a very powerful and versatile transform. We will not always need all this power and versatility. Bean offers some convenient versions of Pardue transforms for these situations. If you need to To filter or just map or flat map the elements of a pCollection or add keys or extract keys or values, you can use this higher level, more convenient transforms. Just don't forget that do functions offer you very powerful possibilities. Let's see those more in detail. Elements in a pCollection are processing bundles. The division of the collection into bundles is arbitrary and selected by the runner. This allows the runner to choose an appropriate middle ground between persisting results after every element and having to retry everything if there is a failure. For example, a streaming runner may prefer to process and commit small bundles, and a batch runner may prefer to process larger bundles. When processing key and values, a single bundle may contain several different keys. A do function has several methods that can be overridden to control how your code interacts with each data bundle. The main method is process, where each one of the elements is transformed. But there are other methods that are called at different moments during the life cycle of your do function. These methods enable you to control how the data bundles are processed in your do function. In combination with side inputs and side outputs, this opens a myriad of possibilities for writing your do functions. Let's see how these methods work. When a worker starts, it creates an instance of your do function.

### [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 126.02-242.82s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=126s
ID: `a0d758aa12d61f3a` | Provenance: `whisper_hq`

Right after creating that instance, it calls the setup method. This method is only called once per worker. This is a good place to start objects such as database connections, network connections, or any other kind of helper process that will be used with all the data bundles. Every time your do function receives a new data bundle, the runner calls the startBundle method of your do function. This is a good place to start tracking your data bundle if you need to, for instance for instance variables or metrics purposes. After startBundle, for every element, the runner will call the process method of your do function. This is where the transform takes place. For that transform, your process method may read state objects or receive side inputs. From the process method, you can also update the state, and this will be shown in the state and timer sections later in this course. If you define timers, these may be called more than once per bundle, depending on the value of the timer. The state and timer sections cover this in more detail too. Once the do function transforms the last element of the bundle, the runner calls the method finishBundle. This method is a good place to do batch calls, for instance if you are updating an external system if your do function is async. Finally, when all the data bundles are processed and the worker is not needed anymore, the runner calls the teardown method. If you started any connection in your setup method, this is the method where you should close those connections. Beware when mutating state in your do function. As a generic rule, always mutate state using state variables rather than class members. The runner may recycle your do function or process the same bundle in different workers for

### [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 242.82-262.42s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=242s
ID: `ee102d6c48cddf62` | Provenance: `whisper_hq`

redundancy. Do not mutate external states from your process method and ensure that any state variable is clear in the stored bundle method, otherwise they could contain states from a previous bundle. And remember, a bundle may contain several keys, so store state in maps based on that key.

## 05. Serverless Data Processing with Dataflow - Writing an ETL pipeline using Apache Beam and Dataflow (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607613

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `52418cfd59de2343` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607613

#### Checkpoints

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

Prerequisites:

- Basic familiarity with Java.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `976e4d0c2e54cdfd` | Provenance: `extracted_page`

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

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `eb42ba3fe72d0b7a` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `10c9260cc642fe16` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `37fd00e27b9d1220` | Provenance: `extracted_page`

Apache Beam is an open source, advanced, unified and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis..

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 1\_Basic\_ETL/labs
export BASE\_DIR=$(pwd)

#### Modifying the pom.xml file

Before you can begin editing the actual pipeline code, you need to add in necessary dependencies.

1. Add the following dependencies to your `pom.xml` file, which is located in `1_Basic_ETL/labs` , inside the dependencies tag:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `7ca119f69a6afd74` | Provenance: `extracted_page`

<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-core</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-direct-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-io-google-cloud-platform</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-runners-google-cloud-dataflow-java</artifactId>
<version>${beam.version}</version>
</dependency>
<dependency>
<groupId>org.apache.beam</groupId>
<artifactId>beam-sdks-java-extensions-google-cloud-platform-core</artifactId>
<version>${beam.version}</version>
</dependency>

2. A `<beam.version>` tag has already been added in the `pom.xml` to indicate which version of Beam to install.
3. Save the file.
4. Lastly, download these dependencies for use in your pipeline:

# Download dependencies listed in pom.xml
mvn clean dependency:resolve

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the shell to clone a repository containing scripts for generating synthetic web server logs:

# Change to the directory containing the relevant code
cd $BASE\_DIR/../..
# Create GCS buckets and BQ dataset
source create\_batch\_sinks.sh
# Run a script to generate a batch of web server log events
bash generate\_batch\_events.sh
# Examine some sample events
head events.json

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `ddb852275427b037` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://<YOUR-PROJECT-ID>/events.json`.

2. Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

1. Open up `MyPipeline.java` in your IDE, which can be found in `1_Basic_ETL/labs/src/main/java/com/mypackage/pipeline`. Make sure the following packages are imported:

import com.google.gson.Gson;
import org.apache.beam.runners.dataflow.options.DataflowPipelineOptions;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.PipelineResult;
import org.apache.beam.sdk.io.TextIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.schemas.JavaFieldSchema;
import org.apache.beam.sdk.schemas.annotations.DefaultSchema;
import org.apache.beam.sdk.transforms.DoFn;
import org.apache.beam.sdk.transforms.ParDo;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `a574fbea3ccfacff` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/Pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/PipelineOptions.html) object and the final line of the method runs the pipeline.

Pipeline pipeline = Pipeline.create(options);
// Do stuff
pipeline.run();

All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html). To create your pipeline’s initial `PCollection`, apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.

There are two kinds of root transforms in the Beam SDKs: Read and Create. Read transforms read data from an external source, such as a text file or a database table. Create transforms create a `PCollection` from an in-memory `java.util.Collection` and are especially useful for testing.

The following example code shows how to apply a `TextIO.Read` root transform to read data from a text file. The transform is applied to a `Pipeline` object p, and returns a pipeline data set in the form of a `PCollection<String>`. "ReadLines" is your name for the transform, which will be helpful later when working with larger pipelines:

PCollection<String> lines = pipeline.apply("ReadLines", TextIO.read().from("gs://path/to/input.txt"));

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `d3d71f4904808db4` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called “input” and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [TextIO.read()](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/TextIO.html) transform.
5. Add any appropriate import statements to the top of `MyPipeline.java`, in this case `import org.apache.beam.sdk.values.PCollection;`

## Task 3. Run your pipeline to verify that it works

- Return to the terminal and return to `$BASE_DIR` folder and execute the `mvn compile exec:java` command:

cd $BASE\_DIR
# Set up environment variables
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME}
**Note:** In Case build fails, run the command: **mvn clean install**

At the moment, your pipeline doesn’t actually do anything; it simply reads in data. However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Adding in a transformation

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `0551a51c0dc28ffc` | Provenance: `extracted_page`

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/PTransform.html) class. At runtime, these operations will be performed on a number of independent workers. The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Final Output PCollection] = [Initial Input PCollection].apply([First Transform])
.apply([Second Transform])
.apply([Third Transform]);

For this task, use a new sort of transform: [a ParDo](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/ParDo.html). `ParDo` is a Beam transform for generic parallel processing. The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

`ParDo` is useful for a variety of common data processing operations, including:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `ad854bed36a54151` | Provenance: `extracted_page`

- Filtering a data set. You can use `ParDo` to consider each element in a `PCollection` and either output that element to a new collection, or discard it.
- Formatting or type-converting each element in a data set. If your input `PCollection` contains elements that are of a different type or format than you want, you can use `ParDo` to perform a conversion on each element and output the result to a new `PCollection`.
- Extracting parts of each element in a data set. If you have a `PCollection` of records with multiple fields, for example, you can use a `ParDo` to parse out just the fields you want to consider into a new `PCollection`.
- Performing computations on each element in a data set. You can use `ParDo` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

1. To complete this task, write a `ParDo` transform that reads in a JSON string representing a single event, parses it using [Gson](https://github.com/google/gson), and outputs the custom object returned by Gson.

`ParDo` functions can be implemented in two ways, either inline or as a static class. Write inline `ParDo` functions like this:

pCollection.apply(ParDo.of(new DoFn<T1, T2>() {
@ProcessElement
public void processElement(@Element T1 i, OutputReceiver<T2> r) {
// Do something
r.output(0);
}
}));

Alternatively, they can be implemented as static classes that extend [DoFn](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/DoFn.html). This allows them to be more easily integrated with testing frameworks:

static class MyDoFn extends DoFn<T1, T2> {
@ProcessElement
public void processElement(@Element T1 json, OutputReceiver<T2> r) throws Exception {
// Do something
r.output(0);
}
}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `aec4f188d4486e31` | Provenance: `extracted_page`

And then, within the pipeline itself:

[Initial Input PCollection].apply(ParDo.of(new MyDoFn());

2. In order to use `Gson`, you will need to create an inner class inside of `MyPipeline`. To take advantage of Beam Schemas, add the @DefaultSchema annotation. More on that later. Here’s an example of how to use `Gson`:

// Elsewhere
@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
String field2;
}
// Within the DoFn
Gson gson = new Gson();
MyClass myClass = gson.fromJson(jsonString, MyClass.class);

3. Name your inner class `CommmonLog`. To construct this inner class with the right state variables, refer to the sample JSON above: the class should have one state variable for every key in the incoming JSON, and this variable should agree in type and name with the value and key.
4. Use `String` for the "timestamp" for now, `Long` for "INTEGER" (BigQuery Integer is INT64), `Double` for "FLOAT" (BigQuery FLOAT is FLOAT64), and match the following BigQuery schema:

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

## Task 5. Writing to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a `CommonLog` for each element. The next step is to write these `CommonLog` objects into a BigQuery table.

While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script.

You can examine the dataset:

# Examine dataset
bq ls
# No tables yet
bq ls logs

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `06cc0d67f0a1b3fc` | Provenance: `extracted_page`

To output your pipeline’s final `PCollection`s, you apply a Write transform to that `PCollection`. Write transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use Write to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `TextIO.Write` transform to write a `PCollection` of String to a text file:

PCollection<String> pCollection = ...;
pCollection.apply("WriteMyFile", TextIO.write().to("gs://path/to/output"));

1. In this case, instead of using `TextIO.write()`, use [BigQueryIO.write()](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html).

This function requires a number of things to be specified, including the specific table to write to, the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform [*will* create tables that don't exist](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.CreateDisposition.html#CREATE_IF_NEEDED) and [*won't* write to a non-empty table](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.WriteDisposition.html#WRITE_EMPTY).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `e025e457588e1399` | Provenance: `extracted_page`

Since the addition of Beam Schemas to the SDK, you can instruct the transform to infer the table schema from the object passed to it using `.useBeamSchema()` and by marking the input type. Alternatively, you can explicitly provide the schema with `.withSchema()` but would need to build a BigQuery TableSchema object to pass. Because you annotated the `CommonLog` class with `@DefaultSchema(JavaFieldSchema.class)`, each transform is aware of the names and types of the fields in the object, including `BigQueryIO.write()`.

2. Examine the various alternatives in the ['Writing' section of BigQueryIO](https://beam.apache.org/releases/javadoc/2.19.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.html). In this case, since you annotated your `CommonLog` object, utilize `.useBeamSchema()`, and target `<YOUR-PROJECT-ID>:logs.logs` table like this:

pCollection.apply(BigQueryIO.<MyObject>write()
.to("my-project:output\_dataset.output\_table")
.useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
);
**Note:** WRITE\_TRUNCATE will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. WRITE\_APPEND or WRITE\_EMPTY are safer.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `0501786e52ffff61` | Provenance: `extracted_page`

The set of all available types in Beam Schemas can be found in the [Schema. FieldType](https://beam.apache.org/releases/javadoc/2.20.0/org/apache/beam/sdk/schemas/Schema.FieldType.html) documentation. All the possible BigQuery datatypes in [Standard SQL](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types) that can be used can be found in the [setType](https://developers.google.com/resources/api-libraries/documentation/bigquery/v2/java/latest/com/google/api/services/bigquery/model/TableFieldSchema.html#setType-java.lang.String-) documentation and if you're curious, inspect the Beam Schema to BigQuery [conversion](https://github.com/apache/beam/blob/2bd3c5c0860846d47218b2d8715dc84e2161bdcc/sdks/java/io/google-cloud-platform/src/main/java/org/apache/beam/sdk/io/gcp/bigquery/BigQueryUtils.java#L424).

## Task 6. Run your pipeline

Return to the terminal, change the value of the `RUNNER` environment variable to `DataflowRunner` and run your pipeline using the same command as earlier. Once it has started, navigate to the [Dataflow](https://console.cloud.google.com/dataflow) product page and note the arrangement of your pipeline. If you gave your transforms names, they will be displayed. Clicking on each one will reveal in real time the number of elements being processed each second.

The overall shape should be a single path, starting with the Read transform and ending with the Write transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `5983370203b0e5e6` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export PIPELINE\_FOLDER=gs://${PROJECT\_ID}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER}"

- Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/1_Basic_ETL/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java).

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `5fa193e1773c89e2` | Provenance: `extracted_page`

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would allow you also to pipelines to run.

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Creating a JSON schema file

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `02fadc0320283fd9` | Provenance: `extracted_page`

While you didn't have to pass a `TableSchema` object to the `BigQueryIO.writeTableRows()` transform since you utilized `.usedBeamSchema()` , you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Open up the terminal and navigate back to the main directory. Run the following command to grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra sed commands are to build a full JSON object that DataFlow will expect.

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Writing a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

To complete this task, use the IDE to create a `.js` file with the contents below and then copy it to Google Cloud Storage.

1. Copy the function below to its own `transform.js` file in the 1\_Basic\_ETL/ folder:

function transform(line) {
return line;
}

2. Then run the following to copy the file to Google Cloud Storage:

cd 1\_Basic\_ETL/
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Writing a JavaScript User-Defined Function

## Task 3. Running a Dataflow Template

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `8ba48d160474d7bc` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a job name for your Dataflow job.
4. For **Regional endpoint** select  region.
5. Under Dataflow template, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section - NOT the Streaming section.
6. For **Cloud Storage input path**, enter the path to `events.json` in the form `gs://<YOUR-PROJECT-ID>/events.json`
7. For **Cloud Storage location of your BigQuery schema file**, write the path to your schema.json file, in the form `gs://<YOUR-PROJECT-ID>/schema.json`
8. For **BigQuery output table**, enter `<myprojectid>:logs.logs`
9. For **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
10. For **Temporary location**, enter a second new folder within this same bucket.
11. Leave **Encryption** at **Google-managed key**.
12. Click to open **Optional Prameters**.
13. For **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js` , in the form `gs://<YOUR-PROJECT-ID>/transform.js`
14. For **Javascript UDF name**, enter `transform`
15. Click the **Run job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

**Note:** Navigate to **Dataflow > Jobs** and wait for the job status to change to **Succeeded**.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `54c3094e42060916` | Provenance: `extracted_page`

1. Recall the [code for the Dataflow Template](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) you just used.
2. Scroll down to the main method. The code should look familiar to the pipeline you authored!

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `e99950666fa35378` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
- It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L142) transform.
- The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L144) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
- The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L148) uses a library function to convert the JSON into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L344).
- The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L151) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible. It also is using

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607613
ID: `104a24cefb432d92` | Provenance: `extracted_page`

an explicitally set schema, vs one inferred from Beam schema using `.useBeamSchema()` as you did.

3. Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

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

Previous

Next

## 06. Serverless Data Processing with Dataflow - Writing an ETL Pipeline using Apache Beam and Dataflow (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607614

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `57ae77ab05402310` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607614

#### Checkpoints

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

Create Agent Platform Notebook instance and clone course repo

Check my progress

/ 15

Generate synthetic data

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Creating a JSON schema file

Check my progress

/ 10

Write a JavaScript User-Defined Function in Javascript file

Check my progress

/ 15

Running a Dataflow Template

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you will learn how to:

- Build a batch Extract-Transform-Load pipeline in Apache Beam, which takes raw data from Google Cloud Storage and writes it to BigQuery.
- Run the Apache Beam pipeline on Dataflow.
- Parameterize the execution of the pipeline.

**Prerequisites:**

- Basic familiarity with Python.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `f06c5e3d20c2e094` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `8324da6818d8151f` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `bac1642931bfd1bc` | Provenance: `extracted_page`

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

### Apache Beam and Dataflow

*About 5 minutes*

Dataflow is a fully-managed Google Cloud service for running batch and streaming Apache Beam data processing pipelines.

Apache Beam is an open source, advanced, unified, and portable data processing programming model that allows end users to define both batch and streaming data-parallel processing pipelines using Java, Python, or Go. Apache Beam pipelines can be executed on your local development machine on small datasets, and at scale on Dataflow. However, because Apache Beam is open source, other runners exist — you can run Beam pipelines on Apache Flink and Apache Spark, among others.

## Lab part 1. Writing an ETL pipeline from scratch

### Introduction

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `0f93e1a30ef683d7` | Provenance: `extracted_page`

In this section, you write an Apache Beam Extract-Transform-Load (ETL) pipeline from scratch.

### Dataset and use case review

For each lab in this quest, the input data is intended to resemble web server logs in [Common Log format](https://en.wikipedia.org/wiki/Common_Log_Format) along with other data that a web server might contain. For this first lab, the data is treated as a batch source; in later labs, the data will be treated as a streaming source. Your task is to read the data, parse it, and then write it to BigQuery, a serverless data warehouse, for later data analysis.

#### Open the appropriate lab

- Return to the terminal in your IDE, and copy and paste the following command:

cd 1\_Basic\_ETL/lab
export BASE\_DIR=$(pwd)

#### Set up the virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal, create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Write your first pipeline

*1 hour*

## Task 1. Generate synthetic data

1. Run the following command in the terminal to clone a repository containing scripts for generating synthetic web server logs:

cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
bash generate\_batch\_events.sh
head events.json

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `c39715a1aad6a72b` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

2. In another browser tab, navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called `events.json`.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 2. Read data from your source

If you get stuck in this or later sections, you can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

1. In your file explorer, navigate to the lab folder `1_Basic_ETL/lab` and click **my\_pipeline.py**. This will open the file in an editor panel. Make sure the following packages are imported:

import argparse
import time
import logging
import json
import apache\_beam as beam
from apache\_beam.options.pipeline\_options import GoogleCloudOptions
from apache\_beam.options.pipeline\_options import PipelineOptions
from apache\_beam.options.pipeline\_options import StandardOptions
from apache\_beam.runners import DataflowRunner, DirectRunner
from apache\_beam.options.pipeline\_options import WorkerOptions

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `2235d2dfca7e0b1b` | Provenance: `extracted_page`

2. Scroll down to the `run()` method. This method currently contains a pipeline that doesn’t do anything; note how a [Pipeline](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pipeline.html) object is created using a [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) object and the final line of the method runs the pipeline:

options = PipelineOptions()
# Set options
p = beam.Pipeline(options=options)
# Do stuff
p.run()

- All data in Apache Beam pipelines reside in [PCollections](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.pvalue.html). To create your pipeline’s initial `PCollection`, you will need to apply a root transform to your pipeline object. A root transform creates a `PCollection` from either an external data source or some local data you specify.
- There are two kinds of root transforms in the Beam SDKs: **Read** and **Create**. **Read** transforms read data from an external source, such as a text file or a database table. **Create** transforms create a `PCollection` from an in-memory `list` and are especially useful for testing.

The following example code shows how to apply a `ReadFromText` root transform to read data from a text file. The transform is applied to a `Pipeline` object, `p`, and returns a pipeline dataset in the form of a `PCollection[str]` (using notation coming from [parameterized type hints](https://beam.apache.org/documentation/sdks/python-type-safety/#parameterized-type-hints)). *"ReadLines"* is your name for the transform, which will be helpful later when working with larger pipelines.

lines = p | "ReadLines" >> beam.io.ReadFromText("gs://path/to/input.txt")

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `1c4b9ab59ed5d61e` | Provenance: `extracted_page`

3. Inside the `run()` method, create a string constant called *“input”* and set its value to `gs://<YOUR-PROJECT-ID>/events.json`. In a future lab, you will use command-line parameters to pass this information.
4. Create a `PCollection` of strings of all the events in `events.json` by calling the [`textio.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) transform.
5. Add any appropriate import statements to the top of `my_pipeline.py`.
6. To save your work, click on **File** and select **Save** in the top navigation menu.

## Task 3. Run your pipeline to verify that it works

- Return to the terminal, and return to the `$BASE_DIR` folder and execute the following commands. Be sure to set the `PROJECT_ID` environment variable before running the pipeline:

cd $BASE\_DIR
# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipeline
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DirectRunner \
--machine\_type=e2-standard-2

At the moment, your pipeline doesn’t actually do anything; it simply reads in data.

However, running it demonstrates a useful workflow, in which you verify the pipeline locally and cheaply using [DirectRunner](https://beam.apache.org/documentation/runners/direct/) running on your local machine before doing more expensive computations. To run the pipeline using Google Dataflow, you may change `runner` to [DataflowRunner](https://beam.apache.org/documentation/runners/dataflow/).

## Task 4. Add in a transformation

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `ca1a8d37dc6e2716` | Provenance: `extracted_page`

If you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Transforms are what change your data. In Apache Beam, transforms are done by the [PTransform](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.ptransform.html#apache_beam.transforms.ptransform.PTransform) class. At runtime, these operations will be performed on a number of independent workers.

The input and output to every `PTransform` is a `PCollection`. In fact, though you may not have realized it, you have already used a `PTransform` when you read in data from Google Cloud Storage. Whether or not you assigned it to a variable, this created a `PCollection` of strings.

Because Beam uses a generic apply method for `PCollection`s, represented by the pipe operator `|` in Python, you can chain transforms sequentially. For example, you can chain transforms to create a sequential pipeline, like this one:

[Output\_PCollection] = ([Input\_PCollection] | [First Transform]
| [Second Transform]
| [Third Transform])

For this task, you will use a new sort of transform, [a ParDo](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.ParDo). `ParDo` is a Beam transform for generic parallel processing.

The `ParDo` processing paradigm is similar to the “Map” phase of a Map/Shuffle/Reduce-style algorithm: a `ParDo` transform considers each element in the input `PCollection`, performs some processing function (your user code) on that element, and emits zero, one, or multiple elements to an output `PCollection`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `90e4cb5a32786d57` | Provenance: `extracted_page`

`ParDo` is useful for a variety of common data processing operations, however there are special `PTransform`s in Python to make the process simpler, including:

- **Filtering a dataset.** You can use `Filter` to consider each element in a `PCollection` and either output that element to a new `PCollection`, or discard it depending on the output of a Python callable which returns a boolean value.
- **Formatting or type-converting each element in a dataset.** If your input `PCollection` contains elements that are of a different type or format than you want, you can use `Map` to perform a conversion on each element and output the result to a new `PCollection`.
- **Extracting parts of each element in a dataset.** If you have a `PCollection` of records with multiple fields, for example, you can also use `Map` or `FlatMap` to parse out just the fields you want to consider into a new `PCollection`.
- **Performing computations on each element in a dataset.** You can use `ParDo`, `Map`, or `FlatMap` to perform simple or complex computations on every element, or certain elements, of a `PCollection` and output the results as a new `PCollection`.

To complete this task, you need to write a `Map` transform that reads in a JSON string representing a single event, parses it using the Python [`json` package](https://docs.python.org/3/library/json.html), and outputs the dictionary returned by `json.loads`.

`Map` functions can be implemented in two ways, either *inline* or via a *predefined callable*. You write inline `Map` functions like this:

p | beam.Map(lambda x : something(x))

Alternatively, `beam.Map` can be used with a Python callable defined earlier in the script:

def something(x):
y = # Do something!
return y
p | beam.Map(something)

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `3b247f07985a927c` | Provenance: `extracted_page`

If you need more flexibility, than `beam.Map` (and other lightweight `DoFn`s) offers, then you can implement `ParDo` with custom `DoFn`s that subclass [DoFn](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.core.html#apache_beam.transforms.core.DoFn). This allows them to be more easily integrated with testing frameworks.

class MyDoFn(beam.DoFn):
def process(self, element):
output = #Do Something!
yield output
p | beam.ParDo(MyDoFn())

Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 5. Write to a sink

At this point, your pipeline reads a file from Google Cloud Storage, parses each line, and emits a Python dictionary for each element. The next step is to write these objects into a BigQuery table.

1. While you can instruct your pipeline to create a BigQuery table if needed, you will need to create the dataset ahead of time. This has already been done by the `generate_batch_events.sh` script. You can examine the dataset using the following code:

# Examine dataset
bq ls
# No tables yet
bq ls logs

To output your pipeline’s final `PCollection`s, you apply a *Write* transform to that `PCollection`. *Write* transforms can output the elements of a `PCollection` to an external data sink, such as a database table. You can use *Write* to output a `PCollection` at any time in your pipeline, although you’ll typically write out data at the end of your pipeline.

The following example code shows how to apply a `WriteToText` transform to write a `PCollection` of string to a text file:

p | "WriteMyFile" >> beam.io.WriteToText("gs://path/to/output")

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `3818e0f8240a17b5` | Provenance: `extracted_page`

2. In this case, instead of using `WriteToText`, use [`WriteToBigQuery`](https://beam.apache.org/releases/pydoc/2.9.0/apache_beam.io.gcp.bigquery.html).

This function requires a number of things to be specified, including the specific table to write to and the schema of this table. You can optionally specify whether to append to an existing table, recreate existing tables (helpful in early pipeline iteration), or create the table if it doesn't exist. By default, this transform *will* create tables that don't exist and *won't* write to a non-empty table.

3. However, we do need to specify our schema. There are two ways to do this. We can specify the schema as a single string or in JSON format. For example, suppose our dictionary has three fields: name (of type `str`), ID (of type `int`) and balance (of type `float`). Then we can specify the schema in a single line:

table\_schema = 'name:STRING,id:INTEGER,balance:FLOAT'

Or specify it as JSON:

table\_schema = {
"fields": [
{
"name": "name",
"type": "STRING"
},
{
"name": "id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "balance",
"type": "FLOAT",
"mode": "REQUIRED"
}
]
}

In the first case (the single string), all fields are assumed to be `NULLABLE`. We can specify the mode if we use the JSON approach instead.

4. Once we have defined the table schema, then we can add the sink to our DAG:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `d93e56896de97be6` | Provenance: `extracted_page`

p | 'WriteToBQ' >> beam.io.WriteToBigQuery(
'project:dataset.table',
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
**Note:** `WRITE_TRUNCATE` will delete and recreate your table each and every time. This is helpful in early pipeline iteration, especially as you are iterating on your schema, but can easily cause unintended issues in production. `WRITE_APPEND` or `WRITE_EMPTY` are safer.

Remember to define the table schema **and** add the BigQuery sink to your pipeline. Remember, if you get stuck, refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

## Task 6. Run your pipeline

1. Return to the terminal, and run your pipeline using almost the same command as earlier. However, now use the `DataflowRunner` to run the pipeline on Dataflow.

# Set up environment variables
cd $BASE\_DIR
export PROJECT\_ID=$(gcloud config get-value project)
# Run the pipelines
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region={{{project\_0.startup\_script.lab\_region|Region}}} \
--stagingLocation=gs://$PROJECT\_ID/staging/ \
--tempLocation=gs://$PROJECT\_ID/temp/ \
--runner=DataflowRunner \
--machine\_type=e2-standard-2

The overall shape should be a single path, starting with the `Read` transform and ending with the `Write` transform. As your pipeline runs, workers will be added automatically, as the service determines the needs of your pipeline, and then disappear when they are no longer needed. You can observe this by navigating to [Compute Engine](https://console.cloud.google.com/compute), where you should see virtual machines created by the Dataflow service.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `6ca5e340d0c5aca4` | Provenance: `extracted_page`

**Note:** 
If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to `DirectRunner` to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by `DirectRunner`.

2. Once your pipeline has finished, return to the BigQuery browser window and query your table.

If your code isn’t performing as expected and you don’t know what to do, check out the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/1_Basic_ETL/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Run your pipeline

## Lab part 2. Parameterizing basic ETL

*Approximately 20 minutes*

Much of the work of data engineers is either predictable, like recurring jobs, or it’s similar to other work. However, the process for running pipelines requires engineering expertise. Think back to the steps that you just completed:

1. You created a development environment and developed a pipeline. The environment included the Apache Beam SDK and other dependencies.
2. You executed the pipeline from the development environment. The Apache Beam SDK staged files in Cloud Storage, created a job request file, and submitted the file to the Dataflow service.

It would be much better if there were a way to initiate a job through an API call or without having to set up a development environment (which non-technical users would be unable to do). This would also allow you to run pipelines.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `6841b3aac333c829` | Provenance: `extracted_page`

Dataflow Templates seek to solve this problem by changing the representation that is created when a pipeline is compiled so that it is parameterizable. Unfortunately, it is not as simple as exposing command-line parameters, although that is something you do in a later lab. With Dataflow Templates, the workflow above becomes:

1. Developers create a development environment and develop their pipeline. The environment includes the Apache Beam SDK and other dependencies.
2. Developers execute the pipeline and create a template. The Apache Beam SDK stages files in Cloud Storage, creates a template file (similar to job request), and saves the template file in Cloud Storage.
3. Non-developer users or other workflow tools like Airflow can easily execute jobs with the Google Cloud console, gcloud command-line tool, or the REST API to submit template file execution requests to the Dataflow service.

In this lab, you will practice using one of the many [Google-created Dataflow Templates](https://cloud.google.com/dataflow/docs/templates/provided-templates) to accomplish the same task as the pipeline that you built in Part 1.

## Task 1. Create a JSON schema file

Just like before, you must pass the Dataflow Template a JSON file representing the schema in this example.

1. Return to the terminal in your IDE. Run the following commands to navigate back to the main directory, then grab the schema from your existing `logs.logs` table:

cd $BASE\_DIR/../..
bq show --schema --format=prettyjson logs.logs

2. Now, capture this output in a file and upload to GCS. The extra `sed` commands are to build a full JSON object that Dataflow will expect.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `216dd68079969549` | Provenance: `extracted_page`

bq show --schema --format=prettyjson logs.logs | sed '1s/^/{"BigQuery Schema":/' | sed '$s/$/}/' > schema.json
cat schema.json
export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp schema.json gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Creating a JSON schema file

## Task 2. Write a JavaScript user-defined function

The Cloud Storage to BigQuery Dataflow Template requires a JavaScript function to convert the raw text into valid JSON. In this case, each line of text is valid JSON, so the function is somewhat trivial.

1. To complete this task, create a **New File** in the **dataflow\_python** folder in the file explorer of your IDE.
2. To create **New File**, click on **File >> New >> Text File**.
3. Rename the file name as **transform.js**, to rename the file name right click on it.
4. Open **transform.js file** in the editor panel, click on the file to open it.
5. Copy the function below to the transform.js file and save it:

function transform(line) {
return line;
}

6. Then run the following to copy the file to Google Cloud Storage:

export PROJECT\_ID=$(gcloud config get-value project)
gcloud storage cp \*.js gs://${PROJECT\_ID}/

Click **Check my progress** to verify the objective.
Write a JavaScript user-defined function in Javascript file

## Task 3. Run a Dataflow Template

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `270de3e33a0e1a24` | Provenance: `extracted_page`

1. Go to the [Dataflow Web UI](https://console.cloud.google.com/dataflow).
2. Click **CREATE JOB FROM TEMPLATE**.
3. Enter a Job name for your Dataflow job.
4. Under **Dataflow template**, select the **Text Files on Cloud Storage to BigQuery** template under the **Process Data in Bulk (batch)** section, NOT the Streaming section.
5. Under **Cloud Storage Input File**, enter the path to `events.json` in the form
6. Under **Cloud Storage location of your BigQuery schema file**, write the path to your `schema.json` file, in the form
7. Under **BigQuery output table**, enter
8. Under **Temporary BigQuery directory**, enter a new folder within this same bucket. The job will create it for you.
9. Under **Temporary location**, enter a second new folder within this same bucket.
10. Leave **Encryption** at **Google-managed encryption key**.
11. Click to open **Optional Prameters**.
12. Under **JavaScript UDF path in Cloud Storage**, enter in the path to your `.js`, in the form
13. Under **JavaScript UDF name**, enter `transform`.
14. Uncheck **Use default machine type**.
15. Under **General purpose**, choose the following:

Series: **E2**   
    Machine type: **e2-standard-2 (2 vCPU, 8 GB memory)**
16. Click **Run Job** button.

While your job is running, you may inspect it from within the Dataflow Web UI.

Click **Check my progress** to verify the objective.
Running a Dataflow Template

## Task 4. Inspect the Dataflow Template code

The code for the Dataflow Template you just used is located in this [TextIOToBigQuery](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java) guide.

- Scroll down to the main method. The code should look familiar to the pipeline you authored!

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `8ad459ceae3861c3` | Provenance: `extracted_page`

- It begins with a `Pipeline` object, created using a `PipelineOptions` object.
  - It consists of a chain of `PTransform`s, beginning with a [TextIO.read()](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) transform.
  - The [PTransform after the read transform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L97) is a bit different; it allows one to use Javascript to transform the input strings if, for example, the source format doesn’t align well with the BigQuery table format; for documentation on how to use this feature, see [this](https://cloud.google.com/dataflow/docs/guides/templates/provided-batch#gcstexttobigquery) page.
  - The [PTransform after the Javascript UDF](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L103) uses a library function to convert the Json into a tablerow; you can inspect that code [here](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/common/BigQueryConverters.java#L324).
  - The [write PTransform](https://github.com/GoogleCloudPlatform/DataflowTemplates/blob/main/v1/src/main/java/com/google/cloud/teleport/templates/TextIOToBigQuery.java#L106) looks a bit different because instead of making use of a schema that is known at graph compile-time, the code is intended to accept parameters that will only be known at run-time. The [NestedValueProvider](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/options/ValueProvider.html) class is what makes this possible.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607614
ID: `067765c67e9fb168` | Provenance: `extracted_page`

Make sure to check out the next lab, which will cover making pipelines that are not simply chains of `PTransform`s, and how you can adapt a pipeline you’ve built to be a custom Dataflow Template.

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

Previous

Next

## 07. Quiz 1 - Beam Concepts Review (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607615

### [page] Quiz 1 - Beam Concepts Review
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607615
ID: `71eddc69fa938e6f` | Provenance: `extracted_page`

# Quiz 1 - Beam Concepts Review

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607615

# Quiz 1 - Beam Concepts Review

3 questions

15 minutes

66% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/229/quizzes/607615/start)

Previous

Next

## 08. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607616

### [page] Beam Concepts Review - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607616
ID: `f1934124db654d13` | Provenance: `extracted_page`

# Beam Concepts Review - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607616

Download document

Previous

Next

### [recovered_document] document: 607616
Source: https://www.skills.google/paths/16/course_templates/229/documents/607616
ID: `ff11c6c5302dc286` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Additional Exercises
○
Transform Catalog
■
Java
■
Python
○
Beam Katas
●
Reference
○
Basics of the Beam Model
○
Beam Programming Guide
○
Beam Learning Resources
○
Common Pipeline Patterns

## 09. Windows (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607617, https://www.youtube.com/watch?v=BFpw6jqHq9A

### [page] Windows, Watermarks, and Triggers - Windows | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607617
ID: `65b535b5baddfe31` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Windows | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607617

Previous

Mark as completed
Next

### [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 0.69-113.79s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=0s
ID: `572da714b0fcf4d1` | Provenance: `whisper_hq`

Hi, it's me again, Israel Erraiz, a strategic cloud engineer at Google. In this video, you will learn about how to process data in streaming with Dataflow. For that, there are three main concepts that you need to learn. How to group data in Windows, the importance of watermarks to know when the window is ready to produce results, and how you can control when and how many times the window will emit output. Let's start talking about Windows. is likely that your first experience with data processing pipelines is processing data in batch. Batch pipelines are often run on some schedule, for instance once a day, so they produce fresh results with frequency. Running batch pipelines with a certain frequency is also a way to chunk data. So when we have large amounts of data, we can divide the processing and handle all the data by doing batches. In situations like this, what you probably need as a streaming pipeline. It is likely that your data is not stationary, despite being processed in batches. The batches are artificial splits to simplify the processing of data. If your data is not stationary, Apache Veeam lets you handle it as a string of continuous data. However, dealing with strings is not only a matter of continuity and making splits to process data. there are other inherent problems to processing data and streaming. One of the main problems you have to deal with when processing data and streaming is a lack of order. Imagine a situation where you are processing events coming from a mobile application. One of your users, here shown as a green square, started using the application at home at eight in the morning. You received some messages in your pipeline. Good. Then another user, shown here

### [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 113.79-233.41s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=113s
ID: `5db2ace55361fbc7` | Provenance: `whisper_hq`

as a yellow hexagon did the same but this user was riding the subway in a tunnel with no phone coverage. When the user returns to the surface and there is phone coverage, you get the message with some delay. But wait, it may be worse. Yet another user, the circle in blue here, was using your fantastic application while flying on a very long transcontinental flight using their mobile phone in airplane mode. This user enables the phone signal when they arrive at the destination and suddenly you start getting more messages that were produced at 8 in the morning, but that you are only seeing hours later. How can you deal with out of order data? And how can you make splits to process data? The answer to both is Windows. But But these windows are not just simple groups or batches of data, let's see why. So a window is just a way to divide data in groups, in order to do some transformations with the data. Windowing divides data into time-based finite chunks. Windows are required when doing aggregations over unbounded data using bin primitives, such as a group by key or combiners. However, you can also do aggregations using state and timers without having to use a window. In streaming pipelines, there are two dimensions of time, processing time and event time. In processing time, Dataflow assigns the current timestamp to every new message. In event time, we use instead the timestamp of the messages, as it was set in the original source when the message was produced. If you group messages by processing time, this is the same as micro-batching. Messages that were produced around the same time, if they arrive out of order, will be assigned to different batches. Processing time is fine depending on the kind of calculations you want to perform, but event

### [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 233.41-363.19s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=233s
ID: `54da1b4dfb992c65` | Provenance: `whisper_hq`

time enables you to apply a more complex aggregation logic to the data. In event time, messages are grouped together depending on their timestamps generated at the source, not depending on the moment of their arrival. For instance, one message may be late and arrive very closely to another on-time message. These two messages belong to different windows, but are arriving at approximately the same time. Dataflow reads the message's timestamps, determines that one of the messages was actually late and assigns it back to the proper window, assuming the window is still open or waiting for late data. By doing this, we can recover the order and groups of data as they were produced in the source, even if they arrive out of order to data flow. This is a very powerful feature of streaming pipelines, and herein lies the possibilities of doing complex and sophisticated calculations in streaming pipelines, even in the case of out-of-order delivery. Apache Bean includes three different types of windows that are available by default. Fixed, sliding, and sessions. We can also create custom window types. Fixed windows are those that are divided into tiny slices. For example, hourly, daily, monthly fixed time windows consist of consistent non-overlapping intervals. Sliding time windows also represent time intervals in the data stream. However, sliding time windows may overlap. For example, each window will make capture 60 seconds worth of data, but a new window will start every 30 seconds. The frequency with which sliding windows begin is called a period. A typical application of sliding windows would be to calculate a moving average. Session-based windows capture bursts of user activity. Session windows are defined by a minimum gap duration and the timing is triggered by another

### [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 363.19-377.31s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=363s
ID: `60f2cb62da09ec19` | Provenance: `whisper_hq`

element. Session windows are data-dependent windows. They are not known ahead of time. You need to look at the data to figure them out. Those are user sessions, user navigating on a website, etc.

## 10. Watermarks (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607618, https://www.youtube.com/watch?v=bYNTyTPjOk4

### [page] Windows, Watermarks, and Triggers - Watermarks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607618
ID: `26b07f8ed4bfb478` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Watermarks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607618

Previous

Mark as completed
Next

### [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 0.48-114.6s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=0s
ID: `f8a55c015d4dc88f` | Provenance: `whisper_hq`

With Windows, you decide where you put the message. But you now need to make another additional decision. When is the window going to emit the results? At the first glance, you may decide just to emit the results when the window closes. This is very intuitive if you have fixed windows. But in other situations, like session windows, it might not be so obvious. In addition to this, you will also receive late data, so you need to decide how to trigger output in the case of late data. But how is late data defined? If you are windowing by event time, your messages will be within the boundaries of the window. How do you decide if a message is late? Or that you have waited long enough for late data? This is where the concept of a watermark becomes useful. Let's focus on how windows work when there is no latency and no late data. In an ideal world, if there were no latency and everything was instantaneous, then these fixed time windows would just flash at the close of the window. At the very microsecond that the time H2 begins, a one-minute window terminates and flashes all the data. But this is only if there is no latency. But in the real world, in streaming pipelines, the order of our data will be altered. Even if you receive data in perfect order when it is processed in the pipeline in a distributed system, different messages will take different processing times, and that order will be lost. How can you decide that the window can be closed if the data is out of order? How can you be sure that no further and ordered messages will be received? In streaming pipelines, there are two dimensions of time. The relationship between the two defines what is called the watermark. The watermark is the relationship between the

### [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 114.6-235.16s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=114s
ID: `d269755b0306261d` | Provenance: `whisper_hq`

processing timestamp and the event timestamp. The processing timestamp is the moment the message arrives at the pipeline. Ideally, both should be the same with no delays. However, this rarely happens. There are always delays, latencies and so on. Any message that arrives before the watermark is said to be early. This happens too. If it arrives right after at the watermark, it's said to be on time. And if it arrives later, then it is late data. So the watermark is what defines whether a message is early or late. The watermark cannot be calculated because it depends on messages we have not yet seen. So Dataflow estimates the watermark as the oldest time stamp waiting to be processed. This estimation is continuously updated with every new message that is received. Now, why do you need to keep two dimensions of time and a watermark definition? Let's see how watermarks help decide when a window is complete and you can proceed with your calculations. In a real-world setting, data will always arrive with some lag time. This lag time is the difference between when the data was expected and when the data is actually arriving. This deviation from the ideal expectation is what we call the watermark. Data4 will keep track of the lag of every message, and will try to predict the value of the watermark lag in the future. When the timestamp of the last message is after or at the value of the watermark, then it means that the window can be considered complete. Any message received after this moment will be considered late. In this example, data 1 is late, because it is arriving much later than when it was expected. That is, it is arriving much later than the watermark. So data is only late when it is compared to the watermark. It doesn't make sense to talk about

### [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 235.16-346.22s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=235s
ID: `260aa2c16df7283c` | Provenance: `whisper_hq`

late data unless we have a watermark. DataFlow will wait until the watermark is trespass to close the window. It actually waits for some additional time, as a form of buffer. But after that, the window is flashed and the result is emitted. Any message coming after this moment will be considered late. You will need to make a decision about what to do with late data. The default behavior is to drop late data. But as you will see in the triggers section, you can choose to wait for late data and emit results again if there are any late messages. When you run a streaming pipeline in Dataflow, the job metrics page in Dataflow contains some details about the watermark values. The data freshness metric is actually related to the watermark of your input data. When you are processing fresh data, the data freshness metric value decreases when the window is closed, and those messages are considered now fully processed. Data has not waited until it starts being processed by Dataflow. In these situations, the watermark will be close to real time. Data freshness is the difference between real time and the timestamp of the oldest message waiting to be processed. The watermark is actually the timestamp of the oldest message that has not been processed yet. So data freshness is a measurement of how far the oldest message is far from the current moment. When you see a monotonically increasing value, it means that data has to wait at the input for more time, waiting to start to be processed. There could be two reasons for the additional wait. It could be because your pipeline is busy processing messages, or it could be because the input has increased very quickly and data is accumulating at the input, or it could be because of both. How can we distinguish between both situations?

### [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 346.22-458.24s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=346s
ID: `8c8f3e4b5266dca5` | Provenance: `whisper_hq`

For that, system latency is a useful metric. System latency measures the time it takes to fully process a message. This includes any waiting time in the input source. If for some reason the pipeline needs more time to process a message, then system latency will increase. For instance, because the pipeline is busy processing a complex message. When system latency keeps increasing and data freshness keeps increasing too, it means that the pipeline cannot process more messages until it does not finish processing the current messages. You are not necessarily receiving a lot of more messages. The pipeline is just taking longer to process the current messages. But if system latency remains constant or reduces, and does not monotonically increase, and data freshness value is monotonically increasing, that could be because there are many more messages at the input. For instance, we have received like a peak at the input. The pipeline keeps processing data at the same pace, so latency doesn't increase system latency, but unless Dataflow adds more workers to the pipeline, it will not be able to catch up with the input peak, and data freshness increases. If you are running without scaling, in this situation, Dataflow will spin up more workers to process this additional data received at the input. So although we don't get actual watermark values from Dataflow, with the freshness and latency metrics, we can reason about the situation of our pipeline, and diagnose if we are getting more input, or if the pipeline is busy doing more calculations. Dataflow itself uses these metrics to decide when to upscale or downscale, to adapt the amount of resource used to the actual demand of data processing. The ideal situation for a streaming pipeline is to have both stable data freshness and

### [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 458.24-557.58s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=458s
ID: `7c6af1b2ee0d1979` | Provenance: `whisper_hq`

system latency values. If data freshness monotonically increases and latency doesn't increase, that's evidence that you are receiving more input data. will spin up new workers because of the size of the backlog to be processed is increasing. If latency increases and data freshness is stable, then messages are taking more time in the pipeline to be processed. CPU usage will probably increase, so data flow will spin up new workers, but you may also see other situations that increase latency but no CPU usage. For instance, if you are accessing an external service or API and the service may be overloaded and taking a long time to respond. CPU usage will not be high, but the latency will increase. In that situation, autoscaling would not create more workers. They would be useless anyways to accelerate the pipeline in that situation. And if both metrics monotonically increase, then your backlog is increasing and your pipeline is also taking more time to process existing messages. Autoscaling should create more workers to adapt to the increasing demand. Thank you.

## 11. Triggers (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607619, https://www.youtube.com/watch?v=D4eU4HdIzgs

### [page] Windows, Watermarks, and Triggers - Triggers | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607619
ID: `6d86619cdb982c5e` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Triggers | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607619

Previous

Mark as completed
Next

### [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 0.24-112.56s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=0s
ID: `5628cbd32321ebe6` | Provenance: `whisper_hq`

You have seen how the watermark is useful to have an idea of data completeness and how to use metrics to see how the watermark is evolving. The default behavior is to trigger results when the watermark is passed, but that can be often a very long time. Do you have to wait that long before you can see results coming out of your windows? No, you don't. Triggers are useful to define in precise detail when we want to see the results of our window. let's see how triggers work by using triggers you can control the latency to produce a result or you can ensure the data completeness before you emit a result or a combination of both triggers can be based on event time for instance emit results after 30 seconds as measured by the messages and stamps or on processing time for instance emit results every 30 seconds as measured by the worker's clock, regardless of the messages and stamps. And they can also be based on data. For instance, emit some results after seeing 25 messages. Or you can use any combination of the above triggers. With a composite trigger, we can implement a very complex logic for deciding when and how many times to trigger the results of our windows. The default behavior is to trigger at the watermark. So if you don't specify a trigger, you are actually using the trigger after watermark. After watermark is an event time trigger. We could also apply any other trigger using event time. The messages time stamps are used to measure time with these triggers. But we could also add custom triggers. If the trigger is based on processing time, the actual clock real time is used to decide when to emit the results. For instance, you could decide to emit exactly every 30 seconds, regardless of the timestamps of the messages

### [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 112.56-226.36s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=112s
ID: `06d96219bb7ec5e7` | Provenance: `whisper_hq`

that have arrived to the window. After count is an example of a data-driven trigger. Rather than emitting results based on time, here we trigger based on the amount of data that has arrived within the window. The combination of several types of triggers opens a world of possibilities with streaming pipelines. We may emit some results early, using after processing time, and then again at the watermark when data is complete, and then for the next five messages that arrive late after the watermark. In summary, you can use triggers to make sure that you emit results early, which is to say with minimal latency. Or you can use them to make sure that you process late data and that your results include all the relevant messages, even if those messages are delayed. Or you can combine the two conditions. For instance, make sure that you emit results early and later repeat the calculation and emit new results when data is complete. But when you emit results several times, how does Apache Beam repeat the calculation? You can actually control that. Let's talk about accumulation modes. When you trigger the window several times, you have to decide on the desired accumulation mode. There are two accumulation modes in Apache Beam. Accumulate and discard. With accumulate, every time you trigger a gain in the same window, the calculation is just repeated, with all the messages that have been included in the window so far. With discard, once some messages have been used for a calculation, those messages are discarded. If new messages arrive later and there is a new trigger, the result will only include the new messages. those messages will be discarded again, should there be any additional trigger later. Let's see how these modes work with an example.

### [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 226.36-349.82s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=226s
ID: `4e72377aaa136ae7` | Provenance: `whisper_hq`

This example is using fixed windows of 10 minutes, but you don't want to wait so long until you see results, so the trigger is set to event timed every couple of minutes. In the first trigger, the window has only seen 2 messages, and we emit the list containing just 2 messages. By the time the next trigger fires up, the window has received 4 more messages. Now the trigger emits the list again containing the previous messages and the new messages. The third trigger again includes all the previous messages and the new messages. If your window is very wide, using accumulate as the accumulation mode may consume considerable resources, as the accumulated output has to be stored while the window is still open. The windows and the messages here are the same as in the previous slide, but now we have set the accumulation mode to discard. Every new trigger will only use the new messages that the window has received so far, and once the result is emitted, it will discard those messages. If the calculation you need to make with your windows is associative and commutative, you can safely update that calculation using discard mode without any loss of accuracy. In the output storage where you store the partial results, you should be able to aggregate the partial results to get the actual calculation value. The main advantage of using the discard mode is that the performance will not suffer even if you use a very wide window because no state, no accumulation is stored for very long, only until the next trigger is released. Let's see how to specify triggers in Apache Bean. These examples here are in Python. In the example at the top, the pipeline triggers more than once per window. There will be a trigger 30 seconds after opening the window. And then again once the watermark is reached.

### [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 349.82-467.07s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=349s
ID: `dfe3b0ef3eb6bba3` | Provenance: `whisper_hq`

After that, for every late message within the first two days, there will be an additional trigger. So every window will produce more than one output. Bear that in mind when designing your trigger. In the example at the bottom, the window is not triggered at the watermark, but whenever the window sees 100 messages, or 60 seconds have passed, whichever happens first. The trigger only computes the deltas. Once a trigger is calculated, the previous messages are discarded. Because the window allows for two days to wait for late data, the trigger will produce output if we have late messages within two days after the watermark. So even if we are not triggering at the watermark, the watermark is still important. You may have heard, by the way, that the Python SDK of Apache Bean doesn't support setting a value for allowed lateness. That was the case some time ago. But now allowed lateness is fully supported in Python, in Dataflow and other runners. These are the same examples, but in Java. Here you need to specify the type of the P collection. We are assuming it's a string, but it could be actually any other type, even a custom class. The API is different than in the case of Python, more adapted to the customs of Java. But the concepts are exactly the same as those shown in the previous slide. You have learned how to process data in streaming with Apache Beam. Streaming is not only about the continuity of data. It has other important features as well. The most prominent, lack of order when receiving data. Windows can help with that. Window by event time lets you recover the natural order of the data. But you can also use processing time, which is more like micro-batching. To emit results in a window, watermarks are important to know if our data is complete

### [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 467.07-489.65s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=467s
ID: `2df2a9e9aeb6f0ed` | Provenance: `whisper_hq`

or whether we should still wait for more data. If data arise after the watermark, that data will be considered late. That's not a big deal. With triggers, we can decide how to deal with late data. Remember that custom triggers let you decide when to meet results, early when the data is complete and so on. And the window may have several triggers.

## 12. Serverless Data Processing with Dataflow - Batch Analytics Pipelines with Dataflow (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607620

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `3ac580d89878d0a8` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607620

#### Checkpoints

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

Generate synthetic data

Check my progress

/ 10

Aggregating site traffic by user and run your pipeline

Check my progress

/ 10

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

Basic familiarity with Java.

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `1fad1c2d9ada0a38` | Provenance: `extracted_page`

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `11fda1aea0b2ecdf` | Provenance: `extracted_page`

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

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `333748baea5da953` | Provenance: `extracted_page`

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Part 1: Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 1. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 3\_Batch\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `32789d34e1ca3377` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at `gs://my-project-id/events.json`.

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click *Check my progress* to verify the objective.
Generate synthetic data

## Task 2. Sum pageviews per user

1. Open up `BatchUserTrafficPipeline.java` in your IDE, which can be found in `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing.

2. The next step in the pipeline is to aggregate the events by each unique `user_id` and count pagviews for each. Any easy way to do this on `Rows` or objects with a Beam schema is to use the `Group.byFieldNames()` transform and then perform some aggregations on the resulting group. For example:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `659e1372949343df` | Provenance: `extracted_page`

purchases.apply(Group.<MyObject>byFieldNames("userId", "address"));

will return a PCollection of rows with two fields, "key" and "values". The "key" field is itself a `Row` with schema `<userID:STRING, address:STRING>` representing every unique combination of `userID` and `address`. The "values" field is of type `ITERABLE[ROW[MyObject]]` containing all of the objects in that unique group.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING, streetAddress:STRING} |
| values | ITERABLE[ROW[Purchase]] |

3. This is most useful when you can perform aggregate calculations on this grouping and name the resulting fields, like so:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"));

This returns a "key" "value" `Row`, as opposed to "values" plural.

| **FieldName** | **FieldType** |
| --- | --- |
| key | ROW{userId:STRING} |
| value | ROW{numPurchases: INT64, totalSpendCents: INT64, largestPurchases: INT64} |

The [Sum](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Sum.html) and [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html) transforms are perfect for this use. Sum and Count are examples of [Combine](https://beam.apache.org/releases/javadoc/2.22.0/index.html?org/apache/beam/sdk/transforms/Combine.html) transforms that can act on groups of data.

**Note:** In this example you could aggregate on any of the fields for `Count.combineFn()`, or even on the wildcard field `*`, as this transform is simply counting how many elements are in the entire group.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `bb99000a71a00a49` | Provenance: `extracted_page`

4. The next step in the pipeline is to aggregate events by user\_id, sum the pageviews, and also calculate some additional aggregations on num\_bytes, for example total user bytes.

To complete this task, add another transform to the pipeline which groups the events by `user_id` and then performs the relevant aggregations. Keep in mind the input, the CombineFns to use, and how you name the output fields.

## Task 3. Flatten the schema

At this point, your new transform is returning a `PCollection` with schema `<Key,Value>` as already mentioned. If you run your pipeline as is, it will be written to BigQuery as two nested [RECORDS](https://cloud.google.com/bigquery/docs/nested-repeated), even though there is essentially only one row of values in each.

1. You can avoid this by adding a `Select` transform like the following:

purchases.apply(Group.byFieldNames("userId")
.aggregateField("itemId", Count.combineFn(), "numPurchases")
.aggregateField("costCents", Sum.ofLongs(), "totalSpendCents")
.aggregateField("costCents", Max.ofLongs(), "largestPurchases"))
.apply(Select.fieldNames("key.userId", "value.numPurchases", "value.totalSpendCents", "value.largestPurchases")

This will retain the relevant field names in the new flattened Schema, and remove "key" and "value".

2. To complete this task, add a `Select` Transform to flatten the schema of your new row.

**Note:** Remember to change the object hint in `BigQueryIO.<CommonLog>write()` to `<Row>` if you haven't already.

## Task 4. Run your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `35b363e9616c33a7` | Provenance: `extracted_page`

- Return to Cloud Shell and execute the following command to run your pipeline using the Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchUserTrafficPipeline.java).

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchUserTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by user and running your pipeline

## Task 5. Verify results in BigQuery

1. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.
2. If you are curious, comment out your `Select` transform step and re-run the pipeline to see the resulting BigQuery schema.

## Part 2: Aggregating site traffic by minute

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `c56b31bb0cde8b87` | Provenance: `extracted_page`

In this part of the lab, you create a new pipeline called BatchMinuteTraffic. BatchMinuteTraffic expands on the basic batch analysis principles used in BatchUserTraffic and, instead of aggregating by users across the entire batch, aggregates by when events occurred.

- In the IDE, open up the file `BatchMinuteTrafficPipeline.java` inside `3_Batch_Analytics/labs/src/main/java/com/mypackage/pipeline`.

## Task 1. Add timestamps to each element

An unbounded source provides a timestamp for each element. Depending on your unbounded source, you may need to configure how the timestamp is extracted from the raw data stream.

However, bounded sources (such as a file from TextIO, as is used in this pipeline) do not provide timestamps.

1. You can parse the timestamp field from each record and use the [WithTimestamps](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/WithTimestamps.html) transform to attach the timestamps to each element in your PCollection:

PCollection<MyClass> unstamped = ...;
PCollection<MyClass> stamped =
unstampedLogs.apply(WithTimestamps.of((MyClass m) -> org.joda.time.Instant.parse(m.getTimestamp())));

2. To complete this task, add a transform to the pipeline that adds timestamps to each element of the pipeline.

## Task 2. Window into one-minute windows

Windowing subdivides a `PCollection` according to the timestamps of its individual elements. Transforms that aggregate multiple elements, such as `GroupByKey` and Combine, work implicitly on a per-window basis — they process each `PCollection` as a succession of multiple, finite windows, though the entire collection itself may be of unbounded size.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `f641fa6d8047164c` | Provenance: `extracted_page`

You can define different kinds of windows to divide the elements of your `PCollection`. Beam provides several windowing functions, including:

- Fixed-time windows
- Sliding-time windows
- Per-session windows
- Single global window
- Calendar-based windows (not supported by the Beam SDK for Python)

In this lab, you use fixed-time windows. A fixed-time window represents a consistent duration, non-overlapping time interval of consistent duration in the data stream. Consider windows with a five-minute duration: all of the elements in your unbounded `PCollection` with timestamp values from 0:00:00 up to (but not including) 0:05:00 belong to the first window, elements with timestamp values from 0:05:00 up to (but not including) 0:10:00 belong to the second window, and so on.

1. Implement a fixed-time window with a one-second duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that windows elements into windows one minute long.

To learn more about other types of windowing, read [the section on window functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions) in the Apache Beam documentation.

## Task 3. Count events per window

Next, the pipeline needs to compute the number of events that occurred within each window. In the BatchUserTraffic pipeline, a Sum transform was used to sum per key. However, unlike in that pipeline, in this case the elements have been windowed and the desired computation needs to respect window boundaries.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `61c6dee675dd7fd4` | Provenance: `extracted_page`

Despite this new constraint, the Combine transform is still appropriate. That’s because Combine transforms automatically respect window boundaries.

1. Refer to the documentation for [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) for how to add a new transform that counts the number of elements per window.

As of Beam 2.22, the best option to count elements of rows while windowing is to use `Combine.globally(Count.<T>combineFn()).withoutDefaults()` (that is, without using full-on SQL, which we will cover more in the next lab). This transform will output type `PCollection<Long>` which, you'll notice, is no longer using Beam schemas.

2. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) if you get stuck.

## Task 4. Convert back to a row and add timestamp

In order to write to BigQuery, each element needs to be converted back to a Row object with "pageviews" as a field and additional field called "minute". The idea is to use the boundary of each window as one field and the combined number of pageviews as the other.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `f5036ad482291098` | Provenance: `extracted_page`

Thus far, the elements have always conformed to a Beam schema once converted from a JSON String to CommonLog object, and sometimes reverting back to Row object. The original schema was inferred from the CommonLog POJO via the `@DefaultSchema(JavaFieldSchema.class)` annotation and any subsequently added/deleted fields were specified in pipeline transforms. However, at this point in the pipline, as per the output of the Count transform, every element is of type Long. Therefore, a new Row object will need to be created from scratch.

1. Schemas can be created and registered manually as follows. This code would be added outside the main() method, similar to the `CommonLog` object definition:

// Define the schema for the records.
Schema appSchema =
Schema
.builder()
.addInt32Field("appId")
.addStringField("description")
.addDateTimeField("rowtime")
.build();

2. Subsequent `Row` objects of this schema could then be created in a PTransform, potentially based on inputs such as a `Long`, like:

Row row =
Row
.withSchema(appSchema)
.addValues(1, "Some cool app", new Date())
.build();

3. Usually Beam will require an indication of the new schema on the PTransform if the transform is creating a new row as opposed to mutating a previous one:

.apply().setRowSchema(appSchema)

More on creating versus inferring schemas in [Apache's Beam SQL walkthrough](https://beam.apache.org/documentation/dsls/sql/walkthrough/).

One other issue, at this point, is that the Count transform is only providing elements of type Long that no longer bear any sort of timestamp information.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `f6415a2342c80efa` | Provenance: `extracted_page`

In fact, however, they do, though not in so obvious a way. Apache Beam runners know by default how to supply the value for a number of additional parameters, including event timestamps, windows, and pipeline options; see [Apache's DoFn parameters documentation](https://beam.apache.org/documentation/programming-guide/#other-dofn-parameters) for a full list.

4. To complete this task, write a ParDo function that accepts elements of type Long and emits elements of type Row with schema type `pageViewsSchema`, which has been provided for you, and that has an additional input parameter of type [IntervalWindow](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/IntervalWindow.html). Use this additional parameter to create an instance of [Instant](https://docs.oracle.com/javase/8/docs/api/java/time/Instant.html), and use this to derive a string representation for the minute field":"

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.start().getMillis());
...
r.output(...);
}

## Task 5. Run the pipeline

- Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `51971b65217843b9` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.BatchMinuteTrafficPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--tableName=${TABLE\_NAME}"

Click *Check my progress* to verify the objective.
Aggregating site traffic by minute and running the pipeline

## Task 6. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607620
ID: `5611f62f84edf152` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 13. Serverless Data Processing with Dataflow - Batch Analytics Pipelines with Dataflow (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607621

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `3ea6502dc084da46` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607621

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 25

Generate synthetic data

Check my progress

/ 25

Aggregating site traffic by user and run your pipeline

Check my progress

/ 25

Aggregating site traffic by minute and run the pipeline

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Write a pipeline that aggregates site traffic by user.
- Write a pipeline that aggregates site traffic by minute.
- Implement windowing on time series data.

### Prerequisites

**NOTE:** Lab level is **advanced** and skilled knowledge of python is required.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `56b6fb4e16dafdb5` | Provenance: `extracted_page`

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

## Part A. Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Workbench instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform**, or else you can go to [Agent Platform Dashboard](https://console.cloud.google.com/agent-platform/dashboard?) and click on **Enable APIs > Enable**.
2. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
3. Click **Create New**.
4. **Configure the Instance**:

| **Name** | **Region** | **Zone** | **Advanced Options (Optional)** |
| --- | --- | --- | --- |
| lab-workbench |  |  | If needed, click "Advanced Options" for further customization (e.g., machine type, disk size) |

5. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `c49491f17ebabf32` | Provenance: `extracted_page`

6. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.
7. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Enable Notebook API

1. In the terminal you just opened, run the following command to verify that the Notebook API is enabled.

gcloud services enable notebooks.googleapis.com

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Task 1. Aggregating site traffic by user

In this part of the lab, you write a pipeline that:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `569cb340208287c0` | Provenance: `extracted_page`

1. Reads the day’s traffic from a file in Cloud Storage.
2. Converts each event into a `CommonLog` object.
3. Sums the number of hits for each unique user by grouping each object by user ID and combining the values to get the total number of hits for that particular user.
4. Performs additional aggregations on each user.
5. Writes the resulting data to BigQuery.

## Task 2. Generate synthetic data

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

- In the terminal in your IDE environment, run the following commands:

# Change directory into the lab
cd 3\_Batch\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

# Create and activate virtual environment
python3 -m venv df-env
source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

The script creates a file called `events.json` containing lines resembling the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `ea11bdf5aec977ea` | Provenance: `extracted_page`

{"user\_id": "-6434255326544341291", "ip": "192.175.49.116", "timestamp": "2019-06-19T16:06:45.118306Z", "http\_request": "\"GET eucharya.html HTTP/1.0\"", "lat": 37.751, "lng": -97.822, "http\_response": 200, "user\_agent": "Mozilla/5.0 (compatible; MSIE 7.0; Windows NT 5.01; Trident/5.1)", "num\_bytes": 182}

It then automatically copies this file to your Google Cloud Storage bucket at .

- Navigate to [Google Cloud Storage](https://console.cloud.google.com/storage) and confirm that your storage bucket contains a file called events.json.

Click **Check my progress** to verify the objective.
Generate synthetic data

## Task 3. Sum page views per user

This task has two mini challenges. You can refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

In the file explorer, navigate to below mentioned path and open the `batch_user_traffic_pipeline.py` file.

training-data-analyst/quests/dataflow\_python/3\_Batch\_Analytics/lab

### Mini Challenge - #TODO 1:

This pipeline already contains the necessary code to accept command-line options for the input path and the output table name, as well as code to read in events from Google Cloud Storage, parse those events, and write results to BigQuery. However, some important parts are missing and are marked as `#TODOs`.

This is a data modeling task. In this step, you should consider, after you group all the log events by user, what information do you want to calculate for each one?

You need to define the structure (the schema) that will hold the results of your aggregation. You must look at the CommonLog class to see what fields are available to aggregate.

### How to solve it:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `e0ee9d2f6e539b3b` | Provenance: `extracted_page`

1. **Identify the Key:** The class name is `PerUserAggregation`, so the primary piece of information you need to keep is the `user_id`.
2. **Choose Metrics to Calculate:** What can you calculate from a user's collection of `CommonLog` entries?

- **A count:** How many times did the user access the server?
   - **A sum:** What is the total number of bytes (num\_bytes) they downloaded?
   - **A min/max:** What was their first and last activity timestamp?
3. For example:

user\_id: str
page\_views: int
...

### Mini Challenge - #TODO 2:

This is a technical requirement of the Apache Beam framework. The challenge is testing your knowledge of how Beam handles custom data types.

When Apache Beam runs a pipeline, it often needs to send data between different computers (called workers). To do this, it must **serialize** your Python object (like a `PerUserAggregation instance`) into a stream of bytes, send it over the network, and then **deserialize** it back into an object on the other side. A `Coder` is the object that tells Beam how to perform this serialization and deserialization.

If you don't tell Beam how to encode/decode your custom `PerUserAggregation` class, the pipeline will fail with an error.

### How to solve it:

The solution is right in the line above the `#TODOs`. Beam provides a `RowCoder` that works perfectly with NamedTuple classes. You simply need to register a `RowCoder` for your new PerUserAggregation class, just as it was done for `CommonLog`.

4. For example:

beam.coders.registry.register\_coder(PerUserAggregation, ...)

## Task 4. Run your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `31c20bda35547d07` | Provenance: `extracted_page`

Return to the Terminal and execute the following command to run your pipeline using the Cloud Dataflow service. You can run it with DirectRunner if you're having trouble, or refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_user_traffic_pipeline.py)

- In below code snippet, replace `ENTER_REGION_ID` and `ENTER_ZONE_ID` field as per the table below

| **Region** | **Zone** |  |
| --- | --- | --- |
|  |  |  |

- Replace the regional and zonal values as per your lab specifications.

# 1. Set all environment variables
export GCE\_METADATA\_MTLS\_MODE=none
export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export ZONE=ENTER\_ZONE\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export MACHINE\_TYPE=e2-standard-2
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.user\_traffic
# 2. Double-check the input file exists
# This command should NOT return an error.
echo "Verifying input file exists at ${INPUT\_PATH}..."
gcloud storage ls ${INPUT\_PATH}
# 3. Execute the pipeline script
echo "Running the Dataflow pipeline..."
python3 batch\_user\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--worker\_machine\_type=${MACHINE\_TYPE} \
--worker\_zone=${ZONE} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_path=${INPUT\_PATH} \
--table\_name=${TABLE\_NAME}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `0e223f86b4192230` | Provenance: `extracted_page`

- You can check your submitted job in the [Dataflow Dashboard](https://console.cloud.google.com/dataflow/jobs?)
- Once job status is successful, let's verify results in BigQuery. To complete this task, wait a few minutes for the pipeline to complete, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `user_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by user and running your pipeline

## Part B. Aggregating site traffic by minute

In this part of the lab, you create a new pipeline called `batch_minute_traffic`. It expands on the basic batch analysis principles used in `batch_user_traffic` and, instead of aggregating by users across the entire batch, aggregates by when events occurred. There are again multiple `#TODOs` which basically you need to fix or can take help from the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py)

In the IDE, navigate to below path and open the file `batch_minute_traffic_pipeline.py`.

3\_Batch\_Analytics/lab

**Note:** Before start working with the main script(batch\_minute\_traffic\_pipeline.py), make sure you go through the two helper files **pipeline\_utils.py** and **setup.py**. To run our dataflow jobs, we will take help of these helper files as pipeline\_utils holds custom Python logic (classes and functions) in a separate module that can be packaged and sent to remote Dataflow workers. Whereas, setup.py acts as the instruction manual for Dataflow, telling it exactly how to bundle your pipeline\_utils.py file into a proper package to be installed on every worker.

## Task 5. Add timestamps to each element

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `8f95aa97e7e91604` | Provenance: `extracted_page`

These `#TODOs` items guide you through building a classic time-series aggregation pipeline in Apache Beam. Each one represents a core concept in batch and stream processing.
The goal of this pipeline is to process a JSON file of web events (events.json), count how many events occurred every minute, and write these minute-by-minute counts to a BigQuery table.

The pipeline flow looks like this:
`Read Text` -> `Parse to CommonLog` -> `TODOs` -> `Write to BigQuery`

The `#TODOs` are the core concept of the pipeline, where the actual aggregation logic happens.

### Mini Challenge - #TODO 1:

You have a collection of CommonLog objects. The next step in the pipeline is to group these events by time (WindowByMinute). Apache Beam cannot do this unless it knows the **event time** for each piece of data. Your challenge is to tell Beam how to find this timestamp within your `CommonLog` object.

### How to solve it:

1. The `add_timestamp` function (defined in pipeline\_utils.py) parses the timestamp string from each log record and attaches it to the element as a proper Beam timestamp, which is required for windowing.
2. For Example:

| 'AddEventTimestamp' >> beam.Map(...)

## Task 6. Window into one-minute windows

Let's move to second task of the script where we transform groups elements as per the challenge.

### Mini Challenge - #TODO 2:

3. This transform groups elements into fixed-size, non-overlapping windows of 60 seconds (one minute) based on their event timestamps.
4. For Example:

| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(...))

5. To learn more about other types of windowing, read the Apache Beam documentation [Section 8.2. Provided windowing functions](https://beam.apache.org/documentation/programming-guide/#provided-windowing-functions).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `473ede6b8420b49b` | Provenance: `extracted_page`

## Task 7. Count events per window

Let's move to the third task of the script where we count events per window.

### Mini Challenge - #TODO 3:

6. This combiner counts the number of elements within each one-minute window. Use `.without_defaults()` to make sure that no output is generated for empty windows.
7. For Example:

| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn())...()

8. To complete this task, add a transform that counts all the elements in each window. Remember to refer to the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) if you get stuck.

## Task 8. Convert back to a row and add timestamp

Let's move to the final task of the script where we convert back to a row and add timestamp

### Mini Challenge - #TODO 4:

9. The `GetTimestampFn` (defined in pipeline\_utils.py) takes the integer count for each window and formats it into a dictionary, adding the window's start time as a string to match the BigQuery schema.
10. To complete this task, write a `ParDo function` that accepts elements of type int, passes in the additional parameter to access window information. Note that the timestamp field in the BigQuery table schema is a STRING, so you will have to convert the timestamp to a string.
11. For Example:

| "AddWindowTimestamp" >> beam.ParDo(...())
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
table\_name,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)

## Task 9. Run the pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `10f063c6fc3bbcc6` | Provenance: `extracted_page`

Once you’ve finished coding, run the pipeline using the command below. Keep in mind that, while testing your code, it will be much faster to change the RUNNER environment variable to DirectRunner, which will run the pipeline locally. For now, we run the pipeline using `Dataflow`.

- Replace the regional and zonal values as per your lab specifications.

| **Region** |  |  |
| --- | --- | --- |
|  |  |  |

export PROJECT\_ID=$(gcloud config get-value project)
export REGION=ENTER\_REGION\_ID
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export MACHINE\_TYPE=e2-standard-2
pip install "apache-beam[dill]"
python3 batch\_minute\_traffic\_pipeline.py \
--project ${PROJECT\_ID} \
--region ${REGION} \
--worker\_machine\_type ${MACHINE\_TYPE} \
--staging\_location ${PIPELINE\_FOLDER}/staging \
--temp\_location ${PIPELINE\_FOLDER}/temp \
--runner ${RUNNER} \
--input\_path ${INPUT\_PATH} \
--table\_name ${TABLE\_NAME} \
--setup\_file ./setup.py

## Task 10. Verify the results

- To complete this task, wait a few minutes for the pipeline to execute, then navigate to [BigQuery](https://console.cloud.google.com/bigquery) and query the `minute_traffic` table.

Click **Check my progress** to verify the objective.
Aggregating site traffic by minute and running the pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607621
ID: `78706b0e7a2c0183` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 14. Serverless Data Processing with Dataflow - Using Dataflow for Streaming Analytics (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607622

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `40ed85a6b247ecdf` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607622

#### Checkpoints

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 10

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to BatchMinuteTrafficPipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `6179b7b693552143` | Provenance: `extracted_page`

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

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `b1779ff2b4f9bf69` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `51c552a783c1ee34` | Provenance: `extracted_page`

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

#### Open the appropriate lab

- Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 5\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

#### Set up the data environment

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `a2465ce965d769f5` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In previous labs, you used [TextIO.read()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.html) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `80f332984ca4a9cd` | Provenance: `extracted_page`

To read from Pub/Sub using Apache Beam’s IO connectors, open the file `StreamingMinuteTrafficPipeline.java` and add a transform to the pipeline that uses the [PubsubIO.readStrings()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.html#readStrings--) function. This function returns an instance of [PubsubIO.Read](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html), which has a method for specifying the source topic as well as the [timestamp attribute](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/pubsub/PubsubIO.Read.html#withTimestampAttribute-java.lang.String-). Note that there is already a command-line option for the Pub/Sub topic name. Set the timestamp attribute to “timestamp”, which corresponds to an attribute that will be added to each Pub/Sub message. In the event that message publication time is sufficient, this step would be unnecessary.

**Note:** Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e. late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload.You can see the client code generating the messages you'll use in [Github](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `675da3f590f353d4` | Provenance: `extracted_page`

To complete this task, add a transform that reads from the Pub/Sub topic specified by the `inputTopic` command-line parameter. Then, use the provided `DoFn`, `JsonToCommonLog`, to convert each JSON string into a `CommonLog` instance. Collect the results from this transform into a `PCollection` of `CommonLog` instances.

## Task 2. Window the data

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/3_Batch_Analytics/solution/src/main/java/com/mypackage/pipeline/BatchMinuteTrafficPipeline.java) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/5_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java) if you get stuck.

### Window into one-minute windows

1. Implement a fixed-time window with a one-minute duration as follows:

PCollection<String> pColl= ...;
PCollection<String> windowedPCollection = pColl.apply(
Window.<String>into(FixedWindows.of(Duration.standardSeconds(60))));

2. To complete this task, add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `windowDuration` seconds long, with `windowDuration` as another command-line parameter.

## Task 3. Aggregate the data

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `ad31ebaafb4669d7` | Provenance: `extracted_page`

In the previous lab, you used the [Count](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/Count.html#globally--) transform to count the number of events per window. Do the same here.

### Count events per window

1. To count the number of events within a non-global window, you can write code like the following:

PCollection<Long> counts = pColl.apply("CountPerWindow",
Combine.globally(Count.<MyClass>combineFn()).withoutDefaults());

2. As before, you would need to convert back from the `<Long>` value to a `<Row>` value and extract the timestamp as follows:

@ProcessElement
public void processElement(@Element T l, OutputReceiver<T> r, IntervalWindow window) {
Instant i = Instant.ofEpochMilli(window.end().getMillis());
Row row = Row.withSchema(appSchema)
.addValues(.......)
.build()
...
r.output(...);
}

3. Remember to indicate the schema for serialization purposes as such:

apply().setRowSchema(appSchema)

4. To complete this task, pass the windowed `PCollection` as input to a transform that counts the number of events per window.
5. Add an additional transform to convert the results back to a PCollection of `Row`s with the schema `pageviewsSchema` that has been provided for you.

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `07d8e784251fd955` | Provenance: `extracted_page`

This task makes use of code that has been provided.

To complete this task:

1. Create a new command-line parameter called `aggregateTableName` for the table intended to house aggregated data.
2. Add a transform, as before, that writes to BigQuery and uses `.useBeamSchema()`.

**Note:** When in a streaming context, `BigQueryIO.write()` does not support `WriteDisposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

#### BigQuery insertion method

`BigQueryIO.Write` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing).

In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via `.withMethod()`, and also set the frequency with `.withTriggeringFrequency(org.joda.time.Duration)`.

Refer to the [BigQueryIO.Write.Method documentation](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/gcp/bigquery/BigQueryIO.Write.Method.html) to learn more.

rowsPCollection.apply("WriteToBQ",
BigQueryIO.<Row>write().to(myTableName).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_APPEND)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

### Write raw data to BigQuery

To complete this task:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `1b8291b2f6340f45` | Provenance: `extracted_page`

1. Find the command-line parameter for the name of the table intended to house the raw data.
2. Examine the pipeline branch that has been authored for you already. It is capturing processing time in addition to the event time.

## Task 5. Run your pipeline

1. To run your pipeline, construct a command resembling the example below:

**Note:** It may need to be modified to reflect the names of any command-line options that you have included.

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--workerMachineType=e2-standard-2 \
--workerDiskType=compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--aggregateTableName=${AGGREGATE\_TABLE\_NAME} \
--rawTableName=${RAW\_TABLE\_NAME}"

2. Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `94b8098389f5cd4f` | Provenance: `extracted_page`

**Note:** There is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate, then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the logs.minute\_traffic table with something like the following query:

SELECT minute, pageviews
FROM `logs.windowed\_traffic`
ORDER BY minute ASC

You should see that the number of pageviews hovered around 100 views a minute.

Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

2. Now, enter the following query:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `0b7b3f6dce0a8793` | Provenance: `extracted_page`

SELECT
UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(processing\_timestamp) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(event\_timestamp) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(event\_timestamp)) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Data Studio, a lightweight data visualization and BI engine.

3. To enable Data Studio:

- Visit [Data Studio](https://datastudio.google.com).
- Click **Create** in the upper left.
- Click **Report**.
- In the Account Setup screen, enter **Country** and **Company** name.
- Accept the Data Studio Terms of Service and click **Continue**.
- Select **No** for receiving **Tips and recommendations, Product announcements** and **Market research**.
- Click **Continue**.
- Return to the BigQuery UI.

4. In the BigQuery UI, click on the **Open in** button and choose **Data Studio**.

This will open a new window.

5. Select the existing bar chart. In the right-hand panel, change the chart type to **scatter chart**.
6. In the **Setup** column of the panel on the right-hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `64801d27227a9ef2` | Provenance: `extracted_page`

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Data Studio window.
2. Then, to turn on lag, return to the window containing IDE Terminal.
3. Next, stop the running script using `CTRL+C` in the Terminal.
4. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Data Studio view as before.

The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

## End your lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607622
ID: `8eef95487e36415c` | Provenance: `extracted_page`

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

Previous

Next

## 15. Serverless Data Processing with Dataflow - Using Dataflow for Streaming Analytics (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607623

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `9c5ab9f9c79baa6d` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607623

#### Checkpoints

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

Setup the data environment

Check my progress

/ 20

Run your pipeline

Check my progress

/ 10

Generate lag-less streaming input

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you take many of the concepts introduced in a batch context and apply them in a streaming context to create a pipeline similar to batch\_minute\_traffic\_pipeline, but which operates in real time. The finished pipeline will first read JSON messages from Pub/Sub and parse those messages before branching. One branch writes some raw data to BigQuery and takes note of event and processing time. The other branch windows and aggregates the data and then writes the results to BigQuery.

### Objectives

- Read data from a streaming source.
- Write data to a streaming sink.
- Window data in a streaming context.
- Experimentally verify the effects of lag.

You will build the following pipeline:

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `4849dd5193be9184` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `2d1d734c53f80b15` | Provenance: `extracted_page`

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `67b11ee9e49f4779` | Provenance: `extracted_page`

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

### Open the appropriate lab

- In your terminal, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 5\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Setting up dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. Execute the following to install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `bfc4975dbca8677b` | Provenance: `extracted_page`

3. Finally, grant the `dataflow.worker` role to the Compute Engine default service account:

PROJECT\_ID=$(gcloud config get-value project)
export PROJECT\_NUMBER=$(gcloud projects list --filter="$PROJECT\_ID" --format="value(PROJECT\_NUMBER)")
export serviceAccount=""$PROJECT\_NUMBER"-compute@developer.gserviceaccount.com"

4. In the Cloud Console, navigate to **IAM & ADMIN > IAM**, click on **Edit principal** icon for `Compute Engine default service account`.
5. Add **Dataflow Worker** as another role and click **Save**.

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Set up the data environment

## Task 1. Reading from a streaming source

In the previous labs, you used [`beam.io.ReadFromText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.ReadFromText) to read from Google Cloud Storage. In this lab, instead of Google Cloud Storage, you use Pub/Sub. Pub/Sub is a fully managed real-time messaging service that allows publishers to send messages to a "topic," to which subscribers can subscribe via a "subscription."

The pipeline you create subscribes to a topic called `my_topic` that you just created via `create_streaming_sinks.sh` script. In a production situation, this topic will often be created by the publishing team. You can view it in the [Pub/Sub portion of the console](https://console.cloud.google.com/cloudpubsub/topic/list).

1. In the file explorer, navigate to `training-data-analyst/quest/dataflow_python/5_Streaming_Analytics/lab/` and open the `streaming_minute_traffic_pipeline.py` file.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `063658e857cc4ab5` | Provenance: `extracted_page`

- To read from Pub/Sub using Apache Beam’s IO connectors, add a transform to the pipeline which uses the [`beam.io.ReadFromPubSub()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.pubsub.html?highlight=pubsub#apache_beam.io.gcp.pubsub.ReadFromPubSub) class. This class has attributes for specifying the source topic as well as the `timestamp_attribute`. By default, this attribute is set to the message publishing time.

**Note:** 
Publication time is the time when the Pub/Sub service first receives the message. In systems where there may be a delay between the actual event time and publish time (i.e., late data) and you would like to take this into account, the client code publishing the message needs to set a 'timestamp' metadata attribute on the message and provide the actual event timestamp, since Pub/Sub will not natively know how to extract the event timestamp embedded in the payload. You can see the [client code generating the messages you'll use here](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/efc7ed26b88d54bc1d8c0c0376ed01558d1f3b59/quests/dataflow/streaming_event_generator.py#L112).

To complete this task:

- Add a transform that reads from the Pub/Sub topic specified by the `input_topic` command-line parameter.
- Then, use the provided function, `parse_json` with `beam.Map` to convert each JSON string into a `CommonLog` instance.
- Collect the results from this transform into a `PCollection` of `CommonLog` instances using `with_output_types()`.

2. In the first `#TODO`, add the following code:

beam.io.ReadFromPubSub(input\_topic)

## Task 2. Window the data

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `fcd2a2c4d10129d1` | Provenance: `extracted_page`

In the [previous non-SQL lab](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py), you implemented fixed-time windowing in order to group events by event time into mutually-exclusive windows of fixed size. Do the same thing here with the streaming inputs. Feel free to reference the [previous lab's code](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/3_Batch_Analytics/solution/batch_minute_traffic_pipeline.py) or the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/5_Streaming_Analytics/solution/streaming_minute_traffic_pipeline.py) if you get stuck.

### Window into one-minute windows

To complete this task:

1. Add a transform to your pipeline that accepts the `PCollection` of `CommonLog` data and windows elements into windows of `window_duration` seconds long, with `window_duration` as another command-line parameter.
2. Use the following code to add a transform to your pipeline that windows elements into one-minute windows:

"WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(60))

## Task 3. Aggregate the data

In the previous lab, you used the [`CountCombineFn()`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.combiners.html#apache_beam.transforms.combiners.Count) combiner to count the number of events per window. Do the same here.

### Count events per window

To complete this task:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `990f7e8238f086d4` | Provenance: `extracted_page`

1. Pass the windowed `PCollection` as input to a transform that counts the number of events per window.
2. After this, use the provided `DoFn`, `GetTimestampFn`, with `beam.ParDo` to include the window start timestamp.
3. Use the following code to add a transform to your pipeline that counts the number of events per window:

"CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

## Task 4. Write to BigQuery

This pipeline writes to BigQuery in two separate branches. The first branch writes the aggregated data to BigQuery. The second branch, which has already been authored for you, writes out some metadata regarding each raw event, including the event timestamp and the actual processing timestamp. Both write directly to BigQuery via streaming inserts.

### Write aggregated data to BigQuery

Writing to BigQuery has been covered extensively in previous labs, so the basic mechanics will not be covered in depth here.

To complete this task:

- Create a new command-line parameter called `agg_table_name` for the table intended to house aggregated data.
- Add a transfrom as before that writes to BigQuery.

**Note:** 
When in a streaming context, `beam.io.WriteToBigQuery()` does not support `write_disposition` of `WRITE_TRUNCATE` in which the table is dropped and recreated. In this example, use `WRITE_APPEND`.

### BigQuery insertion method

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `0cd94479bd128511` | Provenance: `extracted_page`

`beam.io.WriteToBigQuery` will default to either [streaming inserts](https://cloud.google.com/bigquery/streaming-data-into-bigquery) for unbounded PCollections or [batch file load jobs](https://cloud.google.com/bigquery/docs/loading-data-cloud-storage) for bounded PCollections. Streaming inserts can be particularly useful when you want data to show up in aggregations immediately, but does incur [extra charges](https://cloud.google.com/bigquery/pricing#streaming_pricing). In streaming use cases where you are OK with periodic batch uploads on the order of every couple minutes, you can specify this behavior via the `method` keyword argument, and also set the frequency with the `triggering_frequency` keyword argument. Learn more from the [Write data to BigQuery section of the apache\_beam.io.gcp.bigquery module documentation](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.gcp.bigquery.html#apache_beam.io.gcp.bigquery.WriteToBigQuery).

- Use the following code to add a transform to your pipeline that writes aggregated data to the BigQuery table.

'WriteAggToBQ' >> beam.io.WriteToBigQuery(
agg\_table\_name,
schema=agg\_table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_APPEND
)

## Task 5. Run your pipeline

- Return to the terminal and execute the following code to run your pipeline:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `dff26b8dd8be6884` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION='{{{project\_0.default\_region|Region}}}'
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export AGGREGATE\_TABLE\_NAME=${PROJECT\_ID}:logs.windowed\_traffic
export RAW\_TABLE\_NAME=${PROJECT\_ID}:logs.raw
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--agg\_table\_name=${AGGREGATE\_TABLE\_NAME} \
--raw\_table\_name=${RAW\_TABLE\_NAME}
**Note:** If you get a Dataflow pipeline failed error saying that it is unable to open the `pipeline.py` file, run the pipeline again and it should run with no issues.

Ensure in the [Dataflow UI](https://console.cloud.google.com/dataflow/jobs) that it executes successfully without errors. Note that there is no data yet being created and ingested by the pipeline, so it will be running but not processing anything. You will introduce data in the next step.

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 6. Generate lag-less streaming input

Because this is a streaming pipeline, it subscribes to the streaming source and will await input; there is none currently. In this section, you generate data with no lag. Actual data will almost invariably contain lag. However, it is instructive to understand lag-less streaming inputs.

The code for this quest includes a script for publishing JSON events using Pub/Sub.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `838863dba8c9e3ac` | Provenance: `extracted_page`

- To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

bash generate\_streaming\_events.sh

Click *Check my progress* to verify the objective.
Generate lag-less streaming input

### Examine the results

1. Wait a couple minutes for the data to start to populate. Then navigate to [BigQuery](http://console.cloud.google.com/bigquery) and query the `logs.minute_traffic` table with the following query:

SELECT timestamp, page\_views
FROM `logs.windowed\_traffic`
ORDER BY timestamp ASC

You should see that the number of pageviews hovered around 100 views a minute.

2. Alternatively, you can use the BigQuery command-line tool as a quick way to confirm results are being written:

bq head logs.raw
bq head logs.windowed\_traffic

3. Now, enter the following query:

SELECT
UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS event\_millis,
UNIX\_MILLIS(TIMESTAMP(processing\_timestamp)) - min\_millis.min\_event\_millis AS processing\_millis,
user\_id,
-- added as unique label so we see all the points
CAST(UNIX\_MILLIS(TIMESTAMP(event\_timestamp)) - min\_millis.min\_event\_millis AS STRING) AS label
FROM
`logs.raw`
CROSS JOIN (
SELECT
MIN(UNIX\_MILLIS(TIMESTAMP(event\_timestamp))) AS min\_event\_millis
FROM
`logs.raw`) min\_millis
WHERE
event\_timestamp IS NOT NULL
ORDER BY
event\_millis ASC

This query illustrates the gap between event time and processing time. However, it can be hard to see the big picture by looking at just the raw tabular data. We will use Looker Studio, a lightweight data visualization and BI engine.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `1c3f8f46805005c6` | Provenance: `extracted_page`

4. To enable Looker Studio:

- Visit [Looker Studio](https://lookerstudio.google.com/).
- Click **Create** in the upper left.
- Click **Report**.
- Select **Country** name and enter a **Company** name. Check the checkbox to acknowledge you have read and agree to the Looker Studio Additional Terms, then click **Continue**.
- Select "No" to all options, then click **Continue**.
- Return to the BigQuery UI.

5. In the BigQuery UI, click on the **Open in** dropdown and choose **Looker Studio**.

This will open a new window.

6. Click **Get Started**.

Notice that default visualizations are created for the data.

7. To remove the default visualizations, right-click on each, and select **Delete**.
8. Click **Add a chart** on the top menu bar.
9. Select the **Scatter chart** type.
10. In the **Data** column of the panel on the right hand side, set the following values:

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

The chart will transform to be a scatterplot, where all points are on the diagonal. This is because in the streaming data currently being generated, events are processed immediately after they were generated — there was no lag. If you started the data generation script quickly, i.e. before the Dataflow job was fully up and running, you may see a hockey stick, as there were messages queuing in Pub/Sub that were all processed more or less at once.

But in the real world, lag is something that pipelines need to cope with.

## Task 7. Introduce lag to streaming input

The streaming event script is capable of generating events with simulated lag.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `02a35debfa1ecf0d` | Provenance: `extracted_page`

This represents scenarios where there is a time delay between when the events are generated and published to Pub/Sub, for example when a mobile client goes into offline mode if a user has no service, but events are collected on the device and all published at once when the device is back online.

### Generate streaming input with lag

1. First, close the Looker Studio window.
2. Then, to turn on lag, return to the terminal and stop the running script using `CTRL+C`.
3. Then, run the following:

bash generate\_streaming\_events.sh true

### Examine the results

- Return to the BigQuery UI, rerun the query, and then recreate the Looker Studio view as before. The new data that arrive, which should appear on the right side of the chart, should no longer be perfect; instead, some will appear above the diagonal, indicating that they were processed after the events transpired.

Chart Type: Scatter

- Dimension: label
- Metric X: event\_millis
- Metric Y: processing\_millis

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607623
ID: `c8e9d4ab2a831eed` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 16. Quiz 2 - Windows, Watermarks Triggers (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607624

### [page] Quiz 2 - Windows, Watermarks Triggers
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607624
ID: `0462324a5ed98ab0` | Provenance: `extracted_page`

# Quiz 2 - Windows, Watermarks Triggers

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607624

# Quiz 2 - Windows, Watermarks Triggers

4 questions

20 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607624/start)

Previous

Next

## 17. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607625

### [page] Windows, Watermarks, and Triggers - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607625
ID: `9593b76527a27a45` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607625

Download document

Previous

Next

### [recovered_document] document: 607625
Source: https://www.skills.google/paths/16/course_templates/229/documents/607625
ID: `c86e570cbda74af0` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Readings
○
Streaming 101: The world beyond batch
○
Streaming 102: The world beyond batch
○
Video: What is a Watermark
●
Reference
○
Streaming pipelines
○
Beam Programming Guide: Windows
○
Beam Programming Guide: Triggers

## 18. Sources & Sinks (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607626, https://www.youtube.com/watch?v=R45FQrb2I24

### [page] Sources and Sinks - Sources & Sinks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607626
ID: `f7ae71c1de7ad6af` | Provenance: `extracted_page`

# Sources and Sinks - Sources & Sinks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607626

Previous

Mark as completed
Next

### [video_transcript] Video R45FQrb2I24
Source: https://www.youtube.com/watch?v=R45FQrb2I24
Time: 0.32-125.89s | https://www.youtube.com/watch?v=R45FQrb2I24&t=0s
ID: `d0ccff3c118dfe76` | Provenance: `whisper_hq`

Welcome to the Sources and Syncs for Dataflow module. My name is Wei Xia, and I'm a Customer Engineer for Google Cloud. In this module, you will learn about what makes Sources and Syncs in Dataflow. The module will go over some examples of Text I.O., File I.O., BigQuery I.O., PubSub I.O., Kafka I.O., Bigtable I.O., Avro I.O., and Splittable Do functions. The module will also point out some useful features associated with each I.O. In this video, we talk about sources and sinks. In a data pipeline, there's generally an input and an output. In Beam, these are called sources and sinks. A source is when you read input data into a Beam pipeline. Sources generally appear at the beginning of a pipeline, but that doesn't necessarily need to be the case, as you will see later in this module. A sink is where you would write output data from your Beam pipeline. A sink is a P-transform that performs a write to the specified destination. A P-transform is an operation that takes an input and provides an output. A common output for a sink is P-done, which signals that the branch of the pipe is done. A bounded output is a source that reads a finite amount of input. This is commonly associated with batch processing. A bounded source will be responsible for splitting up the work of reading an input into bundles. Bundles are groupings of elements in the pipeline for a unit of work. The bounded source will also provide estimates to the service and the number of bytes to be processed. Because the input is finite, there is a known start and a known end. If the bundles can be broken down into smaller chunks, Dataflow will dynamically rebalance work to achieve better performance. An unbounded source is a source that reads from an unbounded amount of input.

### [video_transcript] Video R45FQrb2I24
Source: https://www.youtube.com/watch?v=R45FQrb2I24
Time: 125.89-218.31s | https://www.youtube.com/watch?v=R45FQrb2I24&t=125s
ID: `a0866d91e8e84ed7` | Provenance: `whisper_hq`

An unbounded source is commonly associated with streaming. Checkpoints allow for the ability to bookmark where the data has been read in the source, which means that the data that has been processed in the stream doesn't need to be reread. Watermarks from sources can provide the point in time estimates for pieces of data. Finally, some unbounded sources, for example PubSubIO, have the ability to pass a record ID to allow deduplication of messages. Dataflow will keep track of the message IDs for 10 minutes and automatically discard the record if duplicated. Syncs are often p transformations that write data to an end system. You can check the code out for various syncs to see this. In general, syncs will emit a pdone value to signify the completion of the transform. There are some, such as BigtableIO, that will also allow you to continue processing data after the success, as you will see later. If you have a need for continued processing, you can also write your own P transformation sync to write out the data and have an output. Apache Beam is open source, so there are many developments contributed by the community and by Google. There are various open source IOs, and the list continues to grow. For an updated list of various IO connectors, refer to the official Apache Beam documentation page.

## 19. TextIO & FileIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607627, https://www.youtube.com/watch?v=MYjMPHRrzts

### [page] Sources and Sinks - TextIO & FileIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607627
ID: `4b97d4b001a19dda` | Provenance: `extracted_page`

# Sources and Sinks - TextIO & FileIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607627

Previous

Mark as completed
Next

### [video_transcript] Video MYjMPHRrzts
Source: https://www.youtube.com/watch?v=MYjMPHRrzts
Time: 0.32-134.35s | https://www.youtube.com/watch?v=MYjMPHRrzts&t=0s
ID: `4e82e482b3b8fd0c` | Provenance: `whisper_hq`

TextIO and FileIO are useful sources and syncs when you need to work with text or files respectively. Let's dive into an example in Java for TextIO. This is a simple read using TextIO. There are various different read methods available for TextIO. Now let's take a look at a couple of Python examples. In the first example, you provide a file name as the first step, and pass that into the second step, which uses the file name to read from a file. This is an example where the second step is also a source, and not necessarily the first step. For the second example, you're reading from a file by passing in the file name. Use the method that best suits your needs. Here is an example of file I.O. in Java using a file match pattern. The match keyword and the argument file pattern will allow you to search for a pattern as seen here. You are able to use the file name and other metadata as part of the read. In the Python example shown here, you are mapping the file to the variable x, and using the object to access the contents and the metadata. All pattern matching is useful when you need to grab a range of files. Beam File I.O. is also able to continuously monitor a location for a particular pattern. This Java example will monitor the location every 30 seconds for an hour to see if new files match the pattern provided. This pattern is useful for times when you have files flowing in but have a sliding in the window in which they will arrive. Here's another example. But rather than providing the file names, you read off a message queue, such as PubSub, using PubSub I.O. Certain systems, like Google Cloud Storage, have the native ability to trigger a message to PubSub on metadata changes. The message is then parsed to return the file name for the subsequent step that can now

### [video_transcript] Video MYjMPHRrzts
Source: https://www.youtube.com/watch?v=MYjMPHRrzts
Time: 134.35-231.66s | https://www.youtube.com/watch?v=MYjMPHRrzts&t=134s
ID: `2d0b4fce21853200` | Provenance: `whisper_hq`

target a file for a read. This method lets you read a stream of files. Contextual I.O. provides many mechanisms to enhance the behavior of text reading. Historically, when more complicated text I.O.'s reads are required, you are relegated to using File I.O. Contextual I.O. lets you use Text I.O. for those use cases. For example, you are able to return things such as ordinal position or read multi-line CSV records. this is an example of a sync written in java using text.io to write your output to a file you can write to many different file systems and object stores here is another example of a simple write using text.io this time in python dynamic destinations allow you to determine the sync destination at runtime you can invoke this with the write dynamic function in java this example allows you to use the transaction type to determine the file name in this python example you take the dynamic destinations a step further by writing to different sinks depending on the characteristics of the data in this example the record type determines the destination file type dynamic destinations are useful when you are unsure of the specific destination at runtime. In these examples, you can expand the range of your destinations without altering the code.

## 20. BigQueryIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607628, https://www.youtube.com/watch?v=nZUf0slvqjs

### [page] Sources and Sinks - BigQueryIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607628
ID: `460847e590b8c776` | Provenance: `extracted_page`

# Sources and Sinks - BigQueryIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607628

Previous

Mark as completed
Next

### [video_transcript] Video nZUf0slvqjs
Source: https://www.youtube.com/watch?v=nZUf0slvqjs
Time: 0.27-129.35s | https://www.youtube.com/watch?v=nZUf0slvqjs&t=0s
ID: `b1493aa32632d703` | Provenance: `whisper_hq`

BigQuery I.O. is a useful connector for BigQuery, a scalable and serverless data warehouse. In this example, you read from BigQuery and use the standard SQL statement to retrieve results from BigQuery. When using standard SQL, Dataflow will submit the query to BigQuery and first retrieve metadata. BigQuery will then export the results to a temporary staging location in cloud storage, And then Dataflow will read the contents from there, prioritizing throughput. Once in cloud storage, you can then map the results to be used in the data pipeline. The BigQuery storage API is built to facilitate consumption from distributed processing frameworks, such as Beam. This storage API allows you to achieve very high throughput when reading from BigQuery. invoke the storage api read method use the direct read method in this example you are using the column projection feature with selected fields to reduce the number of columns accessed by BigQuery there is also a simple predicate filter that you can pass through for flow filtering by invoking the with bro restriction clause you can write to BigQuery with BigQuery io There are multiple ways to specify schema, but using the built-in schema functionality is a quick and efficient way to specify it. You will be exploring schemas in more depth later on in this course. In this Java example, you are utilizing dynamic destinations to route your writes to various tables in BigQuery. Dynamic destinations allow you to write to multiple destinations, in this case tables, with varying schemas as well. BigQuery I.O. can write to BigQuery with streams or batches. Your streaming job can write to BigQuery in batches by windowing your data and using the file loads method. By default, your streaming job will default to the streaming write method.

### [video_transcript] Video nZUf0slvqjs
Source: https://www.youtube.com/watch?v=nZUf0slvqjs
Time: 129.35-138.75s | https://www.youtube.com/watch?v=nZUf0slvqjs&t=129s
ID: `be1f1907d16061f4` | Provenance: `whisper_hq`

Here is a Python example of a BigQuery dynamic destination write. You can define the function to return the destination you would like the data routed to.

## 21. PubsubIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607629, https://www.youtube.com/watch?v=E2LtcrrtDpM

### [page] Sources and Sinks - PubsubIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607629
ID: `9fe4fb2bb5784aca` | Provenance: `extracted_page`

# Sources and Sinks - PubsubIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607629

Previous

Mark as completed
Next

### [video_transcript] Video E2LtcrrtDpM
Source: https://www.youtube.com/watch?v=E2LtcrrtDpM
Time: 0.32-108.86s | https://www.youtube.com/watch?v=E2LtcrrtDpM&t=0s
ID: `611cee1765b5b8a3` | Provenance: `whisper_hq`

PubSub is Google's highly scalable and robust messaging service. Dataflow and PubSub often go hand in hand, and you can connect them using PubSub.io. In this Java example, you are reading from a PubSub topic using PubSub.io. This read method automatically creates a subscription when the Dataflow job is deployed, and is destroyed upon termination of the job. job. If you would like to have a subscription remain upon termination of the job, create a subscription and use the from subscription method. Dataflow PubSub IO automatically acknowledges the messages when the data is durably persisted in Dataflow, in other words when it is materialized in the service. By default, PubSub's message timestamp is used for windowing features. It is possible to reassign that value to take advantage of other timestamps. One example would be if you had a reported timestamp from the source versus the published timestamp in the message, you could use the reported timestamp to compute your windows and other calculations. A common scenario in any data pipeline is the ability to capture failures. You want to be able to capture these failures so that you can act upon them. One method is to use a dead letter queue. A dead letter queue is a queue where you divert messages that meet one or more criteria. This could be a failure or a piece of data that you may need to do a second look at. Here is an example of reading from a Kafka system and publishing it to PubSub. There are two scenarios, and you can see the failed messages are divided to a second topic.

## 22. KafkaIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607630, https://www.youtube.com/watch?v=01s5I3LyGDg

### [page] Sources and Sinks - KafkaIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607630
ID: `722555ed5d71df06` | Provenance: `extracted_page`

# Sources and Sinks - KafkaIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607630

Previous

Mark as completed
Next

### [video_transcript] Video 01s5I3LyGDg
Source: https://www.youtube.com/watch?v=01s5I3LyGDg
Time: 0.16-62.68s | https://www.youtube.com/watch?v=01s5I3LyGDg&t=0s
ID: `de6d9e472f82b133` | Provenance: `whisper_hq`

Kafka.io is an unbounded source and is generally used for streaming. You are able to use checkpoints with Kafka to bookmark your read so you can resume where you left off. Kafka topics are where streams of records are stored. You can choose which topics to subscribe to with Kafka.io by submitting the parameter with topics and a list of topics of interest. Alternatively, you can use with topic to submit a read for a single topic. Kafka.io is built in Java, but Beam has a concept of cross-language transforms. Python's Kafka.io module uses the cross-language transform to enable Kafka.io on Python. The cross-language transformation enables transforms like sources and syncs across multiple software development kits or SDKs. You can see in this example that the call uses a Python function from a library that implements the external calls.

## 23. BigtableIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607631, https://www.youtube.com/watch?v=O-kIWT4Hzro

### [page] Sources and Sinks - BigtableIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607631
ID: `f4dbfeb5e5510e75` | Provenance: `extracted_page`

# Sources and Sinks - BigtableIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607631

Previous

Mark as completed
Next

### [video_transcript] Video O-kIWT4Hzro
Source: https://www.youtube.com/watch?v=O-kIWT4Hzro
Time: 0.08-63.26s | https://www.youtube.com/watch?v=O-kIWT4Hzro&t=0s
ID: `f223ea6fe7b2cfc7` | Provenance: `whisper_hq`

Bigtable is a scalable NoSQL database serviced by Google. Both Bigtable and Dataflow are designed for high throughput and scalability. Bigtable.io serves as the module that will communicate between Bigtable and Dataflow. You are able to include a row filter when reading from Bigtable. This allows you to filter out rows based on criteria. You can invoke this with the row filter clause and pass in the filter criteria. Another important aspect of NoSQL databases is the ability to use the index. WithKeyRange will allow you to enable a prefix scan on the index to quickly arrive at the desired prefix. There are times where you will want to continue on a pipeline after a sync write has completed. Bigtable.io has this ability by triggering the waitOn function in Beam by sending a signal to the wait function. This enables you to continue with an additional transformation after upright has completed

## 24. AvroIO (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607632, https://www.youtube.com/watch?v=VVPFdkcsyL4

### [page] Sources and Sinks - AvroIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607632
ID: `8bbe50a6593b6204` | Provenance: `extracted_page`

# Sources and Sinks - AvroIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607632

Previous

Mark as completed
Next

### [video_transcript] Video VVPFdkcsyL4
Source: https://www.youtube.com/watch?v=VVPFdkcsyL4
Time: 0.16-29.84s | https://www.youtube.com/watch?v=VVPFdkcsyL4&t=0s
ID: `4d5f4eaa96bf7af2` | Provenance: `whisper_hq`

Avro is a file format that is self-describing. It's a very popular format for big data. Avro.io allows you to read and write to that file type. Avro files provide the schema and the data so the files can be self-describing. You can use the built-in functions from Avro.io to retrieve the schema into your Beam pipeline. You can also use wildcards to read multiple files as seen in this Python example.

## 25. Splittable DoFn (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607633, https://www.youtube.com/watch?v=mrIXRzqDSJg

### [page] Sources and Sinks - Splittable DoFn | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607633
ID: `8fc1730f576a0b30` | Provenance: `extracted_page`

# Sources and Sinks - Splittable DoFn | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607633

Previous

Mark as completed
Next

### [video_transcript] Video mrIXRzqDSJg
Source: https://www.youtube.com/watch?v=mrIXRzqDSJg
Time: 0.18-106.42s | https://www.youtube.com/watch?v=mrIXRzqDSJg&t=0s
ID: `d9b97b420643c4c7` | Provenance: `whisper_hq`

Splittable do functions, or doFunds, enhance the sources and generic do function capabilities. Sources, going forward, will be able to utilize splittable do functions for both streaming and batch. This brings Beam's unified batch and streaming programming model closer to fruition. Splittable do functions are a generalization of a do function that gives it core capabilities of a source, splitability, and the ability to report back the metrics that you learned about earlier in this module, such as progress. Progress and other metrics then allow you to know how far along a bundle is and how far it has to go. This enables the ability for the work to be split into multiple bundles. The splittable do functions also keep the syntax, flexibility, modularity, and ease of coding from the do function syntax. When you read a file, the splittable do function allows you to set the restrictions, such as a sequence of blocks, on where the files are read to. Splittable do functions allow you to build custom sources with ease. The function is a do function with additional parameters, such as restriction tracker, as shown in this Java example. You need to define an initial restriction that will create a restriction describing complete unit of work. This is shown with the function defInitialRestriction in this Python example. One way to accelerate your development of a dataflow pipeline is to refer to the open source code as a basis for your code. There are many examples in Python and in Java in the links provided. Thanks for listening!

## 26. Quiz 3 - Sources & Sinks (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607634

### [page] Quiz 3 - Sources & Sinks
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607634
ID: `34dfa5161e0da38a` | Provenance: `extracted_page`

# Quiz 3 - Sources & Sinks

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607634

# Quiz 3 - Sources & Sinks

2 questions

10 minutes

50% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607634/start)

Previous

Next

## 27. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607635

### [page] Sources and Sinks - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607635
ID: `ae9bcc68d7572a01` | Provenance: `extracted_page`

# Sources and Sinks - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607635

Download document

Previous

Next

### [recovered_document] document: 607635
Source: https://www.skills.google/paths/16/course_templates/229/documents/607635
ID: `84cf7a8ee1abd268` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the topics covered in this module.
●
Reference
○
Beam Programming Guide: Pipeline I/O
○
Beam I/O Connectors
○
Developing Custom I/O
●
Templates
○
Python Beam examples
○
Java Data ow templates

## 28. Beam schemas (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607636, https://www.youtube.com/watch?v=pdvO6pn6_y4

### [page] Schemas - Beam schemas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607636
ID: `d2d3ca7842f623b3` | Provenance: `extracted_page`

# Schemas - Beam schemas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607636

Previous

Mark as completed
Next

### [video_transcript] Video pdvO6pn6_y4
Source: https://www.youtube.com/watch?v=pdvO6pn6_y4
Time: 0.02-136.12s | https://www.youtube.com/watch?v=pdvO6pn6_y4&t=0s
ID: `531e4ec2539213ab` | Provenance: `whisper_hq`

Hi there, my name is David Sabatatinter and I work as outbound product manager for data analytics at Google Cloud. In this module, I'm going to introduce BIM schemas and also provide some code examples. This module about schemas is part of the Dataflow Developing Pipelines course. Let's start introducing schemas before we look at some examples. A P collection must consist of elements of the same type. For example, it could consist of many JSON objects. or of other available object types like byte-string, also known as plaintext, afro, or protocol-buffer. To BIM, these collections of types are blobs that are passed between transforms. However, to support distributed processing, BIM needs to be able to encode each individual element, for example, as a byte-string, so elements can be read and passed around to distributed workers. Common beam sources can produce JSON, afro, protobuf, or database raw objects. All of these types have well-defined structures, structures that can often be determined by examining the type. Even within an SDK pipeline, simple Java POJOs, or equivalent structures in other languages, are often used as intermediate types. These also have a clear structure that you can infer by applying a custom coder and inspecting the class. As we have seen in our previous slide, the types of records being processed typically have an obvious structure. By understanding the structure of a pipeline's records, we can provide much more concise APIs for data processing. And actually, database folks have known this since the 70s using schemas. Schemas to the rescue. Most structured records share some common characteristics, which can be represented as schemas. They can be subdivided into separate name fields and values. Fields usually have string names, but sometimes,

### [video_transcript] Video pdvO6pn6_y4
Source: https://www.youtube.com/watch?v=pdvO6pn6_y4
Time: 136.12-216.74s | https://www.youtube.com/watch?v=pdvO6pn6_y4&t=136s
ID: `b8020eb07e3a6051` | Provenance: `whisper_hq`

as in the case of indexed tuples, have numerical indices instead. There is a finite list of primitive types that a field can have. These often match primitive types in most programming languages, int, long, string, and so on. Often, a field type can be marked as optional, sometimes referred to as nullable or required. Often, records have a nested structure. A nested structure occurs when a field itself has subfields, so the type of the field itself has a schema. These structure records have some commonly feature array or map type fields. Now, in order to take advantage of schemas, your P collection must have a schema attached to it. Often, the source itself will attach a schema to the P collection. For example, when using Avro.io to read Avro files, the source can automatically infer a Beam schema from the Avro schema and attach that to the Beam P collection. However, not all sources produce schemas. In addition, Beam pipelines often have intermediate stages and types, and those also can benefit from the expressiveness of schemas.

## 29. Code examples (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607637, https://www.youtube.com/watch?v=ktI9_9qybqw

### [page] Schemas - Code examples | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607637
ID: `2706ae055d976cbf` | Provenance: `extracted_page`

# Schemas - Code examples | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607637

Previous

Mark as completed
Next

### [video_transcript] Video ktI9_9qybqw
Source: https://www.youtube.com/watch?v=ktI9_9qybqw
Time: 0.34-95.76s | https://www.youtube.com/watch?v=ktI9_9qybqw&t=0s
ID: `f0a0acff3e9f47da` | Provenance: `whisper_hq`

Let's now show some code examples. Let's show with an example how to use these more concise APIs for typical data processing examples. We'll start by filtering purchases based on geolocation using longitude and latitude coordinates. Please note that these examples only cover the Java SDK. For Python, SQL and DataFrames APIs are used instead and will be introduced later in the course. Feel free to check out the public documentation on the Apache Beam website for guidance on using schemas in Python as well. We can see how concise the code for filtering is in both cases. This is possible thanks to features introduced in Java SDK 8 to filter streams with lambdas. It's easy to understand the logic we are trying to implement with and without using schemas. Now let's see a more verbose example to implement joins in the Java SDK. Let's talk about joining datasets using this example. We're going to join transactions with purchases from an online system. It's important to point out that one transaction always has one or more purchases, so we can use an inner join. We want to calculate the total purchases per transaction, grouped by user ID. We can see how expressive the solution is when using schemas compared with actual Java without schemas. Focusing on the business logic instead of having to embed steps to cast types, schemas made your code more readable and easy to manage.

## 30. Serverless Data Processing with Dataflow - Branching Pipelines (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607638

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `36f2a41294fe3222` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607638

#### Checkpoints

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab you:

- Implement a pipeline that has branches
- Filter data before writing
- Handle data as a `<Row>` object
- Add custom command line parameters to a pipeline

### Prerequisites

Basic familiarity with Java

In the previous lab, you created a basic extract-transform-load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure though. In this lab, you build a more sophisticated, non-sequential pipeline.

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery.

In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very-low-cost highly durable storage service, Coldline storage in Google Cloud Storage.

## Setup and requirements

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `ec0f8f36471b8d87` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `e6a6e5501377f83e` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `1e92e1cdcf7717e9` | Provenance: `extracted_page`

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Setting up your IDE

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

### Multiple transforms process the same PCollection

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `ef09720cd15a0e58` | Provenance: `extracted_page`

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.
One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections.

[PCollection1] = [Initial Input PCollection].apply([A Transform])
[PCollection2] = [Initial Input PCollection].apply([A Different Transform])

### Implementing a branching pipeline

If you get stuck in this or later sections, refer to [the solution](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- Create a new terminal in your IDE environment if you haven't already, and then copy and paste the following command:

# Change directory into the lab
cd 2\_Branching\_Pipelines/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Setup the data environment

1. Open up `MyPipeline.java` in your IDE, which can be found in `2_Branching_Pipelines/labs/src/main/java/com/mypackage/pipeline`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `34b10cb5923bb2fb` | Provenance: `extracted_page`

pipeline.apply("ReadFromGCS", TextIO.read().from(input))
.apply("ParseJson", ParDo.of(new JsonToCommonLog()))
.apply("WriteToBQ",
BigQueryIO.<CommonLog>write().to(output).useBeamSchema()
.withWriteDisposition(BigQueryIO.Write.WriteDisposition.WRITE\_TRUNCATE)
.withCreateDisposition(BigQueryIO.Write.CreateDisposition.CREATE\_IF\_NEEDED));

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [TextIO.write()](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/io/TextIO.Write.html) before each element is converted from Json to `<CommonLog>`.

If you get stuck in this or later sections, refer to the solution, which can be found in the [training-data-analyst file](https://github.com/GoogleCloudPlatform/training-data-analyst/tree/master/quests/dataflow/2_Branching_Pipelines/solution/src/main/java/com/mypackage/pipeline/MyPipeline.java)

### First, why schemas?

Schemas provide us a type-system for Beam records that is independent of any specific programming-language type. There might be multiple Java classes that all have the same schema (for example a Protocol-Buffer class or a POJO class), and Beam will allow us to seamlessly convert between these types. Schemas also provide a simple way to reason about types across different programming-language APIs.

A PCollection with a schema does not need to have a Coder specified, as Beam knows how to encode and decode Schema rows. Beam uses a special coder to encode schema types. Before the introduction of the Schema API, Beam would have to know how to encode all objects in the pipeline.

## Task 2. Filter data by field

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `fea2e6e578b10e0a` | Provenance: `extracted_page`

At the moment, the new pipeline doesn’t actually consume less resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data. The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data needs to be sent to BigQuery.

Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary.

While you could write a `DoFn` that transforms each object and only returns a subset of the fields, Apache Beam provides a rich variety of [relational transforms](https://beam.apache.org/documentation/programming-guide/#using-schemas) for `PCollection`s that have a schema. The fact that each record is composed of named fields allows for simple and readable aggregations that reference fields by name, similar to the aggregations in a SQL expression.

`Select` and `DropFields` are two of these transforms:

PCollection<MyClass> pCollection = ...;
pCollection.apply("SelectUserState", Select.fieldNames("state")));

PCollection<MyClass> pCollection = ...;
pCollection.apply("DropPII", DropFields.fields("ssn", "state"));

**Important:** Each of these examples will return `PCollection<Row>` instead of `PCollection<MyClass>`. The `Row` class can support any schema and can be considered a generic schematized object. Any `PCollection` with a schema can be cast as a `PCollection` of rows.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `6aac986b51eaa9c4` | Provenance: `extracted_page`

Both of the above transforms will not return a full `CommonLog` object, since fields are being removed, and the transform will thus revert to returning a `Row`. While you could create a new named schema or register an intermediate POJO schema, it's easier to just use `Row` for the time being.

- To complete this task, add the following imports and change the set of fields that are saved in BigQuery so that only those analysts intend to use are sent by adding one of these transforms to the pipeline.

import org.apache.beam.sdk.values.Row;
import org.apache.beam.sdk.schemas.transforms.Select;
import org.apache.beam.sdk.schemas.transforms.DropFields;

**Remember:** If you already have the BigQueryIO.`<CommonLog>`write() method chained, you will need to change it to `<Row>` because of the new type.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. The previous task demonstrated one method: using a Schema Transform. In this implementation, you filtered out parts of each element, resulting in a new `Row` object with a schema and a subset of the fields remaining. You can just as easily be used to filter out entire elements, as in the example below:

purchases.apply(Filter.<MyObject>create()
.whereFieldName(“costCents”, (Long c) -> c > 100 \* 20)
.whereFieldName(“shippingAddress.country”, (String c) -> c.equals(“de”));
**Note:** This Filter transform, org.apache.beam.sdk.schemas.transforms.Filter, is not to be confused with the older, non-schema Filter Function org.apache.beam.sdk.transforms.Filter

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `48faa760b7d49376` | Provenance: `extracted_page`

- To complete this task, first, add the below import statements to your code and then add a Filter transform to the pipeline. You may filter on whatever criteria you wish. You may need to add type hints to your lambda function, i.e. (Integer c) -> c > 100.

import org.apache.beam.sdk.schemas.transforms.Filter;

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* json file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

The pipeline currently uses a `PipelineOptionsFactory` to generate an instance of a custom class called Options, but this class doesn’t change anything from the `PipelineOptions` class, so it is effectively an instance of `PipelineOptions`:

public interface Options extends PipelineOptions {
}
public static void main(String[] args) {
Options options = PipelineOptionsFactory.fromArgs(args).withValidation().as(Options.class);
run(options);
}

The [PipelineOptions](https://beam.apache.org/releases/javadoc/2.12.0/org/apache/beam/sdk/options/PipelineOptions.html) class interprets command-line arguments that follow the format:

--<option>=<value>

However, it is a small set of predefined parameters; you can see the get- functions [here](https://beam.apache.org/releases/javadoc/2.12.0/index.html?org/apache/beam/runners/dataflow/options/DataflowPipelineOptions.html).

To add a custom parameter, do two things.

1. First, add a state variable to the Options class, as in the example below:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `cc04dcf7fa4fc19b` | Provenance: `extracted_page`

public interface Options extends PipelineOptions {
@Description("My custom command line argument.")
@Default.String("DEFAULT")
String getMyCustomOption();
void setMyCustomOption(String myCustomOption);
}

2. Second, register your interface with `PipelineOptionsFactory` inside the main() method and then pass the interface when creating the `PipelineOptions` object. When you register your interface with `PipelineOptionsFactory`, the --help can find your custom options interface and add it to the output of the --help command. `PipelineOptionsFactory` will also validate that your custom options are compatible with all other registered options.

The following example code shows how to register your custom options interface with `PipelineOptionsFactory`:

PipelineOptionsFactory.register(Options.class);
Options options = PipelineOptionsFactory.fromArgs(args)
.withValidation()
.as(Options.class);

3. To access a command-line parameter in code, simply call the parameter’s get function:

String myCustomOption = option.getMyCustomOption();

4. To complete this task, first add the following import statements and then add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name and update the pipeline code to access those parameters instead of constants.

import org.apache.beam.sdk.options.Default;
import org.apache.beam.sdk.options.Description;

## Task 5. Add NULLABLE fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then a resulting BigQuery table with a schema that reflects this.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `e758abc07455b14b` | Provenance: `extracted_page`

Javax notations can be added to your Class definition, which are then incorporated into the Apache Beam schema like this:

@DefaultSchema(JavaFieldSchema.class)
class MyClass {
int field1;
@javax.annotation.Nullable String field2;
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the class definition.

## Task 6. Run your pipeline from the command line

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.MyPipeline
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}"

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `05c2daa6901cf0c5` | Provenance: `extracted_page`

**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set RUNNER back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click *Check my progress* to verify the objective.
Run your pipeline from the command line

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607638
ID: `8b7313623934cc95` | Provenance: `extracted_page`

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 31. Serverless Data Processing with Dataflow - Branching Pipelines (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607639

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `30343087fb35acd6` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607639

#### Checkpoints

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

Create Agent Platform Notebooks instance and clone course repo

Check my progress

/ 15

Setup the data environment

Check my progress

/ 15

Run your pipeline from the command line

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Implement a pipeline that has branches.
- Filter data before writing.
- Add custom command-line parameters to a pipeline.

Prerequisites:

- Basic familiarity with Python.

In the previous lab, you created a basic Extract-Transform-Load sequential pipeline and used an equivalent Dataflow Template to ingest batch data storage on Google Cloud Storage. This pipeline consists of a sequence of transformations:

Many pipelines will not exhibit such simple structure, though. In this lab, you build a more sophisticated, non-sequential pipeline.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `f52dc2cec30e9db3` | Provenance: `extracted_page`

The use case here is to optimize resource consumption. Products vary with respect to how they consume resources. Additionally, not all data is used in the same way within a business; some data will be regularly queried, for example, within analytic workloads, and some data will only be used for recovery. In this lab, you optimize the pipeline from the first lab for resource consumption, by storing only data that analysts will use in BigQuery while archiving other data in a very low-cost, highly durable storage service: Coldline storage in Google Cloud Storage.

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

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `8a0ff4c5e6dc78cb` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `e27d9aa8d4999298` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Multiple transforms process the same PCollection

In this lab, you write a branching pipeline that writes data to both Google Cloud Storage and to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `6ce891d98d92468a` | Provenance: `extracted_page`

One way of writing a branching pipeline is to apply two *different* transforms to the same PCollection, resulting in two *different* PCollections:

[PCollection1] = [Initial Input PCollection] | [A Transform]
[PCollection2] = [Initial Input PCollection] | [A Different Transform]

## Implementing a branching pipeline

If you get stuck in this or later sections, the solution is available from the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

## Task 1. Add a branch to write to Cloud Storage

To complete this task, modify an existing pipeline by adding a branch that writes to Cloud Storage.

### Open the appropriate lab

- In the terminal in your IDE environment, and run the following commands:

# Change directory into the lab
cd 2\_Branching\_Pipelines/lab
export BASE\_DIR=$(pwd)

### Setting up virtual environment and dependencies

Before you can begin editing the actual pipeline code, you need to ensure that you have installed the necessary dependencies.

1. In the terminal in your IDE environment, run the commands below create a virtual environment for your work in this lab:

sudo apt-get update && sudo apt-get install -y python3-venv

python3 -m venv df-env

source df-env/bin/activate

2. Next, install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

3. Finally, ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `a5180f3a5c936fda` | Provenance: `extracted_page`

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../..
source create\_batch\_sinks.sh
# Generate event dataflow
source generate\_batch\_events.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

1. Open up `my_pipeline.py` in your IDE, which can be found in `training-data-analyst/quests/dataflow_python/2_Branching_Pipelines/labs/`.
2. Scroll down to the run() method, where the body of the pipeline is defined. It currently looks as follows:

(p
| 'ReadFromGCS' >> beam.io.ReadFromText(input)
| 'ParseJson' >> beam.Map(parse\_json)
| 'WriteToBQ' >> beam.io.WriteToBigQuery(
output,
schema=table\_schema,
create\_disposition=beam.io.BigQueryDisposition.CREATE\_IF\_NEEDED,
write\_disposition=beam.io.BigQueryDisposition.WRITE\_TRUNCATE
)
)

3. Modify this code by adding a new branching transform that writes to Cloud Storage using [`textio.WriteToText`](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.io.textio.html#apache_beam.io.textio.WriteToText) before each element is converted from `json` to `dict`.

If you get stuck in this or later sections, refer to the solution, which can be found on the [Google Cloud training-data-analyst page](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow_python/2_Branching_Pipelines/solution/my_pipeline.py).

Click **Check my progress** to verify the objective.
Set up the data environment

## Task 2. Filter data by field

At the moment, the new pipeline doesn’t actually consume fewer resources, since all data are being stored twice. To start improving resource consumption, we need to reduce the amount of duplicated data.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `022d766f54e42a6f` | Provenance: `extracted_page`

The Google Cloud Storage bucket is intended to function as archival and backup storage, so it’s important that all data be stored there. However, not all data necessarily need to be sent to BigQuery.

1. Let’s assume that data analysts often look at what resources users access on the website, and how those access patterns differ as a function of geography and time. Only a subset of the fields would be necessary. Since we have parsed the JSON elements into dictionaries, we can easily use the `pop` method to drop a field from within a Python callable:

def drop\_field(element):
element.pop('field\_name')
return element

2. To complete this task, use a Python callable with `beam.Map` to drop the field `user_agent`, which our analysts will not be using in BigQuery.

## Task 3. Filter data by element

There are many ways of filtering in Apache Beam. Since we are working with a PCollection of Python dictionaries, the easiest manner will be to leverage a lambda (anonymous) function as our filter, a function returning a boolean value, with `beam.Filter`. For example:

purchases | beam.Filter(lambda element : element['cost\_cents'] > 20\*100)

- To complete this task, add a `beam.Filter` transform to the pipeline. You may filter on whatever criteria you wish, but as a suggestion, try eliminating rows where `num_bytes` is greater than or equal to 120.

## Task 4. Adding custom command-line parameters

The pipeline currently has a number of parameters hard-coded into it, including the path to the input and the location of the table in BigQuery. However, the pipeline would be more useful if it could read *any* JSON file in Cloud Storage. Adding this feature requires adding to the set of command-line parameters.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `59aaf328437c2d35` | Provenance: `extracted_page`

Currently, we use an `ArgumentParser` to read in and parse command-line arguments. We then pass these arguments into the `PipelineOptions()` object we specify when creating our pipeline:

parser = argparse.ArgumentParser(description='...')
# Define and parse arguments
options = PipelineOptions()
# Set options values from options
p = beam.Pipeline(options=options)

The [PipelineOptions](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.options.pipeline_options.html) is used to interpret the options being read by the `ArgumentParser`. To add a new command-line argument to the parser, we can use the syntax:

parser.add\_argument('--argument\_name', required=True, help='Argument description')

To access a command-line parameter in code, parse the arguments and refer to the field in the resulting dictionary:

opts = parser.parse\_args()
arg\_value = opts.arg\_name

- To complete this task, add command-line parameters for the input path, the Google Cloud Storage output path, and the BigQuery table name, and update the pipeline code to access those parameters instead of constants.

## Task 5. Add nullable fields to your pipeline

You may have noticed that the BigQuery table created in the last lab had a schema with all `REQUIRED` fields like this:

It may be desirable to create an Apache Beam schema with `NULLABLE` fields where data is missing, both for the pipeline execution itself and then for the resulting BigQuery table.

We can update the JSON BigQuery schema by adding a new property `mode` for a field we wish to be nullable:

{
"name": "field\_name",
"type": "STRING",
"mode": "NULLABLE"
}

- To complete this task, mark the `lat` and `lon` fields as nullable in the BigQuery schema.

## Task 6. Run your pipeline from the command line

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `159dbd33edb2056f` | Provenance: `extracted_page`

- To complete this task, run your pipeline from the command line and pass the appropriate parameters. Remember to take note of the resulting BigQuery schema for NULLABLE fields. Your code should look something like this:

# Set up environment variables
export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
export COLDLINE\_BUCKET=${BUCKET}-coldline
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export INPUT\_PATH=${PIPELINE\_FOLDER}/events.json
export OUTPUT\_PATH=${PIPELINE\_FOLDER}-coldline/pipeline\_output
export TABLE\_NAME=${PROJECT\_ID}:logs.logs\_filtered
cd $BASE\_DIR
python3 my\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputPath=${INPUT\_PATH} \
--outputPath=${OUTPUT\_PATH} \
--tableName=${TABLE\_NAME}
**Note:** If your pipeline is building successfully, but you're seeing a lot of errors due to code or misconfiguration in the Dataflow service, you can set `runner` back to 'DirectRunner' to run it locally and receive faster feedback. This approach works in this case because the dataset is small and you are not using any features that aren't supported by DirectRunner.

## Task 7. Verify the pipeline’s results

1. Navigate to the [Dataflow Jobs page](https://console.cloud.google.com/dataflow) and look at the job as it’s running. Its graph should resemble the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607639
ID: `164db6ce0dac2d0f` | Provenance: `extracted_page`

2. Click on the node representing your `Filter` function, which in the above picture is called `FilterFn`. In the panel that appears on the right-hand side, you should see that more elements were added as inputs than were written as outputs.
3. Now click on the node representing the write to Cloud Storage. Since all elements were written, this number should agree with the number of elements in the input to the Filter function.
4. Once the pipeline has finished, examine the results in [BigQuery](https://console.cloud.google.com/bigquery) by querying your table. Note that the number of records in the table should agree with the number of elements that were output by the Filter function.

Click **Check my progress** to verify the objective.
Run your pipeline from the command line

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

Previous

Next

## 32. Quiz 4 - Schemas (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607640

### [page] Quiz 4 - Schemas
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607640
ID: `3e26a0b9c35bb8b4` | Provenance: `extracted_page`

# Quiz 4 - Schemas

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607640

# Quiz 4 - Schemas

2 questions

10 minutes

50% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607640/start)

Previous

Next

## 33. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607641

### [page] Schemas - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607641
ID: `22de17ed45099950` | Provenance: `extracted_page`

# Schemas - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607641

Download document

Previous

Next

### [recovered_document] document: 607641
Source: https://www.skills.google/paths/16/course_templates/229/documents/607641
ID: `b76ac6ca0075fb36` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Reference
○
Beam Programming Guide: Schemas
○
Code Sample

## 34. State API (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607642, https://www.youtube.com/watch?v=7q7TW-JLpf8

### [page] State and Timers - State API | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607642
ID: `3b102db85410999d` | Provenance: `extracted_page`

# State and Timers - State API | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607642

Previous

Mark as completed
Next

### [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 0.53-120.05s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=0s
ID: `25781af30f76438c` | Provenance: `whisper_hq`

Hello, my name is Israel Reiz and I work as a strategic cloud engineer at Google. In this video you will learn about state and timers, two powerful features that you can use in your do function to implement stateful transformations. Let's start learning about the state API. Apache Beam pipelines can aggregate data with two main types of transforms, using group by key or combined. 9. Pardus cannot do aggregations. This is because normally Pardus is a stateless transform. You can map from 1 to 0, 1 to 1, or 1 to many elements, but you cannot aggregate them together. Or can you? For instance, if you want to count the number of messages you have seen per key, is it possible to do that with a Pardu? Apache Bing comes with additional possibilities for Pardus, stateful transformations. You can have state variables that can be reused across elements to do any kind of calculation that requires accumulating state from several different messages. With stateful Pardus, there are many aggregations that can be implemented without having to use a combiner or a group by key. State is maintained per key, so the input should be pairs of key values. For streaming pipelines, the state is also maintained per window. The state can be read and mutated during the processing of each one of the elements. The state is local to each one of the transforms. For instance, two different keys processed in two different workers are not able to share a common state, but all elements in the same key can share a common state. In this Pardue, we are receiving squares and we are doing an element by element transform to circles. We are also calculating the total area of the squares seen so far. To do this calculation, we are accumulating the partial results in a state variable.

### [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 120.05-244.17s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=120s
ID: `1a8860e6ea05faed` | Provenance: `whisper_hq`

The state variables are parsed to the process element as any other variable, and can be safely mutated from within the process element method. You might be wondering that if you create your undo function class, why not using class members as state variables? In case of reprocessing, for instance, because of errors, Dataflow takes care of making sure that the mutation of the state is consistent and safe. It will discount any mutation that has not been fully processed. If you use normal class members for keeping that state, you would have to implement that logic to discount that and ensure that your state mutation is safe and consistent. And that's actually very complex. Finally, in step 3, after reaching the limit, the state value is read and we produce an output using the accumulated state value . We could have just produced the state value as output, but in general, we can produce any output that requires that value. In this example, the pipeline is calling an external service to enrich the data that is being processed. If you are running a large pipeline in Dataflow, accessing an external service for every element that you're processing in a part two can be problematic. You will be making millions of calls per second from hundreds of different workers. It is very easy to overwhelm an external service in that situation. How can you overcome this problem? The state variables allow you to batch the request by accumulating elements in a buffer and making batch calls to the external services. Thus, for example, you can make a call every 10 messages. Let's see the code for this example. This example is in Python. There are two state variables, buffer state and count state. These are passed to the process method of your do function as additional input arguments.

### [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 245.49-320.18s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=245s
ID: `35c4596cd7f9ab22` | Provenance: `whisper_hq`

In the buffer state, the do function is adding new elements. Right after, the do function increases the count. When the count surpasses the max buffer size, the call to the external service is made. In this example, we have omitted this call for simplicity. It is important to remember to clear the state once it has been used. The do function will not finish entirely unless the whole state has been cleared. This is the same example, but in Java. In Java, you need to annotate the state variables using a state ID. And they are also passed as additional input arguments to the process method of the do function. Again, we have omitted the actual call to the external service for the purpose of simplicity. Now, both this code and the Python version shown in the previous slide have a problem. For the last message that we receive or for the last messages that we receive, What if the buffer does not reach this max buffer size? The do function would keep that state indefinitely, and the do function would never finish. How can you solve that problem? Let's introduce the concept of timers.

## 35. Timer API (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607643, https://www.youtube.com/watch?v=C6arToRWCzM

### [page] State and Timers - Timer API | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607643
ID: `4c723e4c76d7f70f` | Provenance: `extracted_page`

# State and Timers - Timer API | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607643

Previous

Mark as completed
Next

### [video_transcript] Video C6arToRWCzM
Source: https://www.youtube.com/watch?v=C6arToRWCzM
Time: 0.0-118.6s | https://www.youtube.com/watch?v=C6arToRWCzM&t=0s
ID: `1554a2e8706a5481` | Provenance: `whisper_hq`

In addition to the state API, you can also use timers in your stateful transformations. The combination of both state and timers enables you to create rich and complex stateful transformations. Let's see how state and timers work together. Timers are used in combination with state variables to ensure that the state is clear at regular intervals of time. As with the case of windows and triggers, we can define timers either in event time or processing time. Event time timers depend on the watermark value. Processing time timers depend on the clock of the workers and not on any timestamp included in the messages that are being processed. With a timer we can solve the problem of state being kept indefinitely. When the do function is processing the last messages of the last bundle, It is likely that the last buffer will not reach the threshold value set in the code. Also, if messages are coming slowly, it may take a long time for the buffer to fill up. In both situations, you probably will want to produce some results, rather than wait for a long time until more messages show up. Timers are useful for that. Let's revisit our example, but now let's add a timer to avoid having the state wait indefinitely. This example is in Python. The logic for the state is the same as in the previous examples. But now the do function has also an event time timer. When the watermark trespasses the value of allowed lateness, the timer expires. Then the state will be processed and clear even if the buffer has not reached the limit size yet. By using a timer, you ensure that your state is not kept indefinitely and that the do function will finish even if no new messages are coming.

### [video_transcript] Video C6arToRWCzM
Source: https://www.youtube.com/watch?v=C6arToRWCzM
Time: 118.6-230.32s | https://www.youtube.com/watch?v=C6arToRWCzM&t=118s
ID: `19a3217d1d323680` | Provenance: `whisper_hq`

Without the timer, the do function would have to be waiting indefinitely until the size of the buffer reaches the limit. Note that you need to add an expiring method and annotate it with onTimer. This is the method that is called when the timer expires. This is the same example but in Java. You need to use the timerId annotation to create the timer and the onTimer annotation for the method that is called when the timer expires. The logic is the same as in the Python example. The timerExpiring method ensures that the bundles are processed even if the count does not reach the minimum count size, or if the messages are coming in very slowly. In summary, this is the do function implemented in the examples. In addition to the two state variables, the do function has now a timer, which is called when the watermark goes over a certain value of allowed lateness. This is the typical pattern combining state variables and timers. Remember that you have two options for timers, event time and processing time. You should use event time timers when you want to do the callback based on the watermark and the timestamps of your data, that is, when data is stale. Event time timers will be influenced by the rate of progress of the input data. Processing time timers will expire regardless of the progress of your data. The timer will trigger at regular intervals. Either event or processing time timers can be used for the example shown in the previous slides. You need to decide whether you want to fire always at regular intervals or depending on the pace of progress of your data and use the timers accordingly.

## 36. Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607644, https://www.youtube.com/watch?v=QYjocoiVpIQ

### [page] State and Timers - Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607644
ID: `62cdf8bbc280c1da` | Provenance: `extracted_page`

# State and Timers - Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607644

Previous

Mark as completed
Next

### [video_transcript] Video QYjocoiVpIQ
Source: https://www.youtube.com/watch?v=QYjocoiVpIQ
Time: 0.0-124.66s | https://www.youtube.com/watch?v=QYjocoiVpIQ&t=0s
ID: `0cd7a693b5bb6850` | Provenance: `whisper_hq`

In the previous videos, you have learned about how you can use state and timers to implement stateful transformations. Remember, there are two types of timers available in Apache Bean. ProcessingTimeTimers are good for implementing timeouts. And EventTimeTimers are good for output based on data completeness. The time in ProcessingTime is relative to the previous messages. And you will have periodic outputs based on that relative time. Event timers are based on the timestamps of the messages being processed. If you want to make sure that you are emitting output when data is complete and you don't expect more data, then use event timers. A word of warning with event timers. Always make sure to clear the state after emitting the output. If you leave the state behind, the do function will keep waiting for new data and that will consume resources in your pipeline. In summary, for short and predictable latencies with maybe incomplete results, use processing time. For complete outputs, with possible high latency, use event timers. Depending on the kind of state that you want to accumulate, you can use a different type of state variables. Value state is generic. It can hold any kind of value of any type. If you want to add several elements, use a back state for a more efficient pipeline. A back will return the objects that were added previously but with no guarantee of order. Appending objects to a back is very fast. For any kind of aggregation that is associative and commutative, it is better to use the combining state. And, if you are going to maintain a set of key values, a dictionary, a map, use mapState. With a map, you have random access given a key. MapState is more efficient than other state variables for retrieving specific keys. Finally, the setState.

### [video_transcript] Video QYjocoiVpIQ
Source: https://www.youtube.com/watch?v=QYjocoiVpIQ
Time: 124.66-207.03s | https://www.youtube.com/watch?v=QYjocoiVpIQ&t=124s
ID: `d746a4062a1e4edb` | Provenance: `whisper_hq`

Available in the Apache Beam programming model, but not supported in Dataflow. You may use the backState for similar purposes instead. In summary, state and timers open a lot of new possibilities for your due functions. You could implement domain-specific triggering of results, not only based on time, but based on anything you may think of. There are also applications for slowly changing dimensions, when you keep a dimension table and only a reference to every dimension in a large collection of data. How do you update your large collection of data when the dimension changes? Yes, with state and timers. Coins in streaming or joining all the elements of a graph with all the elements of another graph . You can also apply state and timers to implement such a join logic. In any situation where you need fine control on how the aggregation of the elements is done, state and timers allow you to implement precise and complex logic. In general, any workflow that should be applied per key can be expressed as state and timers. State and timers are a very powerful feature of Apache Beam. You can implement the complex logic in the do function and do much more than just map and filters. We could almost say that the limit of the different things you can do with state and And timers is imagination.

## 37. Quiz 5 - State and Timers (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607645

### [page] Quiz 5 - State and Timers
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607645
ID: `79fc5627b1315311` | Provenance: `extracted_page`

# Quiz 5 - State and Timers

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607645

# Quiz 5 - State and Timers

2 questions

10 minutes

50% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607645/start)

Previous

Next

## 38. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607646

### [page] State and Timers - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607646
ID: `cff9f198bc10ad17` | Provenance: `extracted_page`

# State and Timers - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607646

Download document

Previous

Next

### [recovered_document] document: 607646
Source: https://www.skills.google/paths/16/course_templates/229/documents/607646
ID: `a2570a6a8bc33192` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Reference
○
Beam Programming Guide: State and Timers

## 39. Schemas (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607647, https://www.youtube.com/watch?v=d8ioF8rP9YY

### [page] Best Practices - Schemas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607647
ID: `6e50c248f43958c3` | Provenance: `extracted_page`

# Best Practices - Schemas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607647

Previous

Mark as completed
Next

### [video_transcript] Video d8ioF8rP9YY
Source: https://www.youtube.com/watch?v=d8ioF8rP9YY
Time: 0.16-139.98s | https://www.youtube.com/watch?v=d8ioF8rP9YY&t=0s
ID: `b057a84d680be9be` | Provenance: `whisper_hq`

Hi, my name is Ajay. I'm a strategic cloud engineer at Google. Till now, you have covered different building blocks of a data flow pipeline like beam basic concepts, windows, watermarks, and triggers, and their usage in creating data processing pipelines, different sources and sinks supported in data flow, beam schemas for processing structured data pipeline state and timers in this chapter we will take a deep dive into some of the best practices involved in data flow we will begin with introduction of beam schemas we will explore how using schemas we can process structured data more efficiently then we will explore best practices for handling unprocessable or erroneous records in a pipeline We will also cover some best practices around error handling and generation of POJOs, also known as plain old Java objects. We will wrap up this section with an overview of DAG optimization and ways to exploit the lifecycle of DoFER to do batch processing. Let's start by looking into beam schemas. As we have discussed in previous chapters, a schema describes a type in terms of fields and values. Each field is named and has a type. Schemas can be nested arbitrarily and can contain repeated or complex fields as well. When you use schemas in Dataflow jobs, you make your code more readable and easier to manage. Also, it allows the Dataflow service to make optimizations behind the scenes as it is aware of the type and structure of data being processed for example the data flow service optimizes the encoder and decoder required for serialization and deserialization of data as it moves from one phase to another here is an example of using schemas in java and python sdk each code snippet shows an example of a class with the name purchase and in java and python respectively it has five

### [video_transcript] Video d8ioF8rP9YY
Source: https://www.youtube.com/watch?v=d8ioF8rP9YY
Time: 139.98-145.58s | https://www.youtube.com/watch?v=d8ioF8rP9YY&t=139s
ID: `e868f35be5636d23` | Provenance: `whisper_hq`

fields, user ID, item ID, shipping address, cost sense, and transactions.

## 40. Handling un-processable data (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607648, https://www.youtube.com/watch?v=QDkfWSaLXts

### [page] Best Practices - Handling un-processable data | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607648
ID: `793b2f9caf6d2a9c` | Provenance: `extracted_page`

# Best Practices - Handling un-processable data | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607648

Previous

Mark as completed
Next

### [video_transcript] Video QDkfWSaLXts
Source: https://www.youtube.com/watch?v=QDkfWSaLXts
Time: 0.16-81.44s | https://www.youtube.com/watch?v=QDkfWSaLXts&t=0s
ID: `819c3b4e3f60dfa2` | Provenance: `whisper_hq`

next section is handling unprocessable or erroneous records in a pipeline when working in a real world use case we should design our pipelines to handle data that is not in the desired or expected format erroneous records may cause our pipeline to fail if not handled properly when faced with erroneous records rather than just log the issue send the raw data into a persistent storage medium such as BigQuery or cloud storage to handle them separately. use tuple tags to access multiple outputs from the resulting p collection. Here we can see the pseudo code to implement the dead letter sync pattern. Consider wrapping user code inside a process element function with a try-catch block. Inside the try-catch block, avoid logging every error exception as it may overwhelm the whole pipeline especially when the percentage of errors increases instead send the erroneous records to an alternative dead letter sync line 11 in this snippet shows the erroneous records is being sent to a side output using dead letter tag finally it is written to a different sync at line 15.

## 41. Error handling (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607649, https://www.youtube.com/watch?v=qFctZg4fax0

### [page] Best Practices - Error handling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607649
ID: `cc222b86b912898c` | Provenance: `extracted_page`

# Best Practices - Error handling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607649

Previous

Mark as completed
Next

### [video_transcript] Video qFctZg4fax0
Source: https://www.youtube.com/watch?v=qFctZg4fax0
Time: 0.0-65.08s | https://www.youtube.com/watch?v=qFctZg4fax0&t=0s
ID: `366959cefb7999f6` | Provenance: `whisper_hq`

The next section covers error handling. In this section, we will explore best practices to handle errors and exceptions in a data flow pipeline. How should I handle errors and exceptions in my data flow pipeline? As you might already know, errors and exceptions are part of any data processing pipeline. To write a performant fault-tolerant pipeline, it is important to handle them appropriately always wrap the user code in do fun functions with a try catch block handle the different exceptions according to their severity in the exception block rather than just log the issue send the raw data out as side output into a storage medium such as big query or quick table using a string column to store the raw unprocessed data you can use tuple tags to write output to multiple sinks. In case of erroneous records, you can use tuple tags to send data to a dead letter queue.

## 42. AutoValue code generator (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607650, https://www.youtube.com/watch?v=hY-jRTjX2jA

### [page] Best Practices - AutoValue code generator | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607650
ID: `6bb82506b6764fad` | Provenance: `extracted_page`

# Best Practices - AutoValue code generator | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607650

Previous

Mark as completed
Next

### [video_transcript] Video hY-jRTjX2jA
Source: https://www.youtube.com/watch?v=hY-jRTjX2jA
Time: 0.0-108.74s | https://www.youtube.com/watch?v=hY-jRTjX2jA&t=0s
ID: `afbf35de725f6e34` | Provenance: `whisper_hq`

In this section, we will explore some of the utility classes that the Beam SDK provides for generating POJOs, which stands for Plain Old Java Object. Overall, Apache Beam Schemas are the best way to represent objects in a pipeline because of the intuitive way they allow you to work with structured data. However, there are still places where a POJO is needed. While developing pipelines in Java, for example, when dealing with key value objects or handling the object state. Hand-building POJOs require you to code appropriate overrides for the equal and hash code methods, which can be time-consuming and error-prone. You can end up with inconsistent applications easily. To avoid this, use the AutoValue class builder to generate POJOs. This ensures that the necessary overrides are covered and lets you avoid the potential errors introduced by hand coding. AutoValue is heavily used within the Apache Beam codebase, so familiarity with it is useful if you want to develop Apache Beam pipelines on Dataflow using Java SDK. AutoValue can also be used in concert with Apache Beam schemas if you add on default schemas annotation for more information see creating schemas in reference section in the end for more information on auto value see auto value docs in the reference section remember this is only applicable to java based pipelines

## 43. JSON data handling (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607651, https://www.youtube.com/watch?v=RlyOHCxYJ1M

### [page] Best Practices - JSON data handling | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607651
ID: `2d71d75b5b438446` | Provenance: `extracted_page`

# Best Practices - JSON data handling | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607651

Previous

Mark as completed
Next

### [video_transcript] Video RlyOHCxYJ1M
Source: https://www.youtube.com/watch?v=RlyOHCxYJ1M
Time: 0.08-75.1s | https://www.youtube.com/watch?v=RlyOHCxYJ1M&t=0s
ID: `c673e9fbc21f47b0` | Provenance: `whisper_hq`

In this section, we'll explore best practices involved in handling JSON data. Processing JSON strings in Dataflow is a common need. For example, when processing clickstream information captured from web applications. To process JSON strings, you often need to convert them into either rows or plain old Java objects, also known as POJOs, for the duration of the pipeline processing. The Apache Beam built-in transform JSON to row is a good solution for converting JSON strings to rows. If you need to convert JSON strings to a POJO using AutoValue, register a schema for the type by using the default schema annotation. Then use the convert utility class so you end up with code similar to the following code snippet. it. The structure of JSON data may change frequently. Use dead letter pattern to handle unsuccessful messages resulting from unexpected structures or schemas. For more details, refer to queuing unprocessable data for further analysis.

## 44. Utilize DoFn lifecycle (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607652, https://www.youtube.com/watch?v=3fKYk515Wn0

### [page] Best Practices - Utilize DoFn lifecycle | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607652
ID: `ab4a5d312d7f7ab6` | Provenance: `extracted_page`

# Best Practices - Utilize DoFn lifecycle | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607652

Previous

Mark as completed
Next

### [video_transcript] Video 3fKYk515Wn0
Source: https://www.youtube.com/watch?v=3fKYk515Wn0
Time: 0.0-95.36s | https://www.youtube.com/watch?v=3fKYk515Wn0&t=0s
ID: `d93b5e1d92f8d232` | Provenance: `whisper_hq`

Doofens play an important role in data flow pipelines. They allow users to transform each input element. In this section, we'll explore how we can leverage the lifecycle of Doofen objects for micro-batching if required. It's common to invoke external APIs as part of your pipeline. While working on big data use cases, it is easy to overwhelm an external service endpoint if you make a single call for each element flowing through the system, especially if you haven't applied any reducing functions. If you remember what we covered in the Beam Concepts review module, you will remember this is what the lifecycle of a DOFUN looks like. We recommend batching calls to external systems by leveraging start bundle and finish bundle lifecycle elements. The code snippets here shows pseudocode to override start bundle and finish bundle functions of Doofen. For micro-batching, you can initialize or reset the batch in start bundle and commit it in the finishBundle function. Remember, depending on runner implementation, startBundle and finishBundle may be called multiple times. To process more than one bundle, it is important to reset variables appropriately while using lifecycle functions of DoFn.

## 45. Pipeline Optimizations (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607653, https://www.youtube.com/watch?v=wtl4G62dD3A

### [page] Best Practices - Pipeline Optimizations | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607653
ID: `f82b58ad987aabc3` | Provenance: `extracted_page`

# Best Practices - Pipeline Optimizations | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607653

Previous

Mark as completed
Next

### [video_transcript] Video wtl4G62dD3A
Source: https://www.youtube.com/watch?v=wtl4G62dD3A
Time: 0.0-131.52s | https://www.youtube.com/watch?v=wtl4G62dD3A&t=0s
ID: `1f17b705f11239fd` | Provenance: `whisper_hq`

This is our last section on data flow best practices. Here we'll explore a few things that we should keep in mind while designing our data flow pipelines. Let's look into some general guidelines we should consider while developing data flow pipelines. Whenever possible, filter data early in the pipeline and move any steps that reduce data volume up in your pipeline. this will reduce the overall data volume flowing through the pipeline enabling efficient use of the pipeline resources this includes placing them above window operations as well even though the window transform itself does nothing more than tag element in preparation for the next aggregation step in the DAG data collected from external systems often needs cleaning since a single message can suffer from multiple issues that needs correction, think carefully about the direct acyclic graph or DAG you will need. If an element contains data with multiple defects, you must ensure that the elements flows through all of the appropriate transforms. Whenever possible, apply data transformations serially to let the data flow service optimize DAG for you. Whenever transformations are applied serially, they can be merged together in single stage, enabling them to be processed in the same worker nodes and reducing costly ION network operations. If your pipeline interacts with external systems, look out for back pressure, and external systems may be a key value store like Bigtable or HBase used for lookups in your pipeline or an EDW sink your pipeline writes to. It is recommended that you ensure the appropriate capacity of external systems to avoid back pressure issues. Enabling auto scaling for a data flow pipelines is also a good idea. If for some reason your external system is backlogged your data flow pipeline can

### [video_transcript] Video wtl4G62dD3A
Source: https://www.youtube.com/watch?v=wtl4G62dD3A
Time: 131.52-197.14s | https://www.youtube.com/watch?v=wtl4G62dD3A&t=131s
ID: `e1e938bd5d9e6732` | Provenance: `whisper_hq`

scale down instead of under utilizing pipeline resources. In this module we started with Intro to Beam Schemas. We discussed its usefulness while dealing with structured data. Then we looked into best practices for handling unprocessable or erroneous records. Next, we covered best practices around error handling and generation of POJOs. We wrapped up this session with overview of DAG optimizations and ways to exploit lifecycle of Dufun to do batch processing. Thanks for joining. Thank you.

## 46. Serverless Data Processing with Dataflow - Advanced Streaming Analytics Pipeline with Dataflow (Java) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607654

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `b629b28e799b67f6` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607654

#### Checkpoints

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
  1. Writing a composite transform for more modular code.
  2. Writing a transform that emits multiple outputs of different types.
  3. Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `f1cf3f7eebdb3f18` | Provenance: `extracted_page`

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

### Check project permissions

Before you begin your work on Google Cloud, you need to ensure that your project has the correct permissions within Identity and Access Management (IAM).

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu > Cloud Overview > Dashboard**.

**Note:** If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `31b45edb13b6cbac` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud Overview > Dashboard**.
2. Copy the project number (e.g. `729328892908`).
3. On the **Navigation menu**, select **IAM & Admin** > **IAM**.
4. At the top of the roles table, below **View by Principals**, click **Grant Access**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

6. Replace `{project-number}` with your project number.
7. For **Role**, select **Project** (or Basic) > **Editor**.
8. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

For the purposes of this lab, you will mainly be using a Theia Web IDE hosted on Google Compute Engine. It has the lab repo pre-cloned. There is java langauge server support, as well as a terminal for programmatic access to Google Cloud APIs via the `gcloud` command line tool, similar to Cloud Shell.

1. To access your Theia IDE, copy and paste the link shown in Google Skills to a new tab.

**Note:** You may need to wait 3-5 minutes for the environment to be fully provisioned, even after the url appears. Until then you will see an error in the browser.

The lab repo has been cloned to your environment. Each lab is divided into a `labs` folder with code to be completed by you, and a `solution` folder with a fully workable example to reference if you get stuck.

2. Click on the `File Explorer` button to look:

You can also create multiple terminals in this environment, just as you would with cloud shell:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `a5f245766050c9bc` | Provenance: `extracted_page`

You can see with by running `gcloud auth list` on the terminal that you're logged in as a provided service account, which has the exact same permissions are your lab user account:

If at any point your environment stops working, you can try resetting the VM hosting your IDE from the [GCE console](https://console.cloud.google.com/compute/instances) like this:

## Lab part 1. Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

commonLogs
.apply("WindowCommonLogs",
Window.into(
FixedWindows.of(
Duration.standardMinutes(
options.getWindowDuration()))))
.apply("CountEventsPerWindow",
Combine.globally(
Count.<CommonLog>combineFn()).withoutDefaults());

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `a1e57f0548fc7794` | Provenance: `extracted_page`

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `baffe141ceac9c23` | Provenance: `extracted_page`

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrive after this horizon are simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before.

### Open the appropriate lab

1. Create a new terminal in your IDE environment, if you haven't already, and copy and paste the following command:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/labs
# Download dependencies
mvn clean dependency:resolve
export BASE\_DIR=$(pwd)

2. Set up the data environment:

# Create GCS buckets, BQ dataset, and Pubsub Topic
cd $BASE\_DIR/../..
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click *Check my progress* to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In your IDE, open `StreamingMinuteTrafficPipeline.java` which is located in `7_Advanced_Streaming_Analytics/labs/src/main/java/com/mypackage/pipeline`.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `7aa133dc66d7bd6a` | Provenance: `extracted_page`

In Apache Beam, allowed lateness is set using the [withAllowedLateness()](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Window.html) method, as in the example below:

PCollection<String> items = ...;
PCollection<String> windowed\_items = items.apply(
Window.<String>into(FixedWindows.of(Duration.standardMinutes(1)))
.withAllowedLateness(Duration.standardDays(1)));

2. To complete this task, examine the windowing transform and add a call to `.withAllowedLateness()`, passing in a valid `Duration` constructed from the appropriate command-line parameter. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

Pipeline designers also have discretion over when to emit preliminary results. For example, say that the watermark for the end of a window has not yet been reached but 75% of the expected data have already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when a trigger's conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `5d9a3257edad104d` | Provenance: `extracted_page`

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a `PCollection` by invoking the method `.triggering()` on the result of your `Window.into()` transform. Window.triggering() accepts a [trigger](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/Trigger.html) as its argument. Apache Beam comes with a number of provided triggers:

- [AfterWatermark](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterWatermark.html) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterProcessingTime.html) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterPane](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/transforms/windowing/AfterPane.html) for firing off a property of the elements in the current pane, such as the number of elements that have been assigned to the current pane.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `37ae78c2de51a636` | Provenance: `extracted_page`

This code sample sets a time-based trigger for a `PCollection` which emits results one minute after the first element in that window has been processed. The last line in the code sample, `.discardingFiredPanes()`, sets the window’s accumulation mode:

PCollection<String> pc = ...;
pc.apply(Window.<String>into(FixedWindows.of(1, TimeUnit.MINUTES))
.triggering(AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardMinutes(1))
.discardingFiredPanes());

- To complete this task, add a call to `Window.triggering()` inside the windowing transform, passing in a valid `Trigger`. When designing your trigger, keep in mind this use case, in which data are windowed into one-minute windows and data can arrive late.

If you want an example of a trigger, take a look at the [solution](https://github.com/GoogleCloudPlatform/training-data-analyst/blob/master/quests/dataflow/7_Advanced_Streaming_Analytics/solution/src/main/java/com/mypackage/pipeline/StreamingMinuteTrafficPipeline.java).

## Lab part 2. Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the prior lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `b7dc04f4046a93df` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input for multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `00be832f2e028923` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called [`PCollectionTuple`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html). A PCollectionTuple is an immutable tuple of heterogeneously typed [`PCollection`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html), "keyed" by [`TupleTag`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/TupleTag.html).

Here is an example of a `PCollectionTuple` being instantiated with two different types of PCollections. Then, those `PCollection` are retrieved using the [`PCollectionTuple.get()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollectionTuple.html#get-org.apache.beam.sdk.values.TupleTag) method:

PCollection<String> pc1 = ...;
PCollection<Integer> pc2 = ...;
TupleTag<String> tag1 = new TupleTag<>();
TupleTag<Integer> tag2 = new TupleTag<>();
PCollectionTuple pcs =
PCollectionTuple.of(tag1, pc1)
.and(tag2, pc2);
PCollection<Integer> pcX = pcs.get(tag1);
PCollection<String> pcY = pcs.get(tag2);

To use this method in the context of a `PTransform,` you can write code like the following example, which assigns a `TupleTag` to an element based on its contents:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `fa279982b91be5ad` | Provenance: `extracted_page`

final TupleTag<String> aTag = new TupleTag<String>(){};
final TupleTag<String> bTag = new TupleTag<String>(){};
PCollectionTuple mixedCollection =
input.apply(ParDo
.of(new DoFn<String, String>() {
@ProcessElement
public void processElement(ProcessContext c) {
if (c.element().startsWith("A")) {
// Emit to main output, which is the output with tag aTag.
c.output(c.element());
} else if(c.element().startsWith("B")) {
// Emit to output with tag bTag.
c.output(bTag, c.element());
}
}
})
// Specify main output. In this example, it is the output
// with tag startsWithATag.
.withOutputTags(aTag,
// Specify the output with tag bTag, as a TupleTagList.
TupleTagList.of(bTag)));
// Get subset of the output with tag bTag.
mixedCollection.get(aTag).apply(...);
// Get subset of the output with tag startsWithBTag.
mixedCollection.get(bTag).apply(...);

- To complete this task, declare two `TupleTag` constants at the top of the class, and change the `JsonToCommonLog` transform so that it returns a `PCollectionTuple` and tags unparsed elements with one tag and parsed elements with the other. Instead of an `if/then/else` block, use a `try/catch` statement.

## Task 2. Make code more modular with a composite transform

Transforms can have a nested structure, where a complex transform performs multiple simpler transforms (such as more than one `ParDo`, `Combine`, `GroupByKey`, or even other composite transforms). These transforms are called composite transforms. Nesting multiple transforms inside a single composite transform can make your code more modular and easier to understand.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `36e8b9c0054e5b63` | Provenance: `extracted_page`

1. To create your own composite transform, create a subclass of the `PTransform` class and override the expand method to specify the actual processing logic. For the `PTransform` class type parameters, you pass the `PCollection` types that your transform takes as input, and produces as output.

The following code sample shows how to declare a `PTransform` that accepts a `PCollection` of strings for input, and outputs a `PCollection` of integers:

#TODO: JsonToRow

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
...
}

2. Within your `PTransform` subclass, you’ll need to override the expand method. The expand method is where you add the processing logic for the `PTransform`. Your override of the expand method must accept the appropriate type of input `PCollection` as a parameter, and specify the output `PCollection` as the return value.

static class MyCompositeTransform
extends PTransform<PCollection<String>, PCollection<Integer>> {
@Override
public PCollection<Integer> expand(PCollection<String>) {
...
// transform logic goes here
...
}
}

3. To invoke your transform, use [`PCollection.apply()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/PCollection.html#apply-java.lang.String-org.apache.beam.sdk.transforms.PTransform-) on the `PCollection` and pass an instance of the composite transform:

PCollection<Integer> i = stringPColl.apply("CompositeTransform", new MyCompositeTransform());

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `d1d0a010f70fa6bb` | Provenance: `extracted_page`

4. To complete this task, take the `JsonToCommonLog` transform that you just modified and convert it into a composite transform. Note that this will cause an issue with the current write transform, which expects instances of `CommonLog`. Save the results of the composite transform in a new `PCollectionTuple` and use `.get()` to retrieve the `PCollection` that the write transform expects.

## Task 3. Write malformed data for later analysis

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using [`TextIO.write()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html). However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `34185f49ddddc7c1` | Provenance: `extracted_page`

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pCollection.apply("FireEvery10s",
Window.<String>configure()
.triggering(Repeatedly.forever(
AfterProcessingTime.pastFirstElementInPane()
.plusDelayOf(Duration.standardSeconds(10))))
.discardingFiredPanes())

Once you’ve set a `Trigger`, you need to modify the call to `TextIO.write()` to perform the writes. When writing downstream of a windowing transform, chain a call to [`withWindowedWrites()`](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/io/TextIO.Write.html#withWindowedWrites) and specify a number of shards so that writing can be done in parallel:

fixedWindowedItems.apply(
"WriteWindowedPCollection",
TextIO
.write()
.to("gs://path/to/somewhere")
.withWindowedWrites()
.withNumShards(NUM\_SHARDS));

- To complete this task, create a new transform using `.get()` on the `PCollectionTuple` to retrieve the malformed data. Use your judgment and knowledge of triggers to set appropriate firing conditions for this trigger.

## Task 4. Run your pipeline

1. To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `7f6ab7262379102a` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export MAIN\_CLASS\_NAME=com.mypackage.pipeline.StreamingMinuteTrafficPipeline
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
mvn compile exec:java \
-Dexec.mainClass=${MAIN\_CLASS\_NAME} \
-Dexec.cleanupDaemonThreads=false \
-Dexec.args=" \
--project=${PROJECT\_ID} \
--region=${REGION} \
--stagingLocation=${PIPELINE\_FOLDER}/staging \
--tempLocation=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--inputTopic=${PUBSUB\_TOPIC} \
--windowDuration=${WINDOW\_DURATION} \
--allowedLateness=${ALLOWED\_LATENESS} \
--outputTableName=${OUTPUT\_TABLE\_NAME} \
--deadletterBucket=${DEADLETTER\_BUCKET}"

The code for this quest includes a script for publishing JSON events using Pub/Sub.

2. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow` folder.

**Note:** The `true` flag adds late events to the stream.

bash generate\_streaming\_events.sh true

Click *Check my progress* to verify the objective.
Run your pipeline

## Task 5. Test your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `6faa69ea0cc93440` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages** tab and then click on the **Publish Message** button.
4. On the following page, enter a message to be published.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages.

5. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{ project\_0.default\_region | "REGION" }}}
export BUCKET=gs://${PROJECT\_ID}/deadletter
gsutil ls $BUCKET
gsutil cat $BUCKET/\*/\*

Click *Check my progress* to verify the objective.
Test your pipeline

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

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607654
ID: `ea86251b7e44a9a1` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 47. Serverless Data Processing with Dataflow - Advanced Streaming Analytics Pipeline with Dataflow (Python) (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/229/labs/607655

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `9da207cf891a67f3` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/229/labs/607655

#### Checkpoints

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

Create Vertex AI Platform Notebooks instance and clone course repo

Check my progress

/ 20

Prepare Environment

Check my progress

/ 15

Run your pipeline

Check my progress

/ 15

Test your pipeline

Check my progress

/ 15

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you:

- Deal with late data.
- Deal with malformed data by:
- Writing a composite transform for more modular code.
- Writing a transform that emits multiple outputs of different types.
- Collecting malformed data and writing it to a location where it can be examined.

The end of the previous lab introduces one sort of challenge that real-time pipelines must contend with: the gap between when events transpire and when they are processed, also known as lag. This lab introduces Apache Beam concepts that allow pipeline creators to specify how their pipelines should deal with lag in a formal way.

But lag isn’t the only sort of problem that pipelines are likely to encounter in a streaming context: whenever input comes from outside the system, there is always the possibility that it will be malformed in some way. This lab also introduces techniques that can be used to deal with such inputs.

The final pipeline in this lab resembles the picture below. Note that it contains a branch.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `9ea11b099ce70732` | Provenance: `extracted_page`

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `a75868cf74d42502` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Workbench Instances development environment setup

For this lab, you will be running all commands in a terminal from your Instance notebook.

1. In the Google Cloud console, from the **Navigation menu** (), select **Agent Platform > Overview**.
2. Click **Enable APIs**.
3. In the **Navigation menu**, click **Notebooks** > **Workbench**.

At the top of the Workbench page, ensure you are in the **Instances** view.
4. Click **Create New**.
5. **Configure the Instance**:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `5123683b0b5c5b13` | Provenance: `extracted_page`

- **Name**: lab-workbench
   - **Region**: Set the region to
   - **Zone**: Set the zone to
   - **Advanced Options** (Optional): If needed, click "Advanced Options" for further customization (e.g., machine type, disk size).

6. Click **Create**.

This will take a few minutes to create the instance. A green checkmark will appear next to its name when it's ready.

7. Click **Open Jupyterlab** next to the instance name to launch the JupyterLab interface. This will open a new tab in your browser.

8. Next, click **Terminal**. This will open up a terminal where you can run all the commands in this lab.

### Download Code Repository

Next you will download a code repository for use in this lab.

1. In the terminal you just opened, enter the following:

git clone https://github.com/GoogleCloudPlatform/training-data-analyst
cd /home/jupyter/training-data-analyst/quests/dataflow\_python/

2. On the left panel of your notebook environment, in the file browser, you will notice the **training-data-analyst** repo added.
3. Navigate into the cloned repo `/training-data-analyst/quests/dataflow_python/`. You will see a folder for each lab, which is further divided into a `lab` sub-folder with code to be completed by you, and a `solution` sub-folder with a fully workable example to reference if you get stuck.

**Note:** To open a file for editing purposes, simply navigate to the file and click on it. This will open the file, where you can add or modify code.

Click **Check my progress** to verify the objective.
Create notebook instance and clone course repo

## Lab part 1: Dealing with late data

In the previous labs, you wrote code that divided elements by event time into windows of fixed width, using code that looked like the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `fdd48b1ebda3c8f1` | Provenance: `extracted_page`

parsed\_msgs
| "WindowByMinute" >> beam.WindowInto(beam.window.FixedWindows(window\_duration))
| "CountPerMinute" >> beam.CombineGlobally(CountCombineFn()).without\_defaults()

However, as you saw at the end of the last non-SQL lab, streams of data often have lag. Lag is problematic when windowing using event time (as opposed to processing time) because it introduces uncertainty: have all of the events for a particular point in event time actually arrived, or haven’t they?

Clearly, in order to output results, the pipeline you wrote needed to make a decision in this respect. It did so using a concept called a watermark. A watermark is the system’s heuristic-based notion of when all data up to a certain point in event time can be expected to have arrived in the pipeline. Once the watermark progresses past the end of a window, any further element that arrives with a timestamp in that window is considered late data and is simply dropped. So, the default windowing behavior is to emit a single, hopefully complete result when the system is confident that it has all of the data.

Apache Beam uses a number of heuristics to make an educated guess about what the watermark is. However, these are still heuristics. More to the point, those heuristics are general-purpose and are not suitable for all use cases. Instead of using general-purpose heuristics, pipeline designers need to thoughtfully consider the following questions in order to determine what tradeoffs are appropriate:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `87f40935d929efec` | Provenance: `extracted_page`

- Completeness: How important is it to have all of your data before you compute your result?
- Latency: How long do you want to wait for data? For example, do you wait until you think you have all data, or do you process data as it arrives?
- Cost: How much compute power and money are you willing to spend to lower the latency?

Armed with those answers, it’s possible to use Apache Beam’s formalisms to write code that makes the right tradeoff.

### Allowed lateness

Allowed lateness controls how long a window should retain its state; once the watermark reaches the end of the allowed lateness period, all state is dropped. While it would be great to be able to keep all of our persistent state around until the end of time, in reality, when dealing with an unbounded data source, it’s often not practical to keep a given window's state indefinitely; we’ll eventually run out of disk space.

As a result, any real-world, out-of-order processing system needs to provide some way to bound the lifetimes of the windows it’s processing. A clean and concise way of doing this is by defining a horizon on the allowed lateness within the system, i.e. placing a bound on how late any given record may be (relative to the watermark) for the system to bother processing it; any data that arrives after this horizon is simply dropped. Once you’ve bounded how late individual data may be, you’ve also established precisely how long the state for windows must be kept around: until the watermark exceeds the lateness horizon for the end of the window.

## Task 1. Prepare the environment

As in the prior labs, the first step is to generate data for the pipeline to process. You will open the lab environment and generate the data as before:

### Open the appropriate lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `59abe78904b04d3d` | Provenance: `extracted_page`

- In the terminal in your IDE, run the following commands to change to the directory you will use for this lab:

# Change directory into the lab
cd 7\_Advanced\_Streaming\_Analytics/lab
export BASE\_DIR=$(pwd)

### Install required dependencies

Before you can begin editing the actual pipeline code, you need to ensure you have installed the necessary dependencies.

1. Install the packages you will need to execute your pipeline:

python3 -m pip install -q --upgrade pip setuptools wheel
python3 -m pip install apache-beam[gcp]

2. Ensure that the Dataflow API is enabled:

gcloud services enable dataflow.googleapis.com

### Set up the data environment

# Create GCS buckets and BQ dataset
cd $BASE\_DIR/../../
source create\_streaming\_sinks.sh
# Change to the directory containing the practice version of the code
cd $BASE\_DIR

Click **Check my progress** to verify the objective.
Prepare the environment

## Task 2. Set allowed lateness

1. In the file explorer, navigate to `training-data-analyst/quests/dataflow_python/7_Advanced_Streaming_Analytics/lab` and open the `streaming_minute_traffic_pipeline.py` file.

In Apache Beam, allowed lateness is set using the `allowed_lateness` keyword argument with the `AfterWatermark()` trigger within the `WindowInto` PTransform, as in the example below:

items = p | ...
Windowed\_items = items | beam.WindowInto(beam.window.FixedWindows(60), # 1 minute
trigger=AfterWatermark(),
allowed\_lateness=60\*60\*24) # 1 day

2. To complete this task, examine the windowing transform and allowed lateness defined by the command-line argument `allowed_lateness`. Use your judgment as to what a reasonable value should be and update the command line to reflect the right units.

### Triggers

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `427d90547c404317` | Provenance: `extracted_page`

Pipeline designers also have discretion over when to emit preliminary results. In the previous step we used the AfterWatermark() trigger with a specified allowed lateness. For example, say that the watermark for the end of a window has not yet been reached, but 75% of the expected data has already arrived. In many cases, such a sample can be assumed to be representative, making it worth showing to end users.

`Trigger`s determine at what point during processing time results will be materialized. Each specific output for a window is referred to as a pane of the window. Triggers fire panes when the trigger’s conditions are met. In Apache Beam, those conditions include watermark progress, processing time progress (which will progress uniformly, regardless of how much data has actually arrived), element counts (such as when a certain amount of new data arrives), and data-dependent triggers, like when the end of a file is reached.

A trigger’s conditions may lead it to fire a pane many times. Consequently, it’s also necessary to specify how to accumulate these results. Apache Beam currently supports two accumulation modes, one which accumulates results together and the other which returns only the portions of the result that are new since the last pane fired.

## Task 3. Set a trigger

When you set a windowing function for a `PCollection` by using the `Window` transform, you can also specify a trigger.

You set the trigger(s) for a PCollection by setting the `trigger` keyword argument of your `WindowInto` PTransform. Apache Beam comes with a number of provided triggers:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `3d985c5f9af34ca9` | Provenance: `extracted_page`

- [AfterWatermark](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterWatermark) for firing when the watermark passes a timestamp determined from either the end of the window or the arrival of the first element in a pane.
- [AfterProcessingTime](https://beam.apache.org/releases/pydoc/2.2.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing after some amount of processing time has elapsed (typically since the first element in a pane).
- [AfterCount](https://beam.apache.org/releases/pydoc/2.28.0/apache_beam.transforms.trigger.html#apache_beam.transforms.trigger.AfterCount) for firing when the number of elements in the window reaches a certain count.

This code sample sets a time-based trigger for a PCollection that emits results one minute after the first element in that window has been processed. In the last line of the code sample, we set the window’s accumulation mode by defining the keyword argument `accumulation_mode` to `AccumulationMode.DISCARDING`:

items = p | ...
windowed\_items = items | beam.WindowInto(FixedWindows(60), # 1 minute
trigger=AfterProcessingTime(60),
accumulation\_mode=AccumulationMode.DISCARDING)

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `aca9a9cda1570d05` | Provenance: `extracted_page`

1. To complete this task, add the keyword argument `trigger` to `WindowInto` passing in the `AfterWatermark` trigger. When designing your trigger, keep in mind this use case, in which data is windowed into one-minute windows and data can arrive late. Also, as an argument to the AfterWatermark trigger, add a late trigger for every late element (within the allowed lateness).
   If you are stuck, take a look at the [solution](https://github.com/GoogleCloudPlatform//training-data-analyst/tree/master/quests/dataflow_python/7_Advanced_Streaming_Analytics/solution).
2. Fill out the following `#TODO` near line 113 to set trigger and accumulation mode:

trigger=AfterProcessingTime(120),
accumulation\_mode=AccumulationMode.DISCARDING)

3. Fill out the following `#TODO` near line 119 to set allowed lateness, trigger, and accumulation mode:

trigger=AfterWatermark(late=AfterCount(1)),
allowed\_lateness=int(allowed\_lateness),
accumulation\_mode=AccumulationMode.ACCUMULATING)

## Lab part 2: Dealing with malformed data

Depending on how you set up your `Trigger`, if you were to run the pipeline right now and compare it to the pipeline from the previous lab, you might notice that the new pipeline presents results earlier. It’s also possible that its results might be more accurate, if the heuristics did a poor job of predicting streaming behavior and the allowed lateness is better.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `5c1e1fdcb2b04adb` | Provenance: `extracted_page`

However, while the current pipeline is more robust to lateness, it is still vulnerable to malformed data. If you were to run the pipeline and publish a message containing anything but a well-formed JSON string that could be parsed into a `CommonLog`, the pipeline would generate an error. Although tools like Cloud Logging make it straightforward to read those errors, a better-designed pipeline will store these in a pre-defined location for later inspection.

In this section, you add components to the pipeline that make it both more modular as well as more robust.

## Task 1. Collect malformed data

In order to be more robust to malformed data, the pipeline needs a way of filtering out this data and branching to process it differently. You have already seen one way to introduce a branch into a pipeline: by making one `PCollection` the input the multiple transforms.

This form of branching is powerful. However, there are some use cases where this strategy is inefficient. For example, say you want to create two different subsets of the same `PCollection`. Using the multiple transform method, you would create one filter transform for each subset and apply them both to the original `PCollection`. However, this would process each element twice.

An alternative method for producing a branching pipeline is to have a single transform produce multiple outputs while processing the input `PCollection` one time. In this task, you write a transform that produces multiple outputs, the first of which are the results obtained from well-formed data and second of which are the malformed elements from the original input stream.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `510946d50938d6eb` | Provenance: `extracted_page`

In order to emit multiple results while still creating only a single `PCollection`, Apache Beam uses a class called `TaggedOutput` to key the outputs of the DoFn with multiple (possibly heterogeneous) outputs.

Here is an example of `TaggedOutput` being used to tag different outputs from a DoFn. Those PCollections are then recovered using the `with_outputs()` method and referenced with the tag name specified in the `TaggedOutput`.

class ConvertToCommonLogFn(beam.DoFn):
def process(self, element):
try:
row = json.loads(element.decode('utf-8'))
yield beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))
except:
yield beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))
…
rows = (p | 'ReadFromPubSub' >> beam.io.ReadFromPubSub(input\_topic)
| 'ParseJson' >> beam.ParDo(ConvertToCommonLogFn()).with\_outputs('parsed\_row', 'unparsed\_row')
.with\_output\_types(CommonLog))
(rows.unparsed\_row | …
(rows.parsed\_row | …

To complete this task, declare two TaggedOutput returns in the `ConvertToCommonLogFn` class as above. In the `try` statement, return the parsed row as an instance of the `CommonLog` class, and in the `catch` statement return the unparsed (decoded) row.

1. Fill out the first `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('parsed\_row', CommonLog(\*\*row))

2. Fill out the second `#TODO` in the `ConvertToCommonLogFn` class:

beam.pvalue.TaggedOutput('unparsed\_row', element.decode('utf-8'))

## Task 2. Write malformed data for later analysis

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `c314ef0eb47569d5` | Provenance: `extracted_page`

In order to fix the upstream problem that is producing malformed data, it is important to be able to analyze the malformed data. Doing so requires materializing it somewhere. In this task, you write malformed data to Google Cloud Storage. This pattern is called using dead-letter storage.

In previous labs, you wrote directly from a bounded source (batch) to Cloud Storage using `beam.io.WriteToText()`. However, when writing from an unbounded source (streaming), this approach needs to be modified slightly.

Firstly, upstream of the write transform, you need to use a `Trigger` to specify when, in processing time, to write. Otherwise, if the defaults are left, the write will never take place. By default, every event belongs to the Global Window. When operating in batch, this is fine because the full data set is known at run time. However, with unbounded sources, the full dataset size is unknown and so Global Window panes never fire, as they are never complete.

Because you are using a `Trigger`, you also need to use a `Window`. However, you don’t necessarily need to change the window. In previous labs and tasks, you have used windowing transforms to replace the global window with a window of fixed duration in event time. In this case, which elements are grouped together is not as important as that the results be materialized in a useful manner and at a useful rate.

In the example below, the window fires the Global Window pane after every 10 seconds of processing time but only writes new events:

pcollection | “FireEvery10s” >> WindowInto(FixedWindows(10)
trigger=AfterProcessingTime(10))
accumulation\_mode=AccumulationMode.DISCARDING

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `c6040a3064558619` | Provenance: `extracted_page`

Once you’ve set a Trigger, we will need to change the sink from `beam.io.WriteToText()` (which does not support streaming) to `beam.io.fileio.WriteToFiles()` to perform the writes. When writing downstream of a windowing transform, we specify a number of shards so that writing can be done in parallel:

windowed\_items = p | 'WriteWindowedPCollection' >> fileio.WriteToFiles("gs://path/to/somewhere",
shards=int(num\_shards),
max\_writers\_per\_bundle=0)

1. To complete this task, create a new transform using `rows.unparsed_row` as the input to retrieve the malformed data. Use a processing time trigger of 120 seconds for your fixed window of length 120 seconds with accumulation mode set to `AccumulationMode.DISCARDING`.
2. Fill out the `#TODO` to use `beam.fileio.WriteToFiles` to write out to GCS:

fileio.WriteToFiles(output\_path,shards=1,max\_writers\_per\_bundle=0)

## Task 3. Run your pipeline

To run your pipeline, construct a command resembling the example below. Note that it will need to be modified to reflect the names of any command-line options that you have included:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `8258dc1f8041407a` | Provenance: `extracted_page`

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export ZONE={{{project\_0.startup\_script.lab\_zone|Zone}}}
export BUCKET=gs://${PROJECT\_ID}
export PIPELINE\_FOLDER=${BUCKET}
export RUNNER=DataflowRunner
export PUBSUB\_TOPIC=projects/${PROJECT\_ID}/topics/my\_topic
export WINDOW\_DURATION=60
export ALLOWED\_LATENESS=1
export OUTPUT\_TABLE\_NAME=${PROJECT\_ID}:logs.minute\_traffic
export DEADLETTER\_BUCKET=${BUCKET}
cd $BASE\_DIR
python3 streaming\_minute\_traffic\_pipeline.py \
--project=${PROJECT\_ID} \
--region=${REGION} \
--staging\_location=${PIPELINE\_FOLDER}/staging \
--temp\_location=${PIPELINE\_FOLDER}/temp \
--runner=${RUNNER} \
--input\_topic=${PUBSUB\_TOPIC} \
--window\_duration=${WINDOW\_DURATION} \
--allowed\_lateness=${ALLOWED\_LATENESS} \
--table\_name=${OUTPUT\_TABLE\_NAME} \
--dead\_letter\_bucket=${DEADLETTER\_BUCKET} \
--worker\_disk\_type="compute.googleapis.com/projects/${PROJECT\_ID}/zones/${ZONE}/diskTypes/pd-standard" \
--worker\_machine\_type=e2-standard-2 \
--allow\_unsafe\_triggers \
--setup\_file=./setup.py

The code for this quest includes a script for publishing JSON events using Pub/Sub. To complete this task and start publishing messages, open a **new terminal** side-by-side with your current one and run the following script. It will keep publishing messages until you kill the script. Make sure you are in the `training-data-analyst/quests/dataflow_python` folder.

**Note:** The `true` flag adds late events to the stream.

cd /home/jupyter/training-data-analyst/quests/dataflow\_python/
bash generate\_streaming\_events.sh true

Click **Check my progress** to verify the objective.
Run your pipeline

## Task 4. Test your pipeline

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `68d42b4b419299ae` | Provenance: `extracted_page`

1. On the Google Cloud console title bar, type **Pub/Sub** in the **Search** field, then click **Pub/Sub** in the **Products & Pages** section.
2. Click **Topics**, and then click on the topic `my_topic`.
3. Click on **Messages**.
4. Click **Select a Cloud Pub/Sub Subscription to pull messages from\*** and select the my topic subscription from the dropdown.

**Note:** You may need to click refresh to see the subscription.

5. Click the **Publish Message** button.
6. On the following page, enter a message to be published, and then click **Publish**.

So long as it doesn’t conform perfectly to the `CommonLog` JSON spec, it should arrive in the dead-letter Cloud Storage bucket shortly. You can trace its path through the pipeline by returning to the pipeline monitoring window and clicking on a node in the branch responsible for handling unparsed messages. Once you see an element added to this branch, you can then navigate to Cloud Storage and verify that the message has been written to disk:

export PROJECT\_ID=$(gcloud config get-value project)
export REGION={{{project\_0.startup\_script.lab\_region|Region}}}
export BUCKET=gs://${PROJECT\_ID}
gcloud storage ls $BUCKET/deadletter
gcloud storage cat $BUCKET/deadletter/\*

Click **Check my progress** to verify the objective.
Test your pipeline

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/229/labs/607655
ID: `a02ed68bea361fbb` | Provenance: `extracted_page`

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 48. Quiz 6 - Best Practices (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607656

### [page] Quiz 6 - Best Practices
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607656
ID: `ddd77c7d1e537adb` | Provenance: `extracted_page`

# Quiz 6 - Best Practices

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607656

# Quiz 6 - Best Practices

3 questions

15 minutes

66% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607656/start)

Previous

Next

## 49. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607657

### [page] Best Practices - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607657
ID: `bb728db76f72b577` | Provenance: `extracted_page`

# Best Practices - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607657

Download document

Previous

Next

### [recovered_document] document: 607657
Source: https://www.skills.google/paths/16/course_templates/229/documents/607657
ID: `f4f069c23c9bd335` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Development best practices
●
Retail Application
○
Video Walkthrough
○
Interactive Demo
○
Code Repository
●
Reference
○
Common Use Case Patterns, Part 1
○
Common Use Case Patterns, Part 2

## 50. Dataflow and Beam SQL (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607658, https://www.youtube.com/watch?v=dviDsKFIwjg

### [page] Dataflow SQL and DataFrames - Dataflow and Beam SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607658
ID: `665559c00b2969ee` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Dataflow and Beam SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607658

Previous

Mark as completed
Next

### [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 0.32-122.54s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=0s
ID: `e9bce97dfb9a9f07` | Provenance: `whisper_hq`

Hi again! My name is David Sabat at Inter, and I work as outbound product manager for data analytics at Google Cloud. This module is part of the Dataflow Developing Pipelines course, and we are going to introduce two new APIs to represent your business logic in Veeam, SQL and DataFrames. Let's start with SQL, available in our Dataflow runner and also within the Veeam SDK. You might remember this slide from the schema section, where one of the key takeaways was that by understanding the structure of pipelines records, we can provide much more concise APIs for data processing. Do you remember what API is used by database folks since the 70s? SQL, that's right. Have you ever wondered why? Let's discuss briefly. SQL reduces boilerplate code and is easy to understand by implementing simple SQL statements describing your transformations. It can also automatically optimize the pipeline execution. SQL planners can actually optimize on every execution, probably more so than our handwritten code. And workers are also able to perform further optimizations. SQL is a domain-specific language used in programming and designed for managing data held in a relational database management system. Or more relevant here, for stream processing in a relational data stream management system. The data is accessed through relational algebra, where, for example, projections are used to pick a subset of the columns to query, filters to apply certain conditions to the rows being returned, and finally, apply aggregation via the group by clause. It includes also syntax to operate on nested structures. Okay, don't worry about reading the code here. This is just to show you how verbose it can be to write a join in the Java SDK. You might remember the example that was used to introduce

### [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 122.54-238.94s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=122s
ID: `fa177a727a21183a` | Provenance: `whisper_hq`

schemas in the other section. The important part is to understand what a join is. Fundamentally, this is joining two datasets to obtain one output dataset. Let's now show why Dataflow SQL can help you to implement your data processing pipelines. Again, see the amount of lines of code required to implement a join in the Java SDK without using schemas and SQL. Most of the extra code is required to annotate types, mapping key values, and so on. If we use instead the Scala SDK with SCIO, developed by Spotify and available as open source apache license we can reduce the code verbosity significantly thanks to lambdas and type inference features from scala with sql we are providing the ability to translate the business logic written in sql back to apache being primitives to be executed in our data flow serverless service in a scalable and overall concise way what are we trying to do here. We can see in this slide how these primitives are derived and chained together in a directed acyclic graph to execute our logic. Before we go into detail about Dataflow SQL, let's first distinguish some important components associated with the personas and their user journeys or how they interact with the service. First, a data analyst will typically start interacting with historical data in the BigQuery UI, running SQL statements on historical data to test their hypothesis about what happened right from the past typically reference referred as batch data after testing on historical data they will ideally want to test the same business logic in the form of sql statements over real time this time switching to the data flow sql ui to test the same logic over real time data involves very few changes nice lastly once the data analysis is

### [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 238.94-366.06s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=238s
ID: `84ea91f77bec1e1f` | Provenance: `whisper_hq`

happy with the logic, they will be able to pass those SQL statements to the data engineer, who will be able to implement them with little change in the form of SQL transforms inside the Beam Java SDK. Please note that Beam SQL and Dataflow SQL are effectively identical, but while Beam SQL offers a programmatic interface, Dataflow SQL also offers a UI interface. Let's work through this journey together. First, we begin with the common denominator, which is BIM SQL. It allows a BIM user to query bounded and unbounded P collections with SQL statements, also referred to as querying data in batch and streaming mode. Your SQL query is embedded using SQL transforms, an encapsulation segment of a BIM pipeline similar to P transforms. You can freely mix SQL transforms and other p-transforms in your pipeline if needed, so that's quite handy. It also supports UDF or user-defined functions. Beam SQL includes the following dialects to interpret SQL statements, which we will cover later. Apache Calcite SQL and Google Zeta SQL. Finally, it integrates schema p-collections and also supports windowing when aggregating unbounded data. As mentioned earlier, Beam SQL supports two dialects to understand the relational algebra. The Beam Calcite SQL is a variant of Apache Calcite, a dialect widespread in big data processing, compatible with Apache Flink SQL, for example. Beam Calcite SQL is the default Beam SQL dialect and supports Java UDFs, among other mature features. Beam's Zeta SQL is more compatible with BigQuery, so it's especially useful in pipelines that write to or read from BigQuery tables, for example when using the Dataflow SQL UI writing to BigQuery. Now, let's talk about Dataflow SQL. Dataflow SQL integrates with Apache Beam SQL

### [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 366.06-497.26s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=366s
ID: `c0107ebf485cae1e` | Provenance: `whisper_hq`

and supports a variant of the Zeta SQL query syntax, using SQL transforms in a Dataflow Flex template, but all transparent to you, the user. You can actually write your SQL logic through the UI or gcloud client command line. Zeta SQL provides the same dialect as BigQuery standard SQL. And lastly, it can optionally be used as a long-running batch engine. As you might remember from the personas we described, one of the core use cases for DataFlow SQL is to help data analysts query streaming data using a common language, SQL. A typical use case will select from PubSub, join with the batch data, aggregate some metrics over a particular window, and finally publish to BigQuery or PubSub topic. It's also worth mentioning that the DataFlow SQL is not only restricted to GCP native services like BigQuery or PubSub. We are also planning to integrate with many others like Kafka and Bigtable or HBase. As we described earlier, data analysts can use their existing SQL skills to develop and run streaming pipelines from the BigQuery web UI. You don't need to set up an SDK environment or know how to program in Java or Python. By using the familiar BigQuery UI, one could easily join streams such as PubSub with snapshot datasets. BigQuery tables are an example, but Kafka and Bigtable are also coming soon as already mentioned. You can query your streams at static datasets with SQL by associating schemas with objects such as tables, files, and cloud PubSub topics. You create a job and specify the output location, For example, writing your results into BigQuery tables for analysis and dashboarding. This is just as simple as selecting Dataflow as the execution engine for SQL statements, using the BigQuery web UI and your destination dataset and table.

### [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 498.22-570.66s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=498s
ID: `88065933491d0200` | Provenance: `whisper_hq`

Remember always to ensure the original endpoint, sources, and destination are within the same region if possible. You can directly access the Dataflow UI to monitor the underlying Dataflow job running your query. In case you want to launch Dataflow SQL jobs programmatically, instead of relying on the UI, there is also an option to use the gcloud command tool for authoring jobs through the Dataflow SQL client. The Dataflow SQL interface is integrated with gcloud to give you that capability through your command line interface. Finally, as described in the user journeys, the data engineer will be able to apply the SQL logic implemented by the data analyst within existing pipelines. In this case, note the use of pcollection as a table name. Named tuples can also be accessed by name. And before closing this section, you can see here a simplified version of the Dataflow template being submitted when using the Dataflow SQL UI. Actually, data engineers are free to actually implement a similar template to be able to encapsulate all that logic from the data analyst in a more programmatic and scalable way.

## 51. Windowing in SQL (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607659, https://www.youtube.com/watch?v=UbdLI59r_CA

### [page] Dataflow SQL and DataFrames - Windowing in SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607659
ID: `09a035dde0245c83` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Windowing in SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607659

Previous

Mark as completed
Next

### [video_transcript] Video UbdLI59r_CA
Source: https://www.youtube.com/watch?v=UbdLI59r_CA
Time: 0.32-52.72s | https://www.youtube.com/watch?v=UbdLI59r_CA&t=0s
ID: `5e499c39f387ba6b` | Provenance: `whisper_hq`

Let's move now to see how we can apply streaming concepts like windowing in SQL. We're going to see how we can implement the different types of windows for our aggregations as we stream data. The first one you will remember from previous sections is the tumbling or fixed window. We can see in this query how the tumbled term is included to incorporate that type of windowing. Then for hopping or sliding windows, the same approach can be done using the hop term. in this case, including two different intervals, one defining the length of the window and the other when the new window begins. Lastly, we can see how session windows will be implemented in SQL. In this case, session will be used, including the interval of time that determines when a new session window must be created.

## 52. Beam DataFrames (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607660, https://www.youtube.com/watch?v=LdempJbwwJo

### [page] Dataflow SQL and DataFrames - Beam DataFrames | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607660
ID: `9f74f317c0f238d3` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Beam DataFrames | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607660

Previous

Mark as completed
Next

### [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 0.16-126.2s | https://www.youtube.com/watch?v=LdempJbwwJo&t=0s
ID: `f1a13e47f2a6a8cf` | Provenance: `whisper_hq`

In the last but not least part of this module, let's discover how we can also leverage another API used widely, DataFrames. The Apache Beam Python SDK provides a DataFrame API for working with Pandas-like DataFrame objects. The feature lets you convert a P collection to a DataFrame and then interact with the DataFrame using the standard methods available on the Pandas DataFrame API, like the example in the slides adding up total prices grouped by recipe. The DataFrame API is built on top of the Pandas implementation, and Pandas DataFrame methods are invoked on subsets of the datasets in parallel. The big difference between Beam DataFrames and Pandas DataFrames is that operations are deferred by the Beam API to support the Beam parallel processing model. You can think of Beam DataFrames as a domain-specific language for Beam pipelines, similar to beam sql dataframes is a dsl built into the beam python sdk using this dsl you can create pipelines without referring standard beam constructs like produce and combine per keys the beam dataframe api is intended to provide access to a familiar programming interface within a beam pipeline in some cases the dataframe api can also improve pipeline efficiency by deferring to the highly efficient vectorized Pandas implementation. Let's introduce the first primitive, groupby. The more primitive groupby-key, combine-per-key, and tuple-combine-fn are significantly more verbose and less intuitive. You've already seen some examples of this when we cover schemas with the Java SDK. A group-by operation involves some combination of splitting the object, applying a function, and combining the results. These can be used to group large amounts of data and compute operations on these groups

### [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 126.2-250.4s | https://www.youtube.com/watch?v=LdempJbwwJo&t=126s
ID: `eb053b6571d1638d` | Provenance: `whisper_hq`

using an arbitrary expression like the example above, producing the expected results. It's also possible to use the DataFrame API by passing a function to DataFrameTransform. DataFrameTransform is similar to SQLTransform from the Beam SQL DSL that we introduced before. Where SQLTransform translates a SQL query to a PTransform, a DataFrameTransform is a PTransform that applies a function that takes and returns DataFrames. A DataFrameTransform can be particularly useful if you have a standalone function that can be called both on BIM and on ordinary Pandas data frames. DataFrameTransform can accept and return multiple P-collections by name and by keyword, as shown in the following examples. This last slide demonstrates how simple it is to convert P-collections to BIM data frames and vice versa. data frames are deferred, like the rest of the BIM API, as a result, there are some limitations on what you can do with BIM data frames, compared to the standard Pandas implementation. Again, because all operations are deferred, the result of a given operation might not be available for control flow or interactive visualizations. For example, you can compute some but you can't branch on the result result columns must be computable without access to data for example you can't use transpose also p collections in beam are inherently unordered so pandas operations that are sensitive to the ordering of rows are unsupported for example order-sensitive operations such as shift, commmax, commune, head, and tail are not supported. With BIM data frames, computation doesn't take place until the pipeline runs. Before that, only the shape or schema of the result is known, meaning that you can work with

### [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 250.4-290.72s | https://www.youtube.com/watch?v=LdempJbwwJo&t=250s
ID: `4d0042bc9af8490e` | Provenance: `whisper_hq`

the names and types of the columns, but not the result data itself. Here we can see the hello world example in data processing, counting words. We first need to map the source data to a schema to be able to see these more expressive APIs. We then need to convert to DataFrame before we can apply a groupBy function to aggregate the sum by word to obtain the word count. And lastly, like in Pandas DataFrame, we can directly save the results with with the toCSB method. Finally, data frames can also be converted back to schema P collections.

## 53. Quiz 7 - Dataflow SQL & DataFrames (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607661

### [page] Quiz 7 - Dataflow SQL & DataFrames
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607661
ID: `375995fcdbbd17d7` | Provenance: `extracted_page`

# Quiz 7 - Dataflow SQL & DataFrames

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607661

# Quiz 7 - Dataflow SQL & DataFrames

2 questions

10 minutes

50% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607661/start)

Previous

Next

## 54. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607662

### [page] Dataflow SQL and DataFrames - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607662
ID: `884bd1b1b99bc343` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607662

Download document

Previous

Next

### [recovered_document] document: 607662
Source: https://www.skills.google/paths/16/course_templates/229/documents/607662
ID: `e7c176ad3e757b32` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Reference
○
Using Dataﬂow SQL
○
Beam DataFrames

## 55. Beam Notebooks (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607663, https://www.youtube.com/watch?v=lR4iLBWzh84

### [page] Beam Notebooks - Beam Notebooks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607663
ID: `4534c2a1500291dd` | Provenance: `extracted_page`

# Beam Notebooks - Beam Notebooks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607663

Previous

Mark as completed
Next

### [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 0.56-121.2s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=0s
ID: `3d5cbbe7c07929a8` | Provenance: `whisper_hq`

Hi, my name is Reza Rokni and I'm a Google Cloud Developer Advocate for Google Cloud Dataflow and today as we can see on the agenda we're going to be looking at Beam Notebooks and running them on the Dataflow service. If we think about the way that we would normally develop a Apache Beam pipeline, the SDK allows us to declaratively describe the pipeline that we would like the service to run as we can see in this example here with the store sales and the online sales which comes and describes a direct-to-day cyclic graph of computation, a DAG. Once we've done this, we actually submit it to the service, and the service goes ahead and runs that pipeline for us. This is fantastic for production use cases because it allows the runner to be able to do fancy optimizations like data flow fusion, where it can collapse stages together and make it very efficient for the processing that's going to happen. however it's not the best experience when you're first developing your pipeline because we often get into this write submit job read waiting for logs waiting for print statements this is especially true when we're still exploring our data where we would not only like access to the data as we process it but access to the data as our transforms are transforming that data now with apache beam we do have the interactive runner that's available and the interactive runner allows us to be able to get access to the pipeline so specifically it gives us access to the intermediate results that are available from our transformations allowing us to do exploration and the next stages of our development importantly as you would expect with apache beam the interactive runner also works with batch and stream sources so we no longer have to mock out

### [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 121.2-232.04s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=121s
ID: `0ea4ff70a73cd3f4` | Provenance: `whisper_hq`

our objects as we're doing our development we can actually when needed run directly against the the real data even if that source is unbounded and and in stream so um going on to the uh you know how we get to run this we'll look at the the beam notebooks and um on this slide you actually see the various steps we need to take with the data flow service ui to be able to set up a notebook environment so we start the data flow notebooks that gives us access to creating new instances and the nice thing there is that once a new instance has been created which is the host for our notebooks all the libraries and things that we need for be more ready in place so we can immediately start doing our development the notebooks environment also comes with some ready-made examples which are great for exploration and learning but also very useful for code snippets specifically we'll talk a little bit more about one of the examples the word count example and we won't reproduce it completely in in this session that's for you to hopefully do once you start exploring the notebooks directly but just to take a few snippets and some of the options that will be available when you do start making use of the notebooks so in this slide we can actually see some of the transformations in that word count example first we need to read from our unbounded source which we do with read from PubSub this puts it into the words P collection we then apply a fixed window to those elements a fixed window of 10 seconds this puts it into the window words P collection and finally we do a count now if we were doing this without the interactive runner at this point we'd have the fourth transform we'd do some logging or turn it convert it to a sync where we can then look at the data but because we are using

### [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 232.04-351.32s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=232s
ID: `e542b50b37590f51` | Provenance: `whisper_hq`

the interactive runner we can access intermediate results however we do need a way to tell the system when to stop reading from this unbounded source of information and the way that we do that is with a couple of options from the interactive runner which is the ib options either recording duration to be said or recording size limit. The duration gives a fixed amount of time for the interactive runner to record data and the recording size limit gives us a fixed amount of bytes to read. The latter is very useful when you're working with a real stream of information where you might have a very large volume of data and you don't want all of that to be put into your notebook as you're doing the experimentation. The other important factor is that we have the option to actually reuse the stream of information that we've gathered or to get fresh data. So the reuse is useful because then as we're exploring data and manipulating it, we're working with the same data set. In terms of looking at those p-collections and looking at that intermediate result ib.show allows us to visually see the information as we can see in this slide example here the option include window info will also give us some extra metadata about each element for example the event time and the window that that data belongs to visualization is obviously very useful but we also then want to be able to use this data and manipulate it directly within our code and for that we can use ib collect which allows us to then output this into a pandas data frame which then we can do our manipulation against if we wanted to actually do further visualization of data with graphs etc the notebook comes in built with a feature via ib.show which is to set visualize data to true this gives us access to

### [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 351.32-426.92s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=351s
ID: `a8afaa6098ad45a9` | Provenance: `whisper_hq`

the the ui that you're seeing here and you can do various visual exploration of of the information with these core primitives we can now start getting out of that right submit to service life cycle when we are dealing with our data but obviously once we complete our development we then want to be able to submit the the the job to the service and we want to do that with as little as code as possible so finally in terms of going from development to production um there's very little we actually need to do with the code because at the end of the day we're just writing uh beam sdk code for this whole process we just need to enable uh running on the service by importing the data flow runner by providing options through pipeline options for example the project and the the staging directory etc and then we just do a runner done run pipeline which will submit that job to the service so hopefully with this you've had a nice overview of um what will be available when we when you start working with the notebooks and thank you

## 56. Quiz 8 - Beam Notebooks (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/229/quizzes/607664

### [page] Quiz 8 - Beam Notebooks
Source: https://www.skills.google/paths/16/course_templates/229/quizzes/607664
ID: `7b8a919f6a211768` | Provenance: `extracted_page`

# Quiz 8 - Beam Notebooks

Origen: https://www.skills.google/paths/16/course_templates/229/quizzes/607664

# Quiz 8 - Beam Notebooks

2 questions

10 minutes

50% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_sessions/46967652/quizzes/607664/start)

Previous

Next

## 57. Module Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/229/documents/607665

### [page] Beam Notebooks - Module Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/documents/607665
ID: `87cc7ae288c80236` | Provenance: `extracted_page`

# Beam Notebooks - Module Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/documents/607665

Download document

Previous

Next

### [recovered_document] document: 607665
Source: https://www.skills.google/paths/16/course_templates/229/documents/607665
ID: `f4d139a282a733cb` | Provenance: `recovered_local_resource`

## Page 1

Below are some additional resources related to the
topics covered in this module
●
Reference
○
Developing with Apache Beam Notebooks

## 58. Course Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/229/video/607666, https://www.youtube.com/watch?v=gm8reExV_Vo

### [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607666
ID: `645ad8a116da4384` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607666

Previous

Mark as completed
Next

### [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 0.34-114.2s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=0s
ID: `5657d615f4dd847b` | Provenance: `whisper_hq`

You've reached the end of the Developing Pipelines with Dataflow course. Let's do a brief recap of what we've covered. We started by reviewing core Apache Beam concepts, defining key terms like pipelines, P-collections, P-transforms, and runners. We also covered utility transforms like par-do, grouped by key and flatten, and concluded with the breakdown of the lifecycle of a do-fun. We can put these pieces together to build basic Beam pipelines. We looked at how Windows, watermarks, and triggers work together to deal with streaming data. With the flexibility of the Beam model, you can decide how your pipeline emits results and manages late arriving data. These concepts can help you translate your business logic into a streaming pipeline that will deliver real-time insights for your applications and end users. Dataflow jobs read from sources and write to syncs. And we covered a wide range of IOs available to you through the Beam SDK, from TextIO and FileIO for text and file sets respectively to Google Cloud IOs like BigQuery, PubSub, and Bigtable. We also covered popular open source connectors like KafkaIO and Avro. These sources and syncs almost all have their own nuances. So it's important to reference the documentation to review what tuning parameters are available to you for your use case. Your organization might also need to build their own connectors for proprietary IOs. With splittable do funds, you can write your own source that leverages the utilization benefits of distributed processing to maximize throughput. Schemas help express the structure of your data in the language of Beam, making your code easier to manage and more efficient to run. State and timers provide a way for developers to manage per-key state, which gives a more fine-grained

### [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 114.2-226.12s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=114s
ID: `f5982c0fcc4d249d` | Provenance: `whisper_hq`

control over aggregations. By manipulating the state of in-flight data and controlling when data is processed using timers, you can effectively enable any use case you can imagine, no longer limited by the limitations of Pardue and grouped by keys. We combine all of these building blocks in the Beam SDK to develop pipelines that are executed on the Dataflow service. We share a number of best practices based on years of experience working with data engineers across a wide range of use cases. Some of the highlights include implementing a dead letter queue, which can ensure that your pipeline does not stall indefinitely if it encounters corrupted input data, devising an error handling strategy for your due funds, handle JSON data using Beam's built-in JSON utility transforms, batch calls to external APIs so you don't disrupt external services, and employing various pipeline optimization techniques that are discussed in more details in the module. We explore an alternative way to launch Dataflow pipelines using SQL. Dataflow SQL provides an interface integrated into the BigQuery UI to select your sources, write a SQL statement with streaming extensions that describe your windowing logic, then write to a BigQuery table for further analysis. However, if you want to invoke Dataflow jobs via SQL programmatically, we also offer a command line interface to do just that. If you want to integrate SQL into your handcrafted Beam pipeline, you can do that with Beam SQL. We introduced Beam DataFrames, which allows you to convert a P collection to a DataFrame and interact with it using the standard methods available in the popular Pandas DataFrame API. If you are a Python developer or data scientist, this API can offer a familiar entry point into Beam

### [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 226.12-291.9s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=226s
ID: `9eaef5a4e9ed2681` | Provenance: `whisper_hq`

In Dataflow, that looks like your existing toolkit. We finished the course by covering Beam Notebooks, which merges the Beam Python SDK with the JupyterLab interface, enabling a completely different way of authoring Beam pipelines. The interactive runner that is deployed on Beam Notebooks allow you to inspect an intermediate P collection so that you can validate your transformations before you launch your pipeline onto the Dataflow service. Beam Notebooks also contain source recording features that allow developers to prototype streaming pipelines that read from unbounded data sources. A Beam Notebook VM can be launched directly from the console UI. If you're just starting with the Python SDK, the Beam Notebook is the place to start. It comes preloaded with several tutorials and walkthroughs of the SDK, offering a learning path that is available in no other SDK. In summary, Apache Beam and Dataflow offers a compelling platform for all your data processing needs and without the fear of vendor lock-in. We're excited to see what applications you build with the concepts from this course.

## 99. Your Next Steps (`badge`)
Sources: https://www.skills.google/paths/16/course_templates/229/badge

### [page] Your Next Steps
Source: https://www.skills.google/paths/16/course_templates/229/badge
ID: `7f1751e70be1f93b` | Provenance: `extracted_page`

# Your Next Steps

Origen: https://www.skills.google/paths/16/course_templates/229/badge

## Your Next Steps

You've completed Serverless Data Processing with Dataflow: Develop Pipelines!

Previous

Next

## 99. Google Cloud Learning | Evaluation (`survey`)
Sources: https://www.skills.google/paths/16/course_templates/229/course_surveys/0

### [page] Google Cloud Learning | Evaluation
Source: https://www.skills.google/paths/16/course_templates/229/course_surveys/0
ID: `aaad5f56eb500f30` | Provenance: `extracted_page`

# Google Cloud Learning | Evaluation

Origen: https://www.skills.google/paths/16/course_templates/229/course_surveys/0

# Google Cloud Learning | Evaluation

Started: Tue Nov 3 21:05:11 2026

---

Previous

Next

