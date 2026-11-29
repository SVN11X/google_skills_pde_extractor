# 03. Introduction to Data Engineering on Google Cloud

- Path: `16` | Module ID: `course_templates_1157`
- Submodules: 59 | Total chunks: 166

## Tabla de contenidos

- 00. Introduction to Data Engineering on Google Cloud (`overview`, 1 chunks)
- 01. Course Introduction (`video`, 2 chunks)
- 02. Module Introduction (`video`, 2 chunks)
- 03. The Role of a Data Engineer (`video`, 2 chunks)
- 04. Data Sources Versus Data Sinks (`video`, 2 chunks)
- 05. Data Formats (`video`, 2 chunks)
- 06. Storage Solution Options on Google Cloud (`video`, 4 chunks)
- 07. Metadata Management Options on Google Cloud (`video`, 2 chunks)
- 08. Sharing Datasets using Analytics Hub (`video`, 2 chunks)
- 09. Lab Intro: Loading Data into BigQuery (`video`, 2 chunks)
- 10. Loading data into BigQuery (`lab`, 5 chunks)
- 11. Quiz (`quiz`, 1 chunks)
- 12. Module Introduction (`video`, 2 chunks)
- 13. Replication and Migration Architecture (`video`, 2 chunks)
- 14. The gcloud Command Line Tool (`video`, 2 chunks)
- 15. Moving Datasets (`video`, 2 chunks)
- 16. Datastream (`video`, 4 chunks)
- 17. Lab Intro: Datastream: PostgreSQL Replication to BigQuery (`video`, 2 chunks)
- 18. Datastream: PostgreSQL Replication to BigQuery (`lab`, 9 chunks)
- 19. Quiz (`quiz`, 1 chunks)
- 20. Module Introduction (`video`, 2 chunks)
- 21. Extract and Load Architecture (`video`, 2 chunks)
- 22. The bq Command Line Tool (`video`, 2 chunks)
- 23. BigQuery Data Transfer Service (`video`, 2 chunks)
- 24. Lakehouse for Apache Iceberg (`video`, 4 chunks)
- 25. Lab Intro: Lakehouse: Qwik Start (`video`, 2 chunks)
- 26. Lakehouse: Qwik Start (`lab`, 13 chunks)
- 27. Quiz (`quiz`, 1 chunks)
- 28. Module Introduction (`video`, 2 chunks)
- 29. Extract, Load, and Transform (ELT) Architecture (`video`, 2 chunks)
- 30. SQL Scripting and Scheduling with BigQuery (`video`, 3 chunks)
- 31. Dataform (`video`, 4 chunks)
- 32. Lab Intro: Create and Execute a SQL Workflow in Dataform (`video`, 2 chunks)
- 33. Create and execute a SQL workflow in Dataform (`lab`, 6 chunks)
- 34. Quiz (`quiz`, 1 chunks)
- 35. Module Introduction (`video`, 2 chunks)
- 36. Extract, Transform, and Load (ETL) Architecture (`video`, 2 chunks)
- 37. Google Cloud GUI Tools for ETL Data Pipelines (`video`, 2 chunks)
- 38. Batch Data Processing Using Managed Service for Apache Spark (`video`, 4 chunks)
- 39. Lab Intro: Use Serverless for Apache Spark to Load BigQuery (`video`, 2 chunks)
- 40. Use Serverless for Apache Spark to Load BigQuery (`lab`, 7 chunks)
- 41. Streaming Data Processing Options (`video`, 3 chunks)
- 42. Bigtable and Data Pipelines (`video`, 2 chunks)
- 43. Lab Intro: Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow (`video`, 2 chunks)
- 44. Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow (`lab`, 10 chunks)
- 45. Quiz (`quiz`, 1 chunks)
- 46. Module Introduction (`video`, 2 chunks)
- 47. Automation Patterns and Options for Pipelines (`video`, 2 chunks)
- 48. Cloud Scheduler and Workflows (`video`, 2 chunks)
- 49. Managed Service for Apache Airflow (`video`, 2 chunks)
- 50. Cloud Run Functions (`video`, 2 chunks)
- 51. Eventarc (`video`, 2 chunks)
- 52. Lab Intro: Use Cloud Run Functions to Load BigQuery (`video`, 2 chunks)
- 53. Use Cloud Run Functions to Load BigQuery (`lab`, 9 chunks)
- 54. Quiz (`quiz`, 1 chunks)
- 55. Course Summary (`video`, 2 chunks)
- 56. Course Resources (`document`, 2 chunks)
- 99. Progress (`badge`, 1 chunks)
- 99. Progress (`lab`, 1 chunks)

## 00. Introduction to Data Engineering on Google Cloud (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/1157

### [page] Introduction to Data Engineering on Google Cloud
Source: https://www.skills.google/paths/16/course_templates/1157
ID: `fc7d09503137afee` | Provenance: `extracted_page`

# Introduction to Data Engineering on Google Cloud

Origen: https://www.skills.google/paths/16/course_templates/1157

Course

# Introduction to Data Engineering on Google Cloud

9 hours 30 minutes

Introductory

Updated about 2 months ago

Start

150

In this course, you learn about data engineering on Google Cloud, the roles and responsibilities of data engineers, and how those map to offerings provided by Google Cloud. You also learn about ways to address data engineering challenges.

Earn a badge today!

## 01. Course Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650769, https://www.youtube.com/watch?v=stj830n-1uE

### [page] Course Introduction - Course Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650769
ID: `24e17c79f64983c5` | Provenance: `extracted_page`

# Course Introduction - Course Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650769

Previous

Mark as completed
Next

### [video_transcript] Video stj830n-1uE
Source: https://www.youtube.com/watch?v=stj830n-1uE
Time: 0.32-114.6s | https://www.youtube.com/watch?v=stj830n-1uE&t=0s
ID: `81bdf1a3cbb4a394` | Provenance: `whisper_hq`

Hello and welcome to Introduction to Data Engineering on Google Cloud. Whether you already work in data engineering and want to learn how to be successful on Google Cloud, or you are looking to progress in your career, this course will help you get started. Through a series of lectures, quizzes, and hands-on labs, you'll learn the fundamentals of data engineering on Google Cloud. This course was designed for data engineers or anyone interested in preparing and storing data assets for further usage in their organization. This involves using tools such as, but not limited to, Dataflow, Managed Service for Apache Spark, Managed Service for Apache Airflow, BigQuery, Bigtable, and Datastream. In this course, you'll learn about the duties and responsibilities of a data engineer. Identify data engineering tasks and core components used on Google Cloud to accomplish those tasks. Understand how to create and deploy data pipelines of varying patterns on Google Cloud and identify and utilize various automation techniques on Google Cloud to complete data engineering tasks. The course is divided into six modules designed to address the learning objectives. First, you look at data engineering tasks and components on Google Cloud. Next, you explore data replication and migration. Then, you explore each of the three main data pipeline patterns, extract and load, extract, load, and transform, and extract, transform, and load. You conclude the course by examining automation techniques important to a data engineer.

## 02. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650770, https://www.youtube.com/watch?v=5kVLyGh5Q7Y

### [page] Data Engineering Tasks and Components - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650770
ID: `e930a4f444330cf7` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650770

Previous

Mark as completed
Next

### [video_transcript] Video 5kVLyGh5Q7Y
Source: https://www.youtube.com/watch?v=5kVLyGh5Q7Y
Time: 2.48-34.48s | https://www.youtube.com/watch?v=5kVLyGh5Q7Y&t=2s
ID: `833ba385c119a798` | Provenance: `whisper_hq`

In this module, first you learn about the role of a data engineer. Second, we will cover the differences between a data source and a data sink. Then we will review different types of data formats that a data engineer will encounter. The next topic addresses the options for storing data on Google Cloud. Then we cover the choices available for metadata management. Finally, we will look at the features of Analytics Hub that allow you to easily share data sets both within and outside your organization.

## 03. The Role of a Data Engineer (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650771, https://www.youtube.com/watch?v=_eDiJIoP430

### [page] Data Engineering Tasks and Components - The Role of a Data Engineer | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650771
ID: `bd82da643713a598` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - The Role of a Data Engineer | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650771

Previous

Mark as completed
Next

### [video_transcript] Video _eDiJIoP430
Source: https://www.youtube.com/watch?v=_eDiJIoP430
Time: 0.0-87.82s | https://www.youtube.com/watch?v=_eDiJIoP430&t=0s
ID: `0be5df724dbe755b` | Provenance: `whisper_hq`

Let's start by discussing the role of a data engineer. What does a data engineer do? At a basic level, a data engineer builds data pipelines. Why does the data engineer build data pipelines? Because they want to get their data into a place, such as a dashboard or report or machine learning model, from where the business can make data-driven decisions. The data has to be in a usable condition so that someone can use this data to make decisions. Many times, the raw data is, by itself, not very useful. Once data becomes useful, the data engineer will often apply updates or transformations to add new value to the data. Of course, new data environments require data management practices to ensure currency and accuracy. Finally, data engineers create processes and operations to move data usage into production settings. In the most basic sense, a data engineer moves data from data sources to data sinks in four stages, replicate and migrate, ingest, transform, and store. The replicate and migrate stage of a data pipeline focuses on the tools and options to bring data from external or internal systems into Google Cloud for further refinement. There are a wide variety of tools and options at your disposal. They will be covered in more detail throughout this course.

## 04. Data Sources Versus Data Sinks (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650772, https://www.youtube.com/watch?v=lrzednWGMmM

### [page] Data Engineering Tasks and Components - Data Sources Versus Data Sinks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650772
ID: `8d1c9f9a99d2b65c` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Data Sources Versus Data Sinks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650772

Previous

Mark as completed
Next

### [video_transcript] Video lrzednWGMmM
Source: https://www.youtube.com/watch?v=lrzednWGMmM
Time: 2.93-106.73s | https://www.youtube.com/watch?v=lrzednWGMmM&t=2s
ID: `1a1ca256ac0f60ae` | Provenance: `whisper_hq`

The ingest stage of a data pipeline is the point where data becomes a data source and is available for usage downstream. Think of a data source as the starting point of your data journey. It is raw, unprocessed data waiting to be transformed into valuable insights. Any system, application, or platform that creates, stores, or shares data can be considered a data source. Two examples of Google Cloud products used in the InGIS phase are Cloud Storage, a data lake holding various types of data sources and PubSub, an asynchronous messaging system delivering data from external systems. The transform stage of a data pipeline represents action taken on a data source to adjust, modify, join, or customize a data source so that it matches a specific downstream data or reporting requirement. There are three main transformation patterns, extract and load, extract, load, and transform, and extract, transform, and load. You explore each of these patterns in their own modules later in the course. The store stage of a data pipeline represents the last step, when we deposit data in its final form. A data sink is the final stop in the data journey. That's where processed and transformed data is stored for future use, analysis, and decision making. Think of it as the reservoir at the end of the river where valuable information is collected and readily available. Two examples of Google Cloud products used in the store phase are BigQuery, a serverless Data Warehouse, and Bigtable, a highly scalable NoSQL database.

## 05. Data Formats (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650773, https://www.youtube.com/watch?v=d-2qu9MLLrU

### [page] Data Engineering Tasks and Components - Data Formats | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650773
ID: `5a785f9b5a59feef` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Data Formats | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650773

Previous

Mark as completed
Next

### [video_transcript] Video d-2qu9MLLrU
Source: https://www.youtube.com/watch?v=d-2qu9MLLrU
Time: 2.93-62.91s | https://www.youtube.com/watch?v=d-2qu9MLLrU&t=2s
ID: `4aef31723aad01ab` | Provenance: `whisper_hq`

Data exists in two primary formats, unstructured and structured. Unstructured data is information stored in a non-tabular form such as documents, images, and audio files. Unstructured data is usually suited for cloud storage, but BigQuery also offers the capability to store unstructured data via object tables. There is also structured data, which represents information stored in tables, rows, and columns. Thank you.

## 06. Storage Solution Options on Google Cloud (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650774, https://www.youtube.com/watch?v=LcqUkhOS9Ak

### [page] Data Engineering Tasks and Components - Storage Solution Options on Google Cloud | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650774
ID: `2f0dd28235120f01` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Storage Solution Options on Google Cloud | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650774

Previous

Mark as completed
Next

### [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 2.19-128.69s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=2s
ID: `523f16031317548b` | Provenance: `whisper_hq`

There are several key products on Google Cloud that are used by data engineers. One main product is cloud storage. Unstructured data is usually well suited to be stored in cloud storage. Within cloud storage, objects are accessed by using HTTP requests, including range gets to retrieve portions of the data. The only key is the object name. There is object metadata, but the object itself is treated as unstructured bytes. The scale of the system allows for serving large static content and accepting user-uploaded content including videos, photos, and files. Objects can be up to 5 terabytes each. Cloud Storage is built for availability, durability, scalability, and consistency. It's an ideal solution for hosting static websites and storing images, videos, objects and blobs, and any unstructured data. storage has four primary storage classes standard storage near line storage cold line storage and archive storage the classes are differentiated by the expected period of object access you have a full range of cost-effective storage services for structured data to choose from when developing with Google cloud no one-size-fits-all and your choice of storage and database solutions will depend on your application and workload. Cloud SQL is Google Cloud's managed relational database service. AlloyDB is a fully managed, high-performance, post-press SQL database service from Google Cloud. Spanner is Google Cloud's fully managed relational database service that offers both strong consistency and horizontal scalability. Firestore is a fast, fully managed, serverless, no-SQL document database built for automatic scaling high performance and ease of application development big query is a fully managed serverless enterprise data warehouse for analytics big table is a

### [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 128.69-260.18s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=128s
ID: `18e15aa2f9fde2e3` | Provenance: `whisper_hq`

high performance no sequel database service big table is built for fast key value lookup and supports consistent sub 10 millisecond latency the two key concepts in data engineering are that of the data lake and the data warehouse a data lake is a vast repository for storing raw unprocessed data in various formats including unstructured semi-structured and structured it serves as a centralized storage solution for diverse data types enabling flexible use cases like data science applications and business decision making a data warehouse is a structured repository designed for storing pre-processed and aggregated data from multiple sources. Primarily used for long-term business analysis, it enables efficient querying and reporting for informed decision-making. Data warehouses often operate as standalone systems, independent of other data storage solutions. BigQuery is a fully managed, serverless enterprise data warehouse for analytics. BigQuery has built-in features like machine learning, geospatial analysis, and business intelligence. BigQuery can scan terabytes in seconds and petabytes in minutes. BigQuery is a great solution for online analytical processing or OLAP workloads for big data exploration and processing. BigQuery is also well-suited for reporting with business intelligence tools. BigQuery has several easy-to-use options for accessing data. The first is via the Google Cloud Console SQL editor. The second is via the BQ command line tool, which is part of the Google Cloud SDK. The last is via a robust REST API, which supports calls in seven programming languages. BigQuery organizes data tables into units called datasets. These datasets are scoped to your Google Cloud project. When you reference a table from the command line in SQL queries or in code, you refer

### [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 260.18-277.98s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=260s
ID: `8becdf144cc8322e` | Provenance: `whisper_hq`

to it by using the construct, project dataset table. Access control is through IAN and is at the dataset table, view, or column level. In order to query data in a table or view, you need at least read permissions on the table or view.

## 07. Metadata Management Options on Google Cloud (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650775, https://www.youtube.com/watch?v=eBqhzzE7-1w

### [page] Data Engineering Tasks and Components - Metadata Management Options on Google Cloud | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650775
ID: `345db29c046c2a4e` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Metadata Management Options on Google Cloud | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650775

Previous

Mark as completed
Next

### [video_transcript] Video eBqhzzE7-1w
Source: https://www.youtube.com/watch?v=eBqhzzE7-1w
Time: 0.4-78.93s | https://www.youtube.com/watch?v=eBqhzzE7-1w&t=0s
ID: `eb53e0be3720c8ab` | Provenance: `whisper_hq`

Metadata is a key element to making data more manageable and useful across an organization. Knowledge Catalog is a comprehensive data management solution that allows you to centrally discover, manage, monitor, and govern distributed data across your organization. With Knowledge Catalog, you can break down data silos, centralize security and governance while enabling distributed ownership, and easily search and discover data based on business context. Knowledge Catalog also offers built-in data intelligence, support for open source tools, and a robust partner ecosystem, helping you to trust your data and accelerate time to insights. Knowledge Catalog lets you standardize and unify metadata, security policies, governance, classification, and data lifecycle management across this distributed data. A common use case is when your data is accessible only to data engineers and is later refined and made available to data scientists and analysts. In this case, you can set up a lake to have the following. A raw zone for the data, which is accessed by data engineers and data scientists. And a curated zone for the data, which is accessed by all users.

## 08. Sharing Datasets using Analytics Hub (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650776, https://www.youtube.com/watch?v=K9_S0iYQxq0

### [page] Data Engineering Tasks and Components - Sharing Datasets using Analytics Hub | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650776
ID: `ff920edbdfdb7306` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Sharing Datasets using Analytics Hub | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650776

Previous

Mark as completed
Next

### [video_transcript] Video K9_S0iYQxq0
Source: https://www.youtube.com/watch?v=K9_S0iYQxq0
Time: 2.22-63.8s | https://www.youtube.com/watch?v=K9_S0iYQxq0&t=2s
ID: `76f22eb34d48fee9` | Provenance: `whisper_hq`

Sharing data is challenging, especially outside of your organization. You need to consider security and permissions, destination options for data pipelines, data freshness and accuracy, and finally, usage monitoring. Analytics Hub was created to meet these data sharing challenges. Analytics Hub helps organizations unlock the value of data sharing, leading to new insights and business value. With Analytics Hub, you create a rich data ecosystem by publishing and subscribing to analytics ready data sets because data is shared in place data providers are able to control and monitor how their data is being used analytics hub provides a self-service way to access valuable and trusted data assets including data provided by google finally analytics hub provides an opportunity to monetize data assets. Analytics Hub removes the tasks of building the infrastructure required for monetization.

## 09. Lab Intro: Loading Data into BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650777, https://www.youtube.com/watch?v=4VjEt6reSis

### [page] Data Engineering Tasks and Components - Lab Intro: Loading Data into BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650777
ID: `82f5ba6242b929b9` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Lab Intro: Loading Data into BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650777

Previous

Mark as completed
Next

### [video_transcript] Video 4VjEt6reSis
Source: https://www.youtube.com/watch?v=4VjEt6reSis
Time: 0.27-19.55s | https://www.youtube.com/watch?v=4VjEt6reSis&t=0s
ID: `0d6333ba49f09ac7` | Provenance: `whisper_hq`

In this lab, you practice loading data into BigQuery. The primary objective of this lab is to load data into BigQuery using both the command line interface and the Google Cloud Console. You also experience loading several data sets into BigQuery and using the Data Description Language, or DVL.

## 10. Loading data into BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650778

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650778
ID: `4adfcf459406f8d8` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650778

#### Checkpoints

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

Creating a dataset to store new tables

Check my progress

/ 10

Ingest a new Dataset from a CSV

Check my progress

/ 10

Ingest a dataset from google cloud storage

Check my progress

/ 10

Create tables from other tables with DDL

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[BigQuery](http://bigquery.cloud.google.com/) is Google's fully managed, NoOps, low cost analytics database. With BigQuery you can query terabytes and terabytes of data without having any infrastructure to manage or needing a database administrator. BigQuery uses SQL and can take advantage of the pay-as-you-go model. BigQuery allows you to focus on analyzing data to find meaningful insights.

In this lab you will ingest subsets of the NYC taxi trips data into tables inside of BigQuery.

### What you'll learn

- Loading data into BigQuery from various sources
- Loading data into BigQuery using the CLI and Console
- Using DDL to create tables

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650778
ID: `8f319ee252ea94c0` | Provenance: `extracted_page`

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

### Open BigQuery Console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and lists UI updates.

2. Click **Done**.

## Task 1. Create a new dataset to store tables

1. To create a dataset, click on the **View actions** icon (the three vertical dots) next to your project ID and select **Create dataset**.
2. Next, name your Dataset ID **nyctaxi** and leave all other options at their default values, and then click **Create dataset**.

You'll now see the nyctaxi dataset under your project name.

Click **Check my progress** to verify the objective.
Creating a dataset to store new tables

## Task 2. Ingest a new dataset from a CSV

In this section, you will load a local CSV into a BigQuery table.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650778
ID: `e41b1ae9684a4ca5` | Provenance: `extracted_page`

1. Download a subset of the NYC taxi 2018 trips data locally onto your computer from [this link](https://storage.googleapis.com/cloud-training/OCBL013/nyc_tlc_yellow_trips_2018_subset_1.csv).
2. In the BigQuery Console, Select the **nyctaxi** dataset then click **Create Table**

**Specify the below table options**:

**Source**:

- Create table from: **Upload**
- Choose File: **select the file you downloaded locally earlier**
- File format: **CSV**

**Destination**:

- Table name: **2018trips**
  Leave all other settings at default.

**Schema**:

- Check **Auto Detect** (**tip**: Not seeing the checkbox? Ensure the file format is CSV and not Avro)

**Advanced Options**

- Leave at default values

Click **Create Table**.

3. You should now see the **2018trips** table below the nyctaxi dataset.

Select the 2018trips table and view **details**:

4. Select **Preview** and confirm all columns have been loaded (sampled below):

You have successfully loaded a CSV file into a new BigQuery table.

### Running SQL Queries

Next, practice with a basic query on the 2018trips table.

1. In the Query Editor, write a query to list the top 5 most expensive trips of the year:

#standardSQL
SELECT
\*
FROM
nyctaxi.2018trips
ORDER BY
fare\_amount DESC
LIMIT 5

Click **Check my progress** to verify the objective.
Ingest a new Dataset from a CSV

## Task 3. Ingest a new dataset from Google Cloud Storage

Now, let's try to load another subset of the same 2018 trip data that is available on Cloud Storage. And this time, let's use the CLI tool to do it.

1. In your Cloud Shell, run the following command :

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650778
ID: `5aa6230a8b14b6ce` | Provenance: `extracted_page`

bq load \
--source\_format=CSV \
--autodetect \
--noreplace \
nyctaxi.2018trips \
gs://cloud-training/OCBL013/nyc\_tlc\_yellow\_trips\_2018\_subset\_2.csv
**Note:** With the above load job, you are specifying that this subset is to be appended to the existing 2018trips table that you created above.

2. When the load job is complete, you will get a confirmation on the screen.
3. Back on your BigQuery console, select the 2018trips table and view **details**. Confirm that the row count has now almost doubled.
4. You may want to run the same query like earlier to see if the top 5 most expensive trips have changed.

Click **Check my progress** to verify the objective.
Ingest a dataset from google cloud storage

## Task 4. Create tables from other tables with DDL

The 2018trips table now has trips from throughout the year. What if you were only interested in January trips? For the purpose of this lab, we will keep it simple and focus only on pickup date and time. Let's use DDL to extract this data and store it in another table

1. In the Query Editor, run the following CREATE TABLE command :

#standardSQL
CREATE TABLE
nyctaxi.january\_trips AS
SELECT
\*
FROM
nyctaxi.2018trips
WHERE
EXTRACT(Month
FROM
pickup\_datetime)=1;

2. Now run the below query in your Query Editor find the longest distance traveled in the month of January:

#standardSQL
SELECT
\*
FROM
nyctaxi.january\_trips
ORDER BY
trip\_distance DESC
LIMIT
1

Click **Check my progress** to verify the objective.
Create tables from other tables with DDL

## Congratulations!

You've successfully created a new dataset and ingested data into BigQuery from CSV, Google Cloud Storage, and other BigQuery tables.

## End your lab

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650778
ID: `4ec7108554f393f2` | Provenance: `extracted_page`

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

**Manual Last Updated: July 27, 2022**

**Lab Last Tested: July 15, 2022**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 11. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650779

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650779
ID: `edc2a6e3d6e38a2d` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650779

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650779/start)

Previous

Next

## 12. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650780, https://www.youtube.com/watch?v=ZMRHk2AoY04

### [page] Data Replication and Migration - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650780
ID: `c9489859f1668403` | Provenance: `extracted_page`

# Data Replication and Migration - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650780

Previous

Mark as completed
Next

### [video_transcript] Video ZMRHk2AoY04
Source: https://www.youtube.com/watch?v=ZMRHk2AoY04
Time: 2.46-25.86s | https://www.youtube.com/watch?v=ZMRHk2AoY04&t=2s
ID: `e2f8f3997ef1e8ba` | Provenance: `whisper_hq`

In this module, first, you review the baseline Google Cloud data replication and migration architecture. Second, you will cover the options and use cases for the gcloud command line tool. Then you will review the functionality and use cases for the storage transfer service. The next topic addresses the functionality and use cases for the transfer appliance. Finally, you will look at the features and deployment of DataStream.

## 13. Replication and Migration Architecture (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650781, https://www.youtube.com/watch?v=I2TvLoi6U34

### [page] Data Replication and Migration - Replication and Migration Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650781
ID: `8cf0f7fd466801c8` | Provenance: `extracted_page`

# Data Replication and Migration - Replication and Migration Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650781

Previous

Mark as completed
Next

### [video_transcript] Video I2TvLoi6U34
Source: https://www.youtube.com/watch?v=I2TvLoi6U34
Time: 1.9-105.5s | https://www.youtube.com/watch?v=I2TvLoi6U34&t=1s
ID: `38e7d947276a920e` | Provenance: `whisper_hq`

The replicate and migrate stage of a data pipeline focuses on the tools and options to bring data from external or internal systems into Google Cloud for further refinement. Google Cloud provides a comprehensive suite of tools to migrate and replicate your data. Start replicating and migrating data by using tools like the gcloud storage command, transfer appliance, storage transfer service, or data stream. You can then transform the data as needed before finally storing it within Google Cloud. Data can originate from on-premises or multi-cloud environments, including file systems, object stores, HDFS, and relational databases. Google Cloud offers options for one-off transfers, scheduled replications, and change data capture, ultimately landing data in cloud storage or BigQuery. Google Cloud provides additional workload migration with options for various database types. database migration service for seamless transitions from Oracle, MySQL, PostgreSQL, and SQL Server. For other data formats or complex migrations, use ETL tools like Dataflow with a wide range of templates that handle NoSQL or non-relational databases. Your target destination can be Cloud SQL, AlloyDB, or BigQuery depending on your needs. The ease of migrating data depends heavily on data size and network bandwidth. With one terabyte of data, a 100 gigabits per second network takes about two minutes to transfer, while the same size on a 100 megabits per second network takes 30 hours. The G-Cloud Storage Command or Storage Transfer Service are suitable for smaller datasets. For larger datasets, consider Transfer Appliance for faster offline transfer.

## 14. The gcloud Command Line Tool (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650782, https://www.youtube.com/watch?v=J2LtCRLAJVM

### [page] Data Replication and Migration - The gcloud Command Line Tool | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650782
ID: `b81e7fe11be8e060` | Provenance: `extracted_page`

# Data Replication and Migration - The gcloud Command Line Tool | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650782

Previous

Mark as completed
Next

### [video_transcript] Video J2LtCRLAJVM
Source: https://www.youtube.com/watch?v=J2LtCRLAJVM
Time: 1.81-21.81s | https://www.youtube.com/watch?v=J2LtCRLAJVM&t=1s
ID: `3d8765b9f62e966b` | Provenance: `whisper_hq`

You can use the gcloudstorage command to transfer small- to medium-sized datasets to cloud storage. The data can originate from various on-premises sources like file systems, object stores, or HDFS. The cp command, shown in the code snippet, facilitates these ad-hoc transfers directly to cloud storage.

## 15. Moving Datasets (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650783, https://www.youtube.com/watch?v=mBaPYnlnAJQ

### [page] Data Replication and Migration - Moving Datasets | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650783
ID: `167b52957991ce3d` | Provenance: `extracted_page`

# Data Replication and Migration - Moving Datasets | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650783

Previous

Mark as completed
Next

### [video_transcript] Video mBaPYnlnAJQ
Source: https://www.youtube.com/watch?v=mBaPYnlnAJQ
Time: 2.0-45.0s | https://www.youtube.com/watch?v=mBaPYnlnAJQ&t=2s
ID: `779000152d07f42e` | Provenance: `whisper_hq`

To move larger datasets, consider using Storage Transfer Service. Storage Transfer Service efficiently moves large datasets from on-premises, multi-cloud file systems, object stores, including Amazon S3 and Azure Blob storage, and HDFS into cloud storage. It boasts high transfer speeds, up to tens of gigabits per second, and supports scheduled transfers for convenient data migration. Transfer Appliance is Google's solution for moving massive datasets offline. Google provides the hardware, you transfer your data onto it, then ship it back. It is ideal for scenarios with limited bandwidth or very large transfers, and it comes in multiple sizes to suit your needs.

## 16. Datastream (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650784, https://www.youtube.com/watch?v=Yre_Ku5vgO0

### [page] Data Replication and Migration - Datastream | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650784
ID: `acb1e47a204a9456` | Provenance: `extracted_page`

# Data Replication and Migration - Datastream | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650784

Previous

Mark as completed
Next

### [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 1.9-111.2s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=1s
ID: `e020783b059c4a72` | Provenance: `whisper_hq`

Data Stream enables continuous replication of your on-premises or multi-cloud relational databases, such as Oracle, MySQL, PostgresSQL, or SQL Server into Google Cloud. Data Stream offers change data capture options for historical backfill, or allows you to just propagate new changes, with data landing in Cloud Storage or BigQuery for analytics. You have flexibility in connectivity options, and can selectively replicate data at the schema, table, or column level. DataStream enables real-time data replication from source systems for various use cases. It supports direct replication into BigQuery for analytics, allows custom data processing in Dataflow before loading into BigQuery, and facilitates event-driven architectures. Additionally, DataStream can be used with Dataflow templates for seamless database replication and migration tasks, making it a versatile tool for integrating data into Google cloud. Datastream taps into the source database's write-ahead log to capture and process changes for propagation downstream. Datastream supports reading the logging mechanisms for the specific source database, such as log miner for Oracle, binary log for MySQL, Postgres, SQL's logical decoding, and transaction logs from SQL Server. These change events, such as inserts, updates, and deletes are then processed by Datastream and transformed into structured formats like Avro or JSON, ready for storage in Google Cloud, typically in BigQuery tables, enabling near real-time data replication for analytics and other use cases. DataString event messages contain two main sections, generic metadata and payload. Metadata provides context about the data, like source table, timestamps, and related information.

### [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 111.2-223.55s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=111s
ID: `aab9033032b9056b` | Provenance: `whisper_hq`

Payload contains the actual data changes in a key-value format, reflecting column names and their corresponding values. This structure allows for efficient and organized data replication and tracking of changes. Data stream event messages also include source specific metadata in addition to generic metadata and payload. This metadata provides context about the data's origin within the source system, including details like the database name, schema, table, change type, such as insert and other system specific identifiers. This additional information helps track data lineage and understand the context of changes replicated from the source database. DataStream simplifies data replication by using unified data types to map between different source and destination databases. This means that regardless of whether your source data is in Oracle as number, MySQL as decimal, Hostgres SQL as numeric, or SQL Server as decimal, DataStream will consistently represent it as decimal during replication. When this data lands in Google Cloud, it can be further transformed into format-specific data types in different file types or destinations, such as Avro as decimal, JSON as number, or stored natively in BigQuery tables as numeric. This ensures data type consistency and compatibility across different database systems, streamlining the data replication process. In summary, Google Cloud offers several data migration and replication options. The gcloud storage command is suitable for smaller, online transfers. Storage Transfer Service handles larger online transfers efficiently. Transfer Appliance is ideal for massive offline data migrations, and DataStream provides continuous, online replication of structured data, supporting both batch and streaming velocities.

### [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 223.55-228.95s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=223s
ID: `6b9964461a8852b2` | Provenance: `whisper_hq`

Choose the option that best fits your data size, transfer type, and data availability requirements.

## 17. Lab Intro: Datastream: PostgreSQL Replication to BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650785, https://www.youtube.com/watch?v=M9FnojDCRT0

### [page] Data Replication and Migration - Lab Intro: Datastream: PostgreSQL Replication to BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650785
ID: `6682c5379adf2aa2` | Provenance: `extracted_page`

# Data Replication and Migration - Lab Intro: Datastream: PostgreSQL Replication to BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650785

Previous

Mark as completed
Next

### [video_transcript] Video M9FnojDCRT0
Source: https://www.youtube.com/watch?v=M9FnojDCRT0
Time: 0.02-20.02s | https://www.youtube.com/watch?v=M9FnojDCRT0&t=0s
ID: `15336b5e99302480` | Provenance: `whisper_hq`

In this lab, you use Datastream to replicate data from PostgreSQL to BigQuery. You prepare and load a Cloud SQL for PostgreSQL instance. You create Datastream connection profiles for the source and target. You then create a Datastream processing stream and start replication. Finally, you validate the replication in BigQuery.

## 18. Datastream: PostgreSQL Replication to BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650786

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `48794ba61215e2c1` | Provenance: `extracted_page`

# GSP1052

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650786

#### Checkpoints

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

Create a database for replication

Check my progress

/ 50

Create the Datastream resources

Check my progress

/ 50

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1052

## Overview

In today's competitive environment, organizations need to quickly and easily make decisions based on real-time data. [Datastream for BigQuery](https://cloud.google.com/datastream-for-bigquery) features seamless replication from operational database sources such as AlloyDB, MySQL, PostgreSQL, and Oracle, directly into BigQuery, Google Cloud's serverless data warehouse. With a serverless, auto-scaling architecture, Datastream allows you to easily set up an ELT (Extract, Load, Transform) pipeline for low-latency data replication enabling real-time insights.

In this hands-on lab you'll deploy Cloud SQL for PostgreSQL database and import a sample data set using the `gcloud` command line. In the UI you will create and start a Datastream stream and replicate data into BigQuery.

Although you can easily copy and paste commands from the lab to the appropriate place, students should type the commands themselves to reinforce their understanding of the core concepts

#### What you'll do

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `20c0a6ba17969f69` | Provenance: `extracted_page`

- Prepare a Cloud SQL for PostgreSQL instance using the Google Cloud Console
- Import data into the Cloud SQL instance
- Create a Datastream connection profile for the PostgreSQL database
- Create a Datastream connection profile for the BigQuery destination
- Create a Datastream stream and start replication
- Validate that the existing data and changes are replicated correctly into BigQuery

### Prerequisites

- Familiarity with standard Linux environments
- Familiarity with change data capture (CDC) concepts

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `0a8b6413a283bc72` | Provenance: `extracted_page`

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

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `7320ccfe3b6ac239` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources.

1. Click **Activate Cloud Shell** at the top of the Google Cloud console.
2. Click through the following windows:

- Continue through the Cloud Shell information window.
   - Authorize Cloud Shell to use your credentials to make Google Cloud API calls.

When you are connected, you are already authenticated, and the project is set to your **Project\_ID**, . The output contains a line that declares the **Project\_ID** for this session:

Your Cloud Platform project in this session is set to {{{project\_0.project\_id | "PROJECT\_ID"}}}

`gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

3. (Optional) You can list the active account name with this command:

gcloud auth list

4. Click **Authorize**.

**Output:**

ACTIVE: \*
ACCOUNT: {{{user\_0.username | "ACCOUNT"}}}
To set the active account, run:
$ gcloud config set account `ACCOUNT`

5. (Optional) You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project = {{{project\_0.project\_id | "PROJECT\_ID"}}}

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a database for replication

In this section you will prepare a Cloud SQL for PostgreSQL database for Datastream replication.

### Create the Cloud SQL database

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `689d163f5d9722eb` | Provenance: `extracted_page`

1. Run the following command to enable the Cloud SQL API:

gcloud services enable sqladmin.googleapis.com

2. Run the following command to create a Cloud SQL for PostgreSQL database instance:

POSTGRES\_INSTANCE=postgres-db
DATASTREAM\_IPS={{{project\_0.startup\_script.ip\_Address | IP\_ADDRESS}}}
gcloud sql instances create ${POSTGRES\_INSTANCE} \
--database-version={{{project\_0.startup\_script.postgres\_id\_long | POSTGRES\_14}}} \
--cpu=2 --memory=10GB \
--authorized-networks=${DATASTREAM\_IPS} \
--region={{{project\_0.default\_region|REGION}}} \
--root-password pwd \
--database-flags=cloudsql.logical\_decoding=on
**Note:** This command creates the database in . For other regions, be sure to replace the **`DATASTREAM_IPS`** with the right  [Datastream Public IPs](https://cloud.google.com/datastream/docs/ip-allowlists-and-regions) for your region.
**Note:** Once the database instance is created, make a note of the **instance's public IP** - you'll need this later when creating Datastream's connection profile.

Click **Check my progress** to verify the objective.

Create a database for replication

### Populate the database with sample data

Connect to the PostgreSQL database by running the following command in Cloud Shell.

gcloud sql connect postgres-db --user=postgres

When prompted for the password, enter `pwd`.

Once connected to the database, run the following SQL command to create a sample schema and table:

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `fe51002cb57e7a5c` | Provenance: `extracted_page`

CREATE SCHEMA IF NOT EXISTS test;
CREATE TABLE IF NOT EXISTS test.example\_table (
id SERIAL PRIMARY KEY,
text\_col VARCHAR(50),
int\_col INT,
date\_col TIMESTAMP
);
ALTER TABLE test.example\_table REPLICA IDENTITY DEFAULT;
INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('hello', 0, '2020-01-01 00:00:00'),
('goodbye', 1, NULL),
('name', -987, NOW()),
('other', 2786, '2021-01-01 00:00:00');

### Configure the database for replication

- Run the following SQL command to create a publication and a replication slot:

CREATE PUBLICATION test\_publication FOR ALL TABLES;
ALTER USER POSTGRES WITH REPLICATION;
SELECT PG\_CREATE\_LOGICAL\_REPLICATION\_SLOT('test\_replication', 'pgoutput');

## Task 2. Create the Datastream resources and start replication

Now that the database is ready, create the Datastream connection profiles and stream to begin replication.

1. From the **Navigation menu**, click on **View All Products** under **Analytics** select **Datastream**
2. Click **Enable** to enable the Datastream API.

### **Create connection profiles**

Create two connection profiles, one for the PostgreSQL source, and another for the BigQuery destination.

#### PostgreSQL connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.
2. Select the **PostgreSQL** connection profile type.

3. For connection profile name type `postgres-cp`.
4. Enter the database connection details:

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `89a97fd890d07656` | Provenance: `extracted_page`

- Region:
   - The IP and port of the Cloud SQL instance created earlier (Task 1)
     - To find the IP address of your Cloud SQL instance:
       - From the Navigation menu, click on Cloud SQL.
       - On the Cloud SQL page, locate your PostgreSQL instance named postgres-db.
       - Copy the public IP address of the instance.
   - Username: `postgres`
   - For password select **Enter password manually** and type `pwd`
   - Database: `postgres`
5. Click **Continue**.
6. For **Encryption type**, select **None**.
7. Select the **IP allowlisting** connectivity method, and click **Continue**.
8. Click **RUN TEST** to make sure that Datastream can reach the database.
9. Click **Create**.

#### BigQuery connection profile

1. In the Cloud console, navigate to the **Connection Profiles** tab and click **Create Profile**.

2. Select the **BigQuery** connection profile type.

3. For connection profile name type `bigquery-cp`.
4. Region
5. Click **Create**.

### **Create stream**

Create the stream which connects the connection profiles created above and defines the configuration for the data to stream from source to destination.

- In the Cloud console, navigate to the **Streams** tab and click **Create stream**.

#### Define the stream details

1. For connection stream name type `test-stream`.
2. Region
3. Select **PostgreSQL** as the source type
4. Select **BigQuery** as destination type
5. Click **Continue**.

#### Define and test the source

1. Select the **postgres-cp** connection profile created in the previous step.
2. [Optional] Test connectivity by clicking **Run Test**
3. Click **Continue**.

#### Configure the source

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `8bce214159f50bf5` | Provenance: `extracted_page`

1. Specify the replication slot name as `test_replication`.
2. Specify the publication name as `test_publication`.
3. Select the **test** schema for replication.
4. Click **Continue**.

#### Define the destination

- Select the **bigquery-cp** connection profile created in the previous step, then click **Continue**.

#### Configure the destination

1. Choose Region and select  as the BigQuery dataset location.
2. Set the staleness limit to **0 seconds**.
3. Click **Continue**.

#### Review and create the stream

- Finally, validate the stream details by clicking **Run Validation**. Once validation completes successfully, click **Create & Start** then confirm **Create & Start**.

Wait approximately 1-2 minutes until the stream status is shown as running.

Click **Check my progress** to verify the objective.

Create the Datastream resources

## Task 3. View the data in BigQuery

Now that the stream is running, see the data replicating into the BigQuery dataset.

1. In the Google Cloud console, from the **Navigation menu** go to **BigQuery**.

For the pop-up click **Done**.

2. In the BigQuery Studio explorer, expand the project node to see the list of datasets.
3. Expand the **test** dataset node.
4. Click on the **example\_table** table.
5. Click on the **Preview** tab to see the data in BigQuery.

**Note**: The data might take few minutes to appear in **Preview** section.

6. If you see the message "There is no data to display" on the preview tab, you can verify the data using the following command.

SELECT \* FROM test.example\_table ORDER BY id;

## Task 4. Check that changes in the source are replicated to BigQuery

1. Run the following command in Cloud Shell to connect to the Cloud SQL database (the password is `pwd`):

gcloud sql connect postgres-db --user=postgres

### [page] GSP1052
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650786
ID: `c3104f9ce19b5eba` | Provenance: `extracted_page`

2. Run the following SQL commands to make some changes to the data:

INSERT INTO test.example\_table (text\_col, int\_col, date\_col) VALUES
('abc', 0, '2022-10-01 00:00:00'),
('def', 1, NULL),
('ghi', -987, NOW());
UPDATE test.example\_table SET int\_col=int\_col\*2;
DELETE FROM test.example\_table WHERE text\_col = 'abc';

3. Open the BigQuery SQL workspace and run the following query to see the changes in BigQuery:

SELECT \* FROM test.example\_table ORDER BY id;

## Congratulations!

Datastream is an important tool in your data integration and analytics toolkit! You have learned the basics of replication from PostgreSQL to BigQuery with Datastream.

**Manual Last Updated August 3, 2026**

**Lab Last Tested August 3, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 19. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650787

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650787
ID: `30e89bbb95ae5f53` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650787

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650787/start)

Previous

Next

## 20. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650788, https://www.youtube.com/watch?v=CaX3Icizlg0

### [page] The Extract and Load Data Pipeline Pattern - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650788
ID: `3d9707b8bb2404e1` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650788

Previous

Mark as completed
Next

### [video_transcript] Video CaX3Icizlg0
Source: https://www.youtube.com/watch?v=CaX3Icizlg0
Time: 0.38-33.74s | https://www.youtube.com/watch?v=CaX3Icizlg0&t=0s
ID: `d438c29b47a26d1e` | Provenance: `whisper_hq`

Welcome to the Extract and Load Data Pipeline Pattern module. In this module, first, you review the baseline extract and load architecture diagram. Second, you explore the options of the BQ command line tool. Then, you review the functionality and use cases for the BigQuery Data Transfer Service. Finally, you look at the functionality and use cases for Lakehouse for Apache Iceberg as a non-extract load pattern. Lakehouse for Apache Iceberg is commonly referred to as Lakehouse.

## 21. Extract and Load Architecture (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650789, https://www.youtube.com/watch?v=AnaCgNhvRo0

### [page] The Extract and Load Data Pipeline Pattern - Extract and Load Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650789
ID: `2ad65eebf1246713` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - Extract and Load Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650789

Previous

Mark as completed
Next

### [video_transcript] Video AnaCgNhvRo0
Source: https://www.youtube.com/watch?v=AnaCgNhvRo0
Time: 0.36-93.2s | https://www.youtube.com/watch?v=AnaCgNhvRo0&t=0s
ID: `d0393ef98a58448c` | Provenance: `whisper_hq`

The extract and load data pipeline pattern focuses on the tools and options to bring data into BigQuery by eliminating the need for upfront transformation. Extract and load greatly simplifies data ingestion into BigQuery. Extract and load leverages tools like BQLoad and Data Transfer Service to directly load data from various sources or uses external tables and lakehouse tables to make data accessible via BigQuery. This pattern also offers scheduling capabilities and eliminates the need for data copying, promoting efficiency in data pipelines. BigQuery provides extensive flexibility in data handling. It supports loading data from various formats like Avro, Parquet, ORC, CSV, JSON, as well as Firestore exports. Similarly, you can export BigQuery artifacts, including query results and table data, into formats like CSV, JSON, Avro, and Parquet, facilitating easy integration with other tools and systems. BigQuery offers two ways to load data – through its friendly user interface for file uploads or via the load data SQL statement. The UI simplifies the process, allowing you to select files, specify formats, and even auto-detect schema. data provides more control, ideal for automation and appending or overwriting existing tables.

## 22. The bq Command Line Tool (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650790, https://www.youtube.com/watch?v=e-UG_fpzJlI

### [page] The Extract and Load Data Pipeline Pattern - The bq Command Line Tool | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650790
ID: `bc7f946cac8db305` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - The bq Command Line Tool | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650790

Previous

Mark as completed
Next

### [video_transcript] Video e-UG_fpzJlI
Source: https://www.youtube.com/watch?v=e-UG_fpzJlI
Time: 2.48-47.04s | https://www.youtube.com/watch?v=e-UG_fpzJlI&t=2s
ID: `820839de41bc9822` | Provenance: `whisper_hq`

The Google Cloud SDK's bq command offers a programmatic way to interact with BigQuery. You can create BigQuery objects like datasets and tables with the familiar Linux-like command bqmk. The bqload command efficiently loads data into BigQuery tables. Key parameters for bqload include specifying the source format, such as CSV, skipping header rows, and defining the target data set and table. You can load data from multiple files in Cloud Storage using wildcards and optionally provide a schema file for the table structure. These options provide flexibility and control for loading data into BigQuery from various sources.

## 23. BigQuery Data Transfer Service (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650791, https://www.youtube.com/watch?v=9Uy8M__EwY4

### [page] The Extract and Load Data Pipeline Pattern - BigQuery Data Transfer Service | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650791
ID: `ccd17d92386281e1` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - BigQuery Data Transfer Service | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650791

Previous

Mark as completed
Next

### [video_transcript] Video 9Uy8M__EwY4
Source: https://www.youtube.com/watch?v=9Uy8M__EwY4
Time: 2.06-35.96s | https://www.youtube.com/watch?v=9Uy8M__EwY4&t=2s
ID: `4152272fe28395f0` | Provenance: `whisper_hq`

The BigQuery data transfer service enables seamless loading of structured data from diverse sources, like SAS applications, object stores, and other data warehouses into BigQuery. The service provides scheduling options for recurring or on-demand transfers, along with configuration options for data source details and destination settings. It is a managed and serverless solution, eliminating infrastructure management overhead. In addition, its no-code approach simplifies data transfer setup and management.

## 24. Lakehouse for Apache Iceberg (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650792, https://www.youtube.com/watch?v=jhR-Vfm8rnE

### [page] The Extract and Load Data Pipeline Pattern - Lakehouse for Apache Iceberg | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650792
ID: `a8833a093d38a830` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - Lakehouse for Apache Iceberg | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650792

Previous

Mark as completed
Next

### [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 0.0-128.55s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=0s
ID: `2d09e18e61dc9900` | Provenance: `whisper_hq`

BigQuery's data access capabilities extend beyond its own storage. BigQuery allows you to query data residing in sources like Cloud Storage, Google Sheets, and Bigtable using external tables. Additionally, lakehouse tables provide a way to query data across cloud storage and even other cloud object stores, expanding BigQuery's reach and flexibility for data analysis. BigQuery offers flexibility in analyzing structured data. You can load data into permanent BigQuery tables for high-performance analytics, but with data movement involved. External tables allow you to query data directly in Cloud Storage without loading it into BigQuery, which is suitable for less frequent access. Lakehouse tables provide the best of both worlds, high-performance analytics on data in Cloud Storage without the need to load it into BigQuery and without data movement. BigQuery external tables bridge the gap between Google Sheets and BigQuery, enabling direct querying of Sheets data within BigQuery. By specifying the Google Sheets URL and format, users can treat the sheet as a table in BigQuery, simplifying data analysis across platforms. However, be aware that querying external tables may have limitations, like slower performance and the unavailability of cost estimation, table preview, and query caching. Lakehouse extends BigQuery's capabilities, providing a unified interface to query data directly from your data lake and other sources without moving or copying it. Lakehouse leverages Apache Arrow for efficient data handling and offers fine-grained security and metadata caching. With Lakehouse, you can seamlessly access data across data lakes and data warehouses using familiar BigQuery tools. Lakehouse Tables provide a seamless querying experience, allowing you to interact with data stored

### [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 128.55-244.92s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=128s
ID: `a4645c8b5be599b1` | Provenance: `whisper_hq`

in external sources, like cloud storage, just like you would with data in native BigQuery tables. You can use standard SQL queries to access and analyze the data within Lakehouse Tables, including select statements and joins. Behind the scenes, Lakehouse leverages metadata caching to enhance query performance, even though the data data physically resides outside BigQuery. However, some features, like query cost estimation and table preview, are not available for Lakehouse tables due to the external nature of the data. Lakehouse maintains a metadata cache. The cache stores details about external data. For example, it can contain details about Parquet files stored in Cloud Storage, such as file size, row count, and column statistics, like minimum, maximum values. This cache allows querying via BigQuery to skip listing all objects, prune files and partitions faster, and enable dynamic predicate pushdown, resulting in improved query performance. The cache allows querying by Spark to access metadata statistics that the Spark BigQuery connector can leverage to speed up queries. The metadata cache has configurable staleness, from 30 minutes to 7 days, and it can be refreshed automatically or manually. External tables in BigQuery require users to have separate permissions for both the table itself and the underlying data source. This can lead to more complex access management. Lakehouse tables offer a streamlined approach. Access is delegated through a service account, decoupling table access from the data source. This simplifies permission management and enhances security. In summary, both external and lakehouse tables enable querying data residing outside of BigQuery, but lakehouse offers broader capabilities.

### [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 244.92-272.06s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=244s
ID: `a7b7674534521fd6` | Provenance: `whisper_hq`

Lakehouse supports a wider range of data formats and storage locations, including object stores across multiple cloud providers, and provides advanced security features, like column-level and row-level security. External tables are simpler to set up, but lack fine-grained security controls. Those tables offer enhanced performance, security, and flexibility for querying external data, making them suitable for enterprise data lake use cases.

## 25. Lab Intro: Lakehouse: Qwik Start (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650793, https://www.youtube.com/watch?v=g57pB54d2Fk

### [page] The Extract and Load Data Pipeline Pattern - Lab Intro: Lakehouse: Qwik Start | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650793
ID: `380678815f7c98b8` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - Lab Intro: Lakehouse: Qwik Start | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650793

Previous

Mark as completed
Next

### [video_transcript] Video g57pB54d2Fk
Source: https://www.youtube.com/watch?v=g57pB54d2Fk
Time: 0.0-20.0s | https://www.youtube.com/watch?v=g57pB54d2Fk&t=0s
ID: `ac19b118c5fa807e` | Provenance: `whisper_hq`

In this lab, you use Lakehouse to connect to various external data sources. You configure a connection resource and set up access to a cloud storage data lake. You create and query a Lakehouse table and set up access control policies. Finally, you upgrade an existing external table to be a Lakehouse table.

## 26. Lakehouse: Qwik Start (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650794

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `bbef4faf6fa3b79b` | Provenance: `extracted_page`

# GSP1040

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650794

#### Checkpoints

Create the connection resource

Check my progress

/ 20

Set up access to a Cloud Storage data lake

Check my progress

/ 30

Create the Lakehouse table

Check my progress

/ 20

Create the external table

Check my progress

/ 10

Update external table to Lakehouse table

Check my progress

/ 20

Create the connection resource

Check my progress

/ 20

Set up access to a Cloud Storage data lake

Check my progress

/ 30

Create the Lakehouse table

Check my progress

/ 20

Create the external table

Check my progress

/ 10

Update external table to Lakehouse table

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1040

## Overview

[Lakehouse](https://cloud.google.com/products/lakehouse) is a unified storage engine that simplifies data access for data warehouses and lakes by providing uniform fine-grained access control across multi-cloud storage and open formats.

Lakehouse extends BigQuery's fine-grained row- and column-level security to tables on data resident object stores such as Amazon S3, Azure Data Lake Storage Gen2, and Google Cloud Storage. Lakehouse decouples access to the table from the underlying cloud storage data through access delegation. This feature helps you to securely grant row- and column-level access to users and pipelines in your organization without providing them full access to the table.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `fe9cde01fa2f87a0` | Provenance: `extracted_page`

After you create a Lakehouse table, you can query it like other BigQuery tables. BigQuery enforces row- and column-level access controls, and every user sees only the slice of data that they are authorized to see. Governance policies are enforced on all access to the data through BigQuery APIs. For example, the [BigQuery Storage API](https://cloud.google.com/bigquery/docs/reference/storage) lets users access authorized data using open source query engines such as Apache Spark, as the following diagram shows:

## Objectives

In this lab, you will:

- Create and view a connection resource.
- Set up access to a Cloud Storage data lake.
- Create a Lakehouse table.
- Query a Lakehouse table through BigQuery.
- Set up access control policies.
- Upgrade external tables to Lakehouse tables.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `4afb418083b7859d` | Provenance: `extracted_page`

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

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

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `02641ad8e5431c93` | Provenance: `extracted_page`

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources.

1. Click **Activate Cloud Shell** at the top of the Google Cloud console.
2. Click through the following windows:

- Continue through the Cloud Shell information window.
   - Authorize Cloud Shell to use your credentials to make Google Cloud API calls.

When you are connected, you are already authenticated, and the project is set to your **Project\_ID**, . The output contains a line that declares the **Project\_ID** for this session:

Your Cloud Platform project in this session is set to {{{project\_0.project\_id | "PROJECT\_ID"}}}

`gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

3. (Optional) You can list the active account name with this command:

gcloud auth list

4. Click **Authorize**.

**Output:**

ACTIVE: \*
ACCOUNT: {{{user\_0.username | "ACCOUNT"}}}
To set the active account, run:
$ gcloud config set account `ACCOUNT`

5. (Optional) You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project = {{{project\_0.project\_id | "PROJECT\_ID"}}}

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `85048f72a01a5ae0` | Provenance: `extracted_page`

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create a connection resource

Lakehouse tables access Google Cloud Storage data using a [connection resource](https://cloud.google.com/bigquery/docs/working-with-connections). A connection resource can be associated with a single table or an arbitrary group of tables in the project.

1. From the Navigation Menu, go to **BigQuery** > **Studio**. Click **Done**.
2. To create a connection, switch to **Explorer** tab and click **+ Add data**. Then use the search bar for data sources to search for **Agent Platform**. Click on the result for **Agent Platform**.
3. In the Access external data in place, select **BigQuery Federation**.
4. In the Connection type list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
5. In the Connection ID field, type `my-connection`.
6. For Location type, choose **Multi-region** and select **US (multiple regions in United States)** from dropdown.
7. Click **Create connection**.
8. To view your connection information, select the connection in the navigation menu.

9. In the **Connection info** section, copy the Service Account ID. You will need this in the following section.

Click *Check my progress* to verify the objective.
Create the connection resource

## Task 2. Set up access to a Cloud Storage data lake

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `f0a7ef445a854b0a` | Provenance: `extracted_page`

In this section, you will give the new connection resource read-only access to the Cloud Storage data lake so that BigQuery can access Cloud Storage files on behalf of users. We recommend that you grant the connection resource service account the [Storage Object Viewer](https://cloud.google.com/storage/docs/access-control/iam-roles) IAM role, which lets the service account access Cloud Storage buckets.

1. From the Navigation Menu, go to **IAM & Admin** > **IAM**.
2. Click **+Grant access**.
3. In the **New principals** field, enter the service account ID that you copied earlier.
4. In the **Select a role** field, select **Cloud Storage**, and then select **Storage Object Viewer**.

5. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

**Note:** After you migrate users to Lakehouse tables, remove direct Cloud Storage permissions from existing users. Direct file access allows users to bypass governance policies (such as row- and column-level security) set on Lakehouse tables.

Click *Check my progress* to verify the objective.
Set up access to a Cloud Storage data lake

## Task 3. Create a Lakehouse table

The following example uses the CSV file format, but you can use any format supported by Lakehouse, as shown in <Limitations>. If you're familiar with creating tables in BigQuery, then this process should be similar. The only difference is that you specify the associated cloud resource connection.

**Note:** For optimal performance, we recommend using Cloud Storage single-region or dual-region buckets and not multi-region buckets.

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `9e80153f3ba8b979` | Provenance: `extracted_page`

If no schema was provided and the service account was not granted access to the bucket in the previous step, this step will fail with an access denied message.

### Create a dataset

1. Navigate back to **BigQuery** > **Studio**.
2. Switch to **Classic Explorer** and click the three dots next to your project name, then select **Create dataset**.

3. For the **Dataset ID**, type `demo_dataset`.
4. For Location type, choose **Multi-region** and select **US (multiple regions in United States)** from dropdown.
5. Leave the rest of the fields as default and click **Create dataset**.

Now that you have a dataset created, you can copy an existing dataset from Cloud Storage into BigQuery.

### Create the table

1. Click on three dots next to **demo\_dataset**, then choose **Create table**.

2. For **Create table from**, select **Google Cloud Storage** from the dropdown.

**Note:** A Cloud Storage bucket has been created with two datasets that you will use in this lab.

3. Click **Browse** to select the dataset. Navigate to the bucket named  and then click `customer.csv` file to import it into BigQuery, and click **Select**.
4. For **Destination**, verify your lab project has been selected and you're using the **demo\_dataset**.
5. For the table name, type `biglake_table`.
6. Set the table type to **External Table**.
7. Select the box to **Create a Lakehouse table using a Cloud Resource connection**.

Verify that your connection ID **us.my-connection** is selected. Your configuration should resemble the following:

8. For **Schema**, enable **Edit as text** and copy and paste the following schema into the text box:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `66755c926abb4055` | Provenance: `extracted_page`

[
{
"name": "customer\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "first\_name",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "last\_name",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "company",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "address",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "city",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "state",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "country",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "postal\_code",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "phone",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "fax",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "email",
"type": "STRING",
"mode": "REQUIRED"
},
{
"name": "support\_rep\_id",
"type": "INTEGER",
"mode": "NULLABLE"
}
]

**Note:** Typically data lakes **do not** have a predefined schema. For this lab's purposes, we are using one to make setting column-level policies clearer.

9. Click **Create Table**.

Click *Check my progress* to verify the objective.
Create the Lakehouse table

## Task 4. Query a Lakehouse table through BigQuery

Now that you've created the Lakehouse table, you can use any BigQuery client to submit a query.

1. Click on the **biglake\_table** from **demo\_dataset**.
2. From the **biglake\_table** preview toolbar, click **Query**.
3. Run the following to query the Lakehouse table through the BigQuery Editor:

SELECT \* FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

4. Click **Run**.
5. Verify you can see all of the columns and data in the resulting table.

## Task 5. Set up access control policies

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `4b16c200f9308aa2` | Provenance: `extracted_page`

Once a Lakehouse table has been created, it can be managed in a similar fashion to BigQuery tables. To create access control policies for Lakehouse tables, you'll first create a taxonomy of policy tags in [BigQuery](https://cloud.google.com/bigquery/docs/best-practices-policy-tags). Then, apply the policy tags to the sensitive rows or columns. In this section, you will create a column level policy. For directions on setting up row-level security, see the [row-level security guide](https://cloud.google.com/bigquery/docs/managing-row-level-security).

For these purposes, a BigQuery taxonomy named  and an associated policy tag named **biglake-policy** has been created for you.

### Add policy tags to columns

You will now use the policy tag you created to restrict access to certain columns within the BigQuery table. For this example, you will restrict access to sensitive information such as address, postal code, and phone number.

1. From the Navigation Menu, go to **BigQuery** > **Studio**.
2. Navigate to **demo-dataset** > **biglake\_table** and click the table to open the table schema page.
3. Click **Edit schema**.
4. Check the boxes next to the **address**, **postal\_code**, and **phone** fields.
5. Click **Add policy tag**.
6. Click  to expand it to select **biglake-policy**.

7. Click **Select**.

Your columns should now have the policy tags attached to them.

8. Click **Save**.
9. Verify your table schema now resembles the following.

**Note:** The warning signs on the columns signal you don't have access to those particular fields based on the security policies in place.

### Verify the column level security

1. Open the query editor for the **biglake\_table**.
2. Run the following to query the Lakehouse table through the BigQuery Editor:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `3b1ba909afc9a93b` | Provenance: `extracted_page`

SELECT \* FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

3. Click **Run**.

You should receive an error access denied error:

4. Now, run the following query, omitting the columns you don't have access to:

SELECT \* EXCEPT(address, phone, postal\_code)
FROM `{{{project\_0.project\_id|Project ID}}}.demo\_dataset.biglake\_table`

The query should run without any issues and return the columns you have access to. This example shows that column level security enforced through BigQuery can also be applied to Lakehouse tables.

## Task 6. Upgrade external tables to Lakehouse tables

You can upgrade existing tables to Lakehouse tables by associating the existing table to a cloud resource connection. For a complete list of flags and arguments, see [`bq update`](https://cloud.google.com/bigquery/docs/reference/bq-cli-reference#bq_update) and [`bq mkdef`](https://cloud.google.com/bigquery/docs/reference/bq-cli-reference#bq_mkdef).

### Create the external table

1. Click three dots next to **demo\_dataset**, then choose **Create table**.
2. For **Create table from**, choose **Google Cloud Storage** from the dropdown.
3. Click **Browse** to select the dataset. Navigate to the bucket named  and then click `invoice.csv` file to import it into BigQuery, and click **Select**.
4. For **Destination**, verify your lab project has been selected and you're using the **demo\_dataset**.
5. For the table name, use `external_table`.
6. Set the table type to **External Table**.

**Note:** Do not specify a Cloud Resource connection yet.

7. For **Schema**, enable **Edit as text** and copy and paste the following schema into the text box:

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `3109d1d7f0ba4b6e` | Provenance: `extracted_page`

[
{
"name": "invoice\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "customer\_id",
"type": "INTEGER",
"mode": "REQUIRED"
},
{
"name": "invoice\_date",
"type": "TIMESTAMP",
"mode": "REQUIRED"
},
{
"name": "billing\_address",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_city",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_state",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_country",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "billing\_postal\_code",
"type": "STRING",
"mode": "NULLABLE"
},
{
"name": "total",
"type": "NUMERIC",
"mode": "REQUIRED"
}
]

8. Click **Create Table**.

Click *Check my progress* to verify the objective.
Create the external table

### Update external table to Lakehouse table

1. Open a new Cloud Shell window and run the following command to generate a new [external table definition](https://cloud.google.com/bigquery/external-table-definition#table-definition) that specifies the connection to use:

export PROJECT\_ID=$(gcloud config get-value project)
bq mkdef \
--autodetect \
--connection\_id=$PROJECT\_ID.US.my-connection \
--source\_format=CSV \
"gs://$PROJECT\_ID/invoice.csv" > /tmp/tabledef.json

2. Verify your table definition has been created:

cat /tmp/tabledef.json

3. Get the schema from your table:

bq show --schema --format=prettyjson demo\_dataset.external\_table > /tmp/schema

4. Update the table using the new external table definition:

bq update --external\_table\_definition=/tmp/tabledef.json --schema=/tmp/schema demo\_dataset.external\_table

Click *Check my progress* to verify the objective.
Update external table to Lakehouse table

### Verify the updated table

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `1a804f2839b36049` | Provenance: `extracted_page`

1. From the Navigation Menu, go to **BigQuery** > **Studio**.
2. Navigate to **demo-dataset** > and click **external\_table**.
3. Open the **Details** tab.
4. Verify under External Data Configuration that the table is now using the proper Connection ID.

Great! You successfully upgraded the existing external table to a Lakehouse table by associating it to a cloud resource connection.

## Congratulations!

In this lab you created a connection resource, set up access to a Cloud Storage data lake, and created a Lakehouse table from it. You then queried the Lakehouse table through BigQuery, and set up column level access control policies. Lastly, you updated an existing external table to a Lakehouse table using the connection resource.

### Next Steps / Learn More

Be sure to check out the following documentation for more practice with Lakehouse:

- [Introduction to Lakehouse external tables](https://cloud.google.com/bigquery/docs/biglake-intro)
- [Query Cloud Storage data in Lakehouse tables](https://cloud.google.com/bigquery/docs/biglake-quickstart#query_a_biglake_table_using_connectors)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on October 30, 2026**

**Lab Last Tested August 10, 2026**

### [page] GSP1040
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650794
ID: `0713c06f5aaa7ce0` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 27. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650795

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650795
ID: `210721bde66c1e15` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650795

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650795/start)

Previous

Next

## 28. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650796, https://www.youtube.com/watch?v=4HrLJ-3fFUI

### [page] The Extract, Load, and Transform Data Pipeline Pattern - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650796
ID: `060a6c0963822e88` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650796

Previous

Mark as completed
Next

### [video_transcript] Video 4HrLJ-3fFUI
Source: https://www.youtube.com/watch?v=4HrLJ-3fFUI
Time: 1.81-19.07s | https://www.youtube.com/watch?v=4HrLJ-3fFUI&t=1s
ID: `fbb3be74ee7728a6` | Provenance: `whisper_hq`

In this module, first, you review the baseline extract, load, and transform architecture diagram. Second, you look at a common ELT pipeline on Google Cloud. Then, you review BigQuery's SQL scripting and scheduling capabilities. Finally, you look at the functionality and use cases for Dataform.

## 29. Extract, Load, and Transform (ELT) Architecture (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650797, https://www.youtube.com/watch?v=kk9MZj2pIGA

### [page] The Extract, Load, and Transform Data Pipeline Pattern - Extract, Load, and Transform (ELT) Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650797
ID: `455577349765f0f4` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - Extract, Load, and Transform (ELT) Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650797

Previous

Mark as completed
Next

### [video_transcript] Video kk9MZj2pIGA
Source: https://www.youtube.com/watch?v=kk9MZj2pIGA
Time: 1.87-53.45s | https://www.youtube.com/watch?v=kk9MZj2pIGA&t=1s
ID: `e278e9dd3bf56e14` | Provenance: `whisper_hq`

Extract, load, and transform centers around data being loaded into BigQuery first. Once data is loaded, there are multiple ways to transform it. Procedural languages like SQL can be used to transform data. Scheduled queries can be used to transform data on a regular basis. Scripting and programming languages like Python can be used to transform data. And a tool like Dataform simplifies transformation beyond basic programming options. In an extract, load, and transform pattern pipeline, structured data is first loaded into BigQuery staging tables. Transformations are then applied within BigQuery itself using SQL scripts or tools like Dataform with SQL workflows. The transformed data is finally moved to production tables in BigQuery, ready for use. This approach leverages BigQuery's processing power for efficient data transformation.

## 30. SQL Scripting and Scheduling with BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650798, https://www.youtube.com/watch?v=pyLvir5aR8k

### [page] The Extract, Load, and Transform Data Pipeline Pattern - SQL Scripting and Scheduling with BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650798
ID: `43691a4fdcea0c1e` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - SQL Scripting and Scheduling with BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650798

Previous

Mark as completed
Next

### [video_transcript] Video pyLvir5aR8k
Source: https://www.youtube.com/watch?v=pyLvir5aR8k
Time: 1.84-114.7s | https://www.youtube.com/watch?v=pyLvir5aR8k&t=1s
ID: `313b9d39f08d395e` | Provenance: `whisper_hq`

With support for procedural language, BigQuery allows the execution of multiple SQL statements in sequence with shared state. This enables the automation of tasks like table creation, implementation of complex logic using constructs like if and while, and the use of transactions for data integrity. You can also declare variables and reference system variables within your procedural code. BigQuery supports user-defined functions, or UDS, for custom data transformations using SQL or JavaScript. These UDS can be persistent or temporary, and it is recommended to use SQL UDS when possible. JavaScript UDS offer the flexibility to use external libraries, and community-contributed UDS are available for reuse. Stored procedures are precompiled SQL statement collections, streamlining database operations by encapsulating complex logic for enhanced performance and maintainability. Benefits include reusability, parameterization for flexible input, and transaction handling. Stored procedures are called from applications or within SQL scripts, promoting modular design. BigQuery supports running stored procedures for Apache Spark. Apache Spark stored procedures on BigQuery can be defined in the BigQuery PySpark editor or using the create procedure statement with Python, Java, or Scala code. The code can be stored in a cloud storage file or defined inline within the BigQuery SQL editor. Remote functions extend BigQuery's capabilities by integrating with Cloud Run functions. This enables complex data transformations using Python code. You define a remote function in BigQuery, specifying the connection and endpoint to your Cloud Run function. This function can then be called directly within your SQL queries, similar to a UDF, allowing for seamless integration of custom logic.

### [video_transcript] Video pyLvir5aR8k
Source: https://www.youtube.com/watch?v=pyLvir5aR8k
Time: 114.7-197.4s | https://www.youtube.com/watch?v=pyLvir5aR8k&t=114s
ID: `22216442efb90f4f` | Provenance: `whisper_hq`

The example here shows a Python function that gets a list of signed URLs pointing to cloud storage objects and returns the length for these objects. In BigQuery, we just need to register the function. We call it object length. Then we can use it as is in SQL. Jupyter notebooks coupled with BigQuery data frames facilitate efficient data exploration and transformation. This integration emphasizes the ability to handle large data sets that exceed runtime memory, perform complex data manipulations using SQL or Python, and schedule notebook executions. The seamless integration of BigQuery data frames and popular visualization libraries further stringlines the entire process. BigQuery offers the option to save and schedule queries for repeated use. You can save queries, manage versions, and share them with others. Scheduling allows you to automate query execution by setting frequency, start and end times, and result destinations. Dataform is recommended for more complex SQL workflows. Often there are needs to perform additional tasks after a scheduled query is executed in BigQuery. These include tasks such as triggering subsequent SQL scripts, running data quality tests on the output, or configuring security measures. In an ideal situation, these actions can be automated, ensuring data pipelines remain efficient and reliable.

## 31. Dataform (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650799, https://www.youtube.com/watch?v=4-DBNXWYhkA

### [page] The Extract, Load, and Transform Data Pipeline Pattern - Dataform | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650799
ID: `9f28093fc4799e06` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - Dataform | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650799

Previous

Mark as completed
Next

### [video_transcript] Video 4-DBNXWYhkA
Source: https://www.youtube.com/watch?v=4-DBNXWYhkA
Time: 0.0-132.29s | https://www.youtube.com/watch?v=4-DBNXWYhkA&t=0s
ID: `f366354c2cd37037` | Provenance: `whisper_hq`

Dataform is a serverless framework that simplifies the development and management of ELT pipelines using SQL. Dataform enables data transformation within BigQuery, ensuring data quality and providing documentation. This approach streamlines the process of moving data from source systems to production tables in BigQuery, making operations more efficient and manageable. Dataform streamlines data operations in BigQuery by unifying transformation, assertion, and automation. Without Dataform, tasks like defining tables, managing code, testing data quality, and scheduling pipelines would be time-consuming and prone to errors. They could also involve multiple tools and manual processes. Dataform simplifies these tasks within BigQuery, improving efficiency and data reliability. Dataform and BigQuery work together to manage SQL workflows. With Dataform, developers create and compile SQL workflows using SQL and JavaScript. Dataform then performs real-time compilation, including dependency checks and error handling. Finally, the compiled SQL workflows are executed within BigQuery, enabling SQL transformations and materialization either on-demand or through scheduled runs. Development using Dataform utilizes workspaces containing default files and folders. Key folders include Definitions for SQLX files and Includes for JavaScript files. The .gitignore file is used for managing Git commits. Developers may also use package.json and package-lock.json for handling JavaScript dependencies. The workflow-settings.yaml file stores project compilation settings and custom files like readme.md can also be added. The SQLX file structure provides a clear framework for organizing SQL code and associated tasks. It begins with a config block for metadata and data quality tests,

### [video_transcript] Video 4-DBNXWYhkA
Source: https://www.youtube.com/watch?v=4-DBNXWYhkA
Time: 132.29-255.18s | https://www.youtube.com/watch?v=4-DBNXWYhkA&t=132s
ID: `0162162c15eeb946` | Provenance: `whisper_hq`

followed by a JS block to define reusable JavaScript functions. The pre-operations block handles SQL statements executed before the main SQL body, which defines the core SQL logic. Finally, the Post Operations block contains SQL statements to be run after the main execution, ensuring a structured and efficient workflow. SQLX development streamlines SQL code by replacing repetitive patterns with concise definitions. The code example demonstrates how a complex case statement for categorizing countries can be replaced with a simple function call $mapping.region . This approach improves code readability and maintainability by reducing boilerplate code and promoting reusability. With dataform, table and view definitions should be created in a specific manner so that they can be compiled into SQL statements. Key configuration types are declaration for referencing existing BigQuery tables, table for creating or replacing tables with a SELECT statement, incremental for creating tables and updating them with new data, and view for creating or replacing views, which can optionally be materialized. Dataform offers assertions to define data quality tests, ensuring data consistency and accuracy. Assertions can be written in SQL or JavaScript, providing flexibility for complex checks. Operations allow you to run custom SQL statements before, after, or during pipeline execution. These two options enable custom data transformations, data quality checks, and other tasks within your workflows. By combining assertions and operations, Dataform empowers you to create robust and reliable data pipelines in BigQuery. Dataform provides two methods to manage dependencies, implicit declaration and explicit declaration.

### [video_transcript] Video 4-DBNXWYhkA
Source: https://www.youtube.com/watch?v=4-DBNXWYhkA
Time: 256.12-374.21s | https://www.youtube.com/watch?v=4-DBNXWYhkA&t=256s
ID: `932694d0bf25cdf0` | Provenance: `whisper_hq`

Implicit declaration is when you reference tables or views directly within your SQL using the ref function. Explicit declaration is when you list dependencies within a config block using the dependencies array. It is also possible to use the resolve function to reference without creating a dependency. Dataform allows you to compile user-defined table definitions into executable SQL scripts. The sample code shows a customer details table being created or replaced based on a customer source table using a select statement. Dataform manages the dependencies between these tables and orchestrates their execution within a workflow. This process streamlines data transformation and ensures efficient data pipeline management. Dataform SQL workflows are best visualized in graph format. The sample workflow starts with a declaration of customer source, followed by a customer intermediate table, likely derived from a source system as a pre-processed data source. Next, customer row consistency applies assertions for data quality checks. The graph then splits into two paths. In one path, an operation named customer ML training is invoked. It performs operations on the validated data. In the other path, a view named customer prod view is created. There are several scheduling and execution mechanisms for Dataform SQL workflows. One path is through internal triggers. These include manual execution in the Dataform UI or scheduled configurations within Dataform itself. The other path is through external triggers. These include tools like Cloud Scheduler and Managed Service for Apache Airflow, commonly referred to as Managed Airflow. Ultimately, all workflows are executed within BigQuery, showcasing its central role in this process.

## 32. Lab Intro: Create and Execute a SQL Workflow in Dataform (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650800, https://www.youtube.com/watch?v=PMDta9Ydk_8

### [page] The Extract, Load, and Transform Data Pipeline Pattern - Lab Intro: Create and Execute a SQL Workflow in Dataform | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650800
ID: `e531f66ca290016d` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - Lab Intro: Create and Execute a SQL Workflow in Dataform | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650800

Previous

Mark as completed
Next

### [video_transcript] Video PMDta9Ydk_8
Source: https://www.youtube.com/watch?v=PMDta9Ydk_8
Time: 0.0-18.0s | https://www.youtube.com/watch?v=PMDta9Ydk_8&t=0s
ID: `98532089fb3ef1bf` | Provenance: `whisper_hq`

In this lab, you use Dataform to create and execute a SQL workflow. First, you create a Dataform repository. Second, you create and initialize a Dataform development workspace. Then, you create and execute a SQL workflow. Finally, you view execution logs in Dataform to confirm completion.

## 33. Create and execute a SQL workflow in Dataform (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650801

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `97796c2bfbc06355` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650801

#### Checkpoints

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

Create a Dataform repository

Check my progress

/ 20

Create a Dataform workspace

Check my progress

/ 20

Grant Dataform access to BigQuery

Check my progress

/ 20

Create and execute the SQL workflow

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

This lab walks you through the process to create and execute a SQL workflow in Dataform to load data in BigQuery.

### Learning objectives

1. Create a Dataform repository.
2. Create and initialize a Dataform development workspace.
3. Create and execute a SQL workflow.
4. View execution logs in Dataform.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `2fa73207c18f94fe` | Provenance: `extracted_page`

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

## Task 1. Create a Dataform repository

1. In the Console, expand the Navigation menu, then select **BigQuery** > **Dataform**.
2. Click **CREATE REPOSITORY**.
3. On the **Create repository** page, do the following:

1. In the **Repository ID** field, enter `quickstart-repository`.
   2. In the **Region** list, select .
   3. Click **CREATE**.
   4. Once the repository is created, you will see the Dataform service account. **Copy and save the service account. You will need to use it later to assign necessary permissions.**
   5. Ignore the warning regarding the role needed to execure queries. You will grant the necessary permissions in a later step using the service account name you copied in the prior step.
   6. Click **Go to Repositories**.

**Note:** If you get permission denied error related to API request wait for few minutes and create the repository again.

### Test completed task

Click **Check my progress** to verify the objective.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `34f76f782fd6c226` | Provenance: `extracted_page`

Create a Dataform repository.

## Task 2. Create and initialize a Dataform development workspace

1. On the Dataform page, click on the **quickstart-repository** repository you just created.
2. Click **CREATE DEVELOPMENT WORKSPACE**.
3. In the **Create development workspace** window, do the following:

1. In the **Workspace ID** field, enter `quickstart-workspace`.
   2. Click **CREATE**.
4. Once created, click on the **quickstart-workspace** development workspace.
5. Click **INITIALIZE WORKSPACE**.

### Test completed task

Click **Check my progress** to verify the objective.

Create a Dataform workspace.

## Task 3. Create a SQLX file for defining a view

In this section, you define a view that you will later use as a data
source for a table.

1. In the **Files** pane, next to `definitions`, click the **More** menu (the 3 vertical dots that appear to the right of `definitions` when you hover over it).
2. Click **Create file**.
3. In the **Create new file** pane, do the following:

1. In the **Add a file path** field, enter
      `definitions/quickstart-source.sqlx`.
   2. Click **CREATE FILE**.

### Define a view

1. In the **Files** pane, expand the **definitions** folder.
2. Click `quickstart-source.sqlx`.
3. In the file, enter the following code snippet:

config {
   type: "view"
   }
   SELECT
   "apples" AS fruit,
   2 AS count
   UNION ALL
   SELECT
   "oranges" AS fruit,
   5 AS count
   UNION ALL
   SELECT
   "pears" AS fruit,
   1 AS count
   UNION ALL
   SELECT
   "bananas" AS fruit,
   0 AS count

## Task 4. Create a SQLX file for table definition

In the following sections, you define the table type in a SQLX file, and then
write a `SELECT` statement to define the table structure within the same file.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `c13cb66f2dad07d6` | Provenance: `extracted_page`

1. In the **Files** pane, next to `definitions`, click the **More** menu, and then select **Create file**.
2. In the **Add a file path** field, enter `definitions/quickstart-table.sqlx`.
3. Click **CREATE FILE**.

### Define the table type, structure and dependencies

1. In the **Files** pane, expand the `definitions` directory.
2. Select `quickstart-table.sqlx`, and then enter the following table
   type and `SELECT` statement:

config {
   type: "table"
   }
   SELECT
   fruit,
   SUM(count) as count
   FROM ${ref("quickstart-source")}
   GROUP BY 1

**Note:** You might notice an error note in the compiled queries section. Ignore the message and proceed to further steps to execute the workflow.

## Task 5. Grant Dataform access to BigQuery

1. In the Google Cloud console, on the **Navigation menu** (), select **IAM & Admin** > **IAM**.
2. Click **VIEW BY PRINCIPALS**. Next, click **GRANT ACCESS**
3. In the **New principals** field, enter the Dataform
   service account ID you copied in Task 1.
4. In the **Select a role** drop-down list, select the **BigQuery Job User** role.
5. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Editor** role.
6. Click **Add another role**, and then in the **Select a role** drop-down list,
   select the **BigQuery Data Viewer** role.
7. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

### Test completed task

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `e1b83264b432949a` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective. The new roles can take a couple of minutes to process, so if the check fails, wait a few minutes and try again.

Grant Dataform access to BigQuery.

## Task 6. Execute the workflow

1. In the Console, go to **Navigation Menu** > **BigQuery** > **Dataform**.
2. Click on **quickstart-repository** to open the repository.
3. Click on **quickstart-workspace** to open the development workspace.
4. On the **quickstart-workspace** page, click **START EXECUTION**.
5. In the **Authentication** section, select `Execute with user credentials of student-xx-xxxxxxxxxxxx@qwiklabs.net`.
6. Click the drop down labeled **Select actions to execute**.
7. Pick **Select all** from the drop down list. Now click **OK**
8. Leave all other items as the default values.
9. Click **START EXECUTION** at the bottom of the page.
10. Accept the sign in as your student account. On the next page of the sign in scroll to the bottom and click **Allow**.

Dataform uses the default repository settings to create the
    contents of your workflow in a BigQuery dataset called `dataform`.

### Test completed task

Click **Check my progress** to verify the objective.

Create and execute the SQL workflow.

### View execution logs

1. On the **quickstart-workspace** page, click **EXECUTIONS** to open the Executions pane.
2. To view details of your execution, click the latest execution.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650801
ID: `0d3d6135e417108c` | Provenance: `extracted_page`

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

## 34. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650802

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650802
ID: `54d6377e59bedddc` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650802

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650802/start)

Previous

Next

## 35. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650803, https://www.youtube.com/watch?v=7pWRmItGJhg

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650803
ID: `cfe98d23a627a586` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650803

Previous

Mark as completed
Next

### [video_transcript] Video 7pWRmItGJhg
Source: https://www.youtube.com/watch?v=7pWRmItGJhg
Time: 0.4-31.74s | https://www.youtube.com/watch?v=7pWRmItGJhg&t=0s
ID: `551892c9eb6865a9` | Provenance: `whisper_hq`

Welcome to the Extract, Transform, and Load data pipeline pattern module. In this module, first, you review the baseline extract, transform, and load architecture diagram. Second, you look at the GUI tools on Google Cloud used for ETL data pipelines. Third, you review batch data processing using Managed Service for Apache Spark. Next, you review streaming data processing options on Google Cloud. Finally, you examine the role Bigtable plays in data pipelines.

## 36. Extract, Transform, and Load (ETL) Architecture (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650804, https://www.youtube.com/watch?v=NMg0TBAVcN4

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Extract, Transform, and Load (ETL) Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650804
ID: `d278ec454f423eff` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Extract, Transform, and Load (ETL) Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650804

Previous

Mark as completed
Next

### [video_transcript] Video NMg0TBAVcN4
Source: https://www.youtube.com/watch?v=NMg0TBAVcN4
Time: 0.45-40.42s | https://www.youtube.com/watch?v=NMg0TBAVcN4&t=0s
ID: `f6dfee5b8df4fc2b` | Provenance: `whisper_hq`

The extract, transform, and load data pipeline pattern focuses on data being adjusted or transformed prior to being loaded into BigQuery. Google Cloud offers a variety of services to handle distributed data processing. For developers who prefer visual interfaces, there are user-friendly tools like Dataprep and Cloud Data Fusion. If you favor open-source frameworks, Managed Service for Apache Spark and Dataflow are an option. And to streamline your workflows, template support is provided across various stages of data processing, from extraction and loading to full-fledged transformation.

## 37. Google Cloud GUI Tools for ETL Data Pipelines (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650805, https://www.youtube.com/watch?v=OTA0pp8B5Bw

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Google Cloud GUI Tools for ETL Data Pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650805
ID: `8244110db0d633a7` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Google Cloud GUI Tools for ETL Data Pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650805

Previous

Mark as completed
Next

### [video_transcript] Video OTA0pp8B5Bw
Source: https://www.youtube.com/watch?v=OTA0pp8B5Bw
Time: 1.94-104.64s | https://www.youtube.com/watch?v=OTA0pp8B5Bw&t=1s
ID: `2fbfe8863df07154` | Provenance: `whisper_hq`

DataPrep by Trifacta simplifies data transformation by offering a serverless, no-code solution. It connects to various data sources, provides pre-built transformation functions, and allows users to chain these functions together into recipes. The resulting transformation flows can be executed seamlessly with Dataflow, while also providing capabilities for scheduling and monitoring. Data Prep provides a visual interface where you can see the impact of your data transformations before applying them. It also offers intelligent suggestions to help you refine your data cleaning and preparation process, like extracting specific values or replacing patterns within your data. Cloud Data Fusion is a user-friendly, GUI-based tool designed for enterprise data integration. Cloud Data Fusion seamlessly connects to various data sources, both on-premises and in the cloud. You can build data pipelines without coding using its drag-and-drop interface and pre-built transformations. The platform is extensible, allowing for custom plugins, and it executes on powerful Hadoop Spark clusters for efficient processing. Cloud Data Fusion Studio easily allows the creation of data pipelines with visual tools. The example pipeline shows two SAP tables being used as data sources. The two tables are joined together and then one outbound leg is written to a cloud storage bucket. The other leg undergoes an addDatetime transformation and is outputted to BigQuery. The pipeline also highlights the ability to preview data at different stages.

## 38. Batch Data Processing Using Managed Service for Apache Spark (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650806, https://www.youtube.com/watch?v=beCKFkK5dzI

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Batch Data Processing Using Managed Service for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650806
ID: `af64afeb10b8440c` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Batch Data Processing Using Managed Service for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650806

Previous

Mark as completed
Next

### [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 0.4-116.62s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=0s
ID: `a4d4c66d56bd44e2` | Provenance: `whisper_hq`

Managed service for Apache Spark allows you to seamlessly run your Apache Hadoop and Spark workloads on Google Cloud. You can leverage HDFS data stored on cloud storage and use managed service for Apache Spark to perform transformations with Spark jobs. The results can then be easily stored in various destinations like cloud storage, BigQuery, or NoSQL databases like Bigtable, all within the Google Cloud ecosystem. Managed Service for Apache Spark is Google Cloud's managed service for data processing using Hadoop and Spark. It offers flexibility with runtimes on Compute Engine, GKE, and Serverless Spark, and provides a rich open-source ecosystem. Managed Service for Apache Spark simplifies cluster management with workflow templates, autoscaling, and the option for both permanent and ephemeral clusters. It also integrates seamlessly with other Google Cloud Storage services, eliminating the need for disk-based HDFS. Managed service for Apache Spark clusters on Compute Engine offer flexible storage options. Clusters can utilize HDFS on persistent disks for cluster storage or leverage other Google Cloud Storage services, like Cloud Storage for persistent data. Additionally, managed service for Apache Spark integrates with BigQuery and Bigtable using connectors, enabling seamless interaction with these data stores. This setup allows users to choose the most suitable storage solution for their specific needs while taking advantage of Managed Service for Apache Spark's processing capabilities. Managed Service for Apache Spark workflow templates allow you to define and manage complex data processing workflows with dependencies between jobs. You can specify these workflows in a YAML file, providing details about the jobs like Hadoop or Spark,

### [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 116.62-235.47s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=116s
ID: `619fa8768fa7af5c` | Provenance: `whisper_hq`

their order of execution, and any required parameters. These templates can then be submitted to Google Cloud using the gcloud command line tool, where they will be executed on either a managed ephemeral cluster or an existing predefined cluster. Apache Spark is a versatile framework for data processing, offering various capabilities through its components like Spark SQL for structured data, Spark Streaming for real-time data, MLlib for machine learning, and GraphX for graph processing. Spark supports multiple languages, including R, SQL, Python, Scala, and Java, making it accessible to a wide range of users. With these features, Spark excels in tasks like data engineering, machine learning, analytics, and many more. Managed service for Apache Spark Serverless simplifies Spark workload execution by eliminating cluster management. It offers automatic scaling, cost efficiency with pay-per-execution pricing, faster deployment, and no resource contention. Users can focus solely on writing and executing their code, making it ideal for various Spark use cases, like batch processing, interactive notebooks, and Gemini Enterprise Agent Platform pipelines. Managed service for Apache Spark Serverless offers two main execution modes, serverless for batches and serverless for interactive notebook sessions. Batches are submitted using the gcloud command line tool and are ideal for automated or scheduled jobs. Interactive sessions leverage JupyterLab, either locally or within the Google Cloud environment, for interactive development and exploration. The platform also supports features like BigQuery external procedures, templates, custom containers, and a pay-as-you-go pricing model. Managed service for Apache Spark serverless

### [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 235.47-296.57s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=235s
ID: `93fb24922fe322ef` | Provenance: `whisper_hq`

It seamlessly integrates with various Google Cloud services, enhancing its functionality and usability. It leverages managed service for Apache Spark History Server and Dataproc Metastore for persistent storage and metadata management. It interacts with BigQuery for data warehousing and analytics, and with Gemini Enterprise Agent Platform Workbench for machine learning tasks. Additionally, it utilizes cloud storage and other storage services for data storage and retrieval. Behind the scenes, it creates and manages ephemeral clusters for efficient job execution. The lifecycle of an interactive notebook session begins with its creation, where various configurations like runtime version and network settings are defined. Once active, the session allows for code development and execution, with the kernel transitioning between idle and busy states. The session eventually reaches a shutdown phase, either manually triggered or due to inactivity, leading to the kernel being shut down and its state becoming unknown.

## 39. Lab Intro: Use Serverless for Apache Spark to Load BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650807, https://www.youtube.com/watch?v=c0nuV3HM33Q

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Lab Intro: Use Serverless for Apache Spark to Load BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650807
ID: `8f796f1579132d5b` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Lab Intro: Use Serverless for Apache Spark to Load BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650807

Previous

Mark as completed
Next

### [video_transcript] Video c0nuV3HM33Q
Source: https://www.youtube.com/watch?v=c0nuV3HM33Q
Time: 0.88-17.88s | https://www.youtube.com/watch?v=c0nuV3HM33Q&t=0s
ID: `79becc94409c3f55` | Provenance: `whisper_hq`

In this lab, you use serverless for Apache Spark to load BigQuery. First, you configure the environment. Next, you download lab assets. You then configure and execute the Spark code. Finally, you view the data in BigQuery.

## 40. Use Serverless for Apache Spark to Load BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650808

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `63a142b55a4865e7` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650808

#### Checkpoints

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

Complete environment configuration tasks

Check my progress

/ 30

Download lab assets

Check my progress

/ 20

Configure and execute the Spark code

Check my progress

/ 30

Confirm that the data is loaded into BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Serverless for Apache Spark is a fully-managed service that makes it easier to run open source data processing and analytics workloads without the need to manage infrastructure or manually tune workloads.

Serverless for Spark provides an optimized environment designed to easily move existing Spark workloads to Google Cloud.

In this lab you will run a Batch workload on the Serverless for Apache Spark environment. The workload will use a template to process an Avro file to create and load a BigQuery table.

### What you'll do

- Configure the environment
- Download lab assets
- Configure and execute the Spark code
- View data in BigQuery

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `dd6dd735541c5691` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `83c10a46066e6b53` | Provenance: `extracted_page`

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
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `4f040b6870dbce60` | Provenance: `extracted_page`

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

## Task 1. Complete environment configuration tasks

First, you're going to perform a few environment configuration tasks to support the execution of a Serverless for Apache Spark workload.

1. In the Cloud Shell, run the following command to enable Private IP Access:

gcloud compute networks subnets update default --region={{{project\_0.default\_region |REGION}}} --enable-private-ip-google-access

2. Use the following command to create a new Cloud Storage bucket as a staging location:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}

3. Use the following command to create a new Cloud Storage bucket as temporary location for BigQuery while it creates and loads a table:

gsutil mb -p {{{project\_0.project\_id |PROJECT\_ID}}} gs://{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp

4. Create a BQ dataset to store the data.

bq mk -d loadavro

Complete environment configuration tasks

## Task 2. Download lab assets

Next, you're going to download a few assets necessary to complete the lab into lab provided Compute Engine VM. You will perform the rest of the steps in the lab inside the Compute Engine VM.

1. From the Navigation menu click on **Compute Engine**. Here you'll see a linux VM provisioned for you. Click the **SSH** button next to the **lab-vm** instance.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `217cfe6434f986d8` | Provenance: `extracted_page`

2. At the VM terminal prompt, download the Avro file that will be processed for storage in BigQuery.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

3. Next, move the Avro file to the staging Cloud Storage bucket you created earlier.

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

4. Download an archive containing the Spark code to be executed against the Serverless environment.

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/dataproc-templates.zip

5. Extract the archive.

unzip dataproc-templates.zip

6. Change to the Python directory.

cd dataproc-templates/python

Download lab assets

## Task 3. Configure and execute the Spark code

Next, you're going to set a few environment variables into **VM instance terminal** and execute a Spark template to load data into BigQuery.

1. Set the following environment variables for the Serverless for Apache Spark environment.

export GCP\_PROJECT={{{project\_0.project\_id |PROJECT\_ID}}}
export REGION={{{project\_0.default\_region |REGION}}}
export GCS\_STAGING\_LOCATION=gs://{{{project\_0.project\_id |PROJECT\_ID}}}
export JARS=gs://cloud-training/dataengineering/lab\_assets/idegc/spark-bigquery\_2.12-20221021-2134.jar

2. Run the following code to execute the Spark Cloud Storage to BigQuery template to load the Avro file in to BigQuery.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `a6a7e380b6513837` | Provenance: `extracted_page`

./bin/start.sh \
-- --template=GCSTOBIGQUERY \
--gcs.bigquery.input.format="avro" \
--gcs.bigquery.input.location="gs://{{{project\_0.project\_id |PROJECT\_ID}}}" \
--gcs.bigquery.input.inferschema="true" \
--gcs.bigquery.output.dataset="loadavro" \
--gcs.bigquery.output.table="campaigns" \
--gcs.bigquery.output.mode=overwrite\
--gcs.bigquery.temp.bucket.name="{{{project\_0.project\_id |PROJECT\_ID}}}-bqtemp"
**Note:** You may safely ignore any warning stating: **WARN FileStreamSink: Assume no metadata directory. Error while looking for metadata directory in the path...** Because this is a small test, a metadata directory is not required.
**Note:** If you see an error message stating that the batch job has failed, please wait, then re-run the command until the job succeeds.

Configure and execute the Spark code

## Task 4. Confirm that the data was loaded into BigQuery

Now that you have successfully executed the Spark template, it is time to examine the results in BigQuery.

1. View the data in the new table in BigQuery.

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'

2. The query should return results similiar to the following:

Example output:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650808
ID: `2dcc50faaf96e50b` | Provenance: `extracted_page`

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

Confirm that the data is loaded into BigQuery

## Congratulations!

You successfully executed a Batch workload using Serverless for Apache Spark for Spark to load an Avro file into a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 41. Streaming Data Processing Options (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650809, https://www.youtube.com/watch?v=rek-d-yznOE

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Streaming Data Processing Options | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650809
ID: `f985429f2ae6c6f4` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Streaming Data Processing Options | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650809

Previous

Mark as completed
Next

### [video_transcript] Video rek-d-yznOE
Source: https://www.youtube.com/watch?v=rek-d-yznOE
Time: 0.5-127.4s | https://www.youtube.com/watch?v=rek-d-yznOE&t=0s
ID: `fe169e63fb7e8447` | Provenance: `whisper_hq`

Let's discuss different streaming data processing options. Batch processing involves analyzing a fixed set of stored data, suitable for tasks like payroll or billing systems. On the other hand, streaming data processing handles a continuous flow of data from various sources, making it ideal for real-time applications like fraud or intrusion detection. Streaming ETL workloads on Google Cloud involve the continuous ingestion of event data, often through PubSub. This data is often processed in real-time using Dataflow, allowing for transformations and enrichment. Finally, the processed data is loaded into various destinations, like BigQuery for analytics, enabling near real-time insights, or Bigtable for NoSQL storage. can efficiently manage high volumes of event data. PubSub acts as a central hub, receiving events like new employee or new contractor from various sources. PubSub then distributes these events to relevant systems like badge activation, facilities, and account provisioning, ensuring reliable delivery and enabling decoupled asynchronous communication between systems. Dataflow leverages the Apache Beam programming framework to efficiently process both batch and streaming data this unified approach simplifies development allowing you to use languages like java python or go dataflow seamlessly integrates with other google cloud services and offers features like a pipeline runner serverless execution templates and notebooks for a streamlined experience this code example demonstrates how to use apache beam to stream messages from pub sub transform them using a parsing function and then write the results into to BigQuery. The readFromPubSub function retrieves messages, beam.map applies the parsing transformation, and writeToBigQuery loads the transformed data

### [video_transcript] Video rek-d-yznOE
Source: https://www.youtube.com/watch?v=rek-d-yznOE
Time: 127.4-160.24s | https://www.youtube.com/watch?v=rek-d-yznOE&t=127s
ID: `1c7d9d834cfe44f5` | Provenance: `whisper_hq`

into a specified BigQuery table, creating the table if necessary and appending new data to it. Dataflow templates allow you to create reusable pipelines for recurring tasks. You can separate the pipeline design from its deployment, making it easier to manage and update. By using parameters, you can customize the pipeline for different inputs, increasing its versatility. These templated pipelines can be easily deployed through various methods, and Google provides pre-built templates for common scenarios.

## 42. Bigtable and Data Pipelines (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650810, https://www.youtube.com/watch?v=-SG-TlUmnQI

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Bigtable and Data Pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650810
ID: `2d0a97b8b5a37ed1` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Bigtable and Data Pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650810

Previous

Mark as completed
Next

### [video_transcript] Video -SG-TlUmnQI
Source: https://www.youtube.com/watch?v=-SG-TlUmnQI
Time: 0.4-74.8s | https://www.youtube.com/watch?v=-SG-TlUmnQI&t=0s
ID: `9fdfab0160f0b875` | Provenance: `whisper_hq`

Bigtable is an excellent choice for handling streaming data pipelines that require millisecond-level latency analytics. Bigtable utilizes a wide column data model with column families, allowing for flexible schema design. Row keys serve as efficient indexes for quick data access. Bigtable's high throughput and low latency capabilities make it suitable for applications like time series data, IoT, financial data, and machine learning, especially when dealing with large datasets. In summary, Google Cloud provides various services for ETL processing. Dataprep is ideal for data wrangling tasks and offers a serverless option. Cloud Data Fusion excels at data integration, particularly in hybrid and multi-cloud environments, utilizing the open-source CDAP framework. Managed service for Apache Spark handles ETL workloads with support for Hadoop, Spark, and other open-source tools, with Serverless Spark as a serverless option. Lastly, Dataflow, built on Apache Beam, is recommended for both batch and streaming ETL workloads and provides a serverless architecture.

## 43. Lab Intro: Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650811, https://www.youtube.com/watch?v=rrVvGpU0WTc

### [page] The Extract, Transform, and Load Data Pipeline Pattern - Lab Intro: Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650811
ID: `5e102ec5e408c719` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Lab Intro: Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650811

Previous

Mark as completed
Next

### [video_transcript] Video rrVvGpU0WTc
Source: https://www.youtube.com/watch?v=rrVvGpU0WTc
Time: 1.18-20.58s | https://www.youtube.com/watch?v=rrVvGpU0WTc&t=1s
ID: `4639cd9b321035f0` | Provenance: `whisper_hq`

In this lab, you create a streaming data pipeline for a real-time dashboard with Dataflow. You create a Dataflow job from a template. You then monitor a pipeline loading data into BigQuery. After that, you examine the data loaded using SQL. Finally, you visualize key metrics using Data Studio.

## 44. Creating a Streaming Data Pipeline for a Real-Time Dashboard with Dataflow (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650812

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `6eb5b4561e045c7d` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650812

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

In this lab, you own a fleet of New York City taxi cabs and are looking to monitor how well your business is doing in real-time. You build a streaming data pipeline to capture taxi revenue, passenger count, ride status, and much more, and then visualize the results in a management dashboard.

## Objectives

In this lab you learn how to:

- Create a Dataflow job from a template
- Stream a Dataflow pipeline into BigQuery
- Monitor a Dataflow pipeline in BigQuery
- Analyze results with SQL
- Visualize key metrics in Data Studio

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `b4062923073eb143` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `1706c6b22b0b3b0c` | Provenance: `extracted_page`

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

## Task 1. Create a BigQuery dataset

In this task, you create the `taxirides` dataset. You have two different options which you can use to create this, using the Google Cloud Shell or the Google Cloud Console.

In this lab you will be using an extract of the [NYC Taxi & Limousine Commission’s open dataset](https://data.cityofnewyork.us/). A small, comma-separated, datafile will be used to simulate periodic updates of taxi data.

[BigQuery](https://cloud.google.com/bigquery/) is a serverless data warehouse. Tables in BigQuery are organized into datasets. In this lab, taxi data will flow from the standalone file via Dataflow to be stored in BigQuery. With this configuration, any new datafile deposited into the source Cloud Storage bucket would automatically be processed for loading.

Use one of the following options to create a new BigQuery dataset:

### Option 1: The command-line tool

1. In **Cloud Shell** (), run the following command to create the `taxirides` dataset.

bq --location={{{project\_0.default\_region|Region}}} mk taxirides

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `03fb32727d39f10b` | Provenance: `extracted_page`

2. Run this command to create the `taxirides.realtime` table (empty schema that you will stream into later).

bq --location={{{project\_0.default\_region|Region}}} mk \
--time\_partitioning\_field timestamp \
--schema ride\_id:string,point\_idx:integer,latitude:float,longitude:float,\
timestamp:timestamp,meter\_reading:float,meter\_increment:float,ride\_status:string,\
passenger\_count:integer -t taxirides.realtime

### Option 2: The BigQuery Console UI

**Note:** Skip these steps if you created the tables using the command line.

1. In the Google Cloud console, in the **Navigation menu**(), click **BigQuery**.
2. If you see the Welcome dialog, click **Done**.
3. Click on **View actions** () next to your Project ID, and then click **Create dataset**.
4. In Dataset ID, type **taxirides**.
5. In Data location, select:

{{{project\_0.default\_region|Region}}}

then click **Create Dataset**.

6. In the Explorer pane, click **expand node** () to reveal the new taxirides dataset.
7. Click on **View actions** () next to the **taxirides** dataset, and then click **Open**.
8. Click **Create Table**.
9. In Table, type **realtime**
10. For the schema, click **Edit as text** and paste in the following:

ride\_id:string,
point\_idx:integer,
latitude:float,
longitude:float,
timestamp:timestamp,
meter\_reading:float,
meter\_increment:float,
ride\_status:string,
passenger\_count:integer

11. In **Partition and cluster settings**, select **timestamp**.
12. Click **Create Table**.

## Task 2. Copy required lab artifacts

In this task, you move the required files to your Project.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `28a4cbe339e20ee3` | Provenance: `extracted_page`

[Cloud Storage](https://cloud.google.com/storage/) allows world-wide storage and retrieval of any amount of data at any time. You can use Cloud Storage for a range of scenarios including serving website content, storing data for archival and disaster recovery, or distributing large data objects to users via direct download.

A Cloud Storage bucket was created for you during lab start up.

1. In **Cloud Shell** (), run the following commands to move files needed for the Dataflow job.

gcloud storage cp gs://cloud-training/bdml/taxisrcdata/schema.json gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/transform.js gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js
gcloud storage cp gs://cloud-training/bdml/taxisrcdata/rt\_taxidata.csv gs://{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

## Task 3. Set up a Dataflow Pipeline

In this task, you set up a streaming data pipeline to read files from your Cloud Storage bucket and write data to BigQuery.

[Dataflow](https://cloud.google.com/dataflow/) is a serverless way to carry out data analysis.

### Restart the connection to the Dataflow API.

1. In the Cloud Shell, run the following commands to ensure that the Dataflow API is enabled cleanly in your project.

gcloud services disable dataflow.googleapis.com
gcloud services enable dataflow.googleapis.com

### Create a new streaming pipeline:

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. In the top menu bar, click **Create Job From Template**.
3. Type **streaming-taxi-pipeline** as the Job name for your Dataflow job.
4. In **Regional endpoint**, select

{{{project\_0.default\_region|Region}}}

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `103127f31054b460` | Provenance: `extracted_page`

5. In **Dataflow template**, select the **Cloud Storage Text to Bigquery (Stream)** template under **Process Data Continuously (stream)**.

**Note**: Make sure to select the template option which matches with the parameters listed below.

6. In **Cloud Storage Input File(s)**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/rt\_taxidata.csv

7. In **Cloud Storage location of your BigQuery schema file, described as a JSON**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/schema.json

8. In **BigQuery Output table**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}:taxirides.realtime

9. In **Temporary directory for BigQuery loading process**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

10. Click **Required Parameters**.
11. In **Temporary location**, used for writing temporary files, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp

12. In **JavaScript UDF path in Cloud Storage**, paste or type:

{{{project\_0.project\_id|Project\_ID}}}-bucket/tmp/transform.js

13. In **JavaScript UDF name**, paste or type:

transform

14. In **Max workers**, type **2**
15. In **Number of workers**, type **1**
16. Uncheck **Use default machine type**.
17. Under **General purpose**, choose the following:

Series: **E2**   
Machine type: **e2-medium (2 vCPU, 4 GB memory)**

18. Click **Run Job**.

A new streaming job has started! You can now see a visual representation of the data pipeline. It will take 3 to 5 minutes for data to begin moving into BigQuery.

**Note**: If the dataflow job fails for the first time then re-create a new job template with new job name and run the job.

## Task 4. Analyze the taxi data using BigQuery

In this task, you analyze the data as it is streaming.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `ed17824b2e8ab360` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. If the Welcome dialog appears, click **Done**.
3. In the Query Editor, type the following, and then click **Run**:

SELECT \* FROM taxirides.realtime LIMIT 10
**Note:** If no records are returned, wait another minute and re-run the above query (Dataflow takes 3-5 minutes to setup the stream).

Your output will look similar to the following:

## Task 5. Perform aggregations on the stream for reporting

In this task, you calculate aggregations on the stream for reporting.

1. In the **Query Editor**, clear the current query.
2. Copy and paste the following query, and then click **Run**.

WITH streaming\_data AS (
SELECT
timestamp,
TIMESTAMP\_TRUNC(timestamp, HOUR, 'UTC') AS hour,
TIMESTAMP\_TRUNC(timestamp, MINUTE, 'UTC') AS minute,
TIMESTAMP\_TRUNC(timestamp, SECOND, 'UTC') AS second,
ride\_id,
latitude,
longitude,
meter\_reading,
ride\_status,
passenger\_count
FROM
taxirides.realtime
ORDER BY timestamp DESC
LIMIT 1000
)
# calculate aggregations on stream for reporting:
SELECT
ROW\_NUMBER() OVER() AS dashboard\_sort,
minute,
COUNT(DISTINCT ride\_id) AS total\_rides,
SUM(meter\_reading) AS total\_revenue,
SUM(passenger\_count) AS total\_passengers
FROM streaming\_data
GROUP BY minute, timestamp
**Note**: Ensure Dataflow is registering data in BigQuery before proceeding to the next task.

The result shows key metrics by the minute for every taxi drop-off.

3. Click **Save > Save query**.
4. In the Save query dialog, in the **Name** field, type **My Saved Query**.
5. In **Region**, ensure that the region matches the Google Skills Lab Region.
6. Click **Save**.

## Task 6. Stop the Dataflow Job

In this task, you stop the Dataflow job to free up resources for your project.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `610bc2499d5b8b63` | Provenance: `extracted_page`

1. In the Cloud console, in the **Navigation menu** (), click **View all Products** > **Analytics** > **Dataflow**.
2. Click the **streaming-taxi-pipeline**, or the new job name.
3. Click **Stop**, and then select **Cancel > Stop Job**.

## Task 7. Create a real-time dashboard

In this task, you create a real-time dashboard to visualize the data.

1. In the Cloud console, in the **Navigation menu** (), click **BigQuery**.
2. In the Explorer Pane, expand your **Project ID**.
3. Expand **Queries**, and then click **My Saved Query**.

Your query is loaded in to the query editor.

4. Click **Run**.
5. In the Query results section, click **Open in > Data Studio**.

Data Studio Opens. Click **Get started**.
6. In the Data Studio window, click your bar chart.

(

The Chart pane appears.

7. Click **Add a chart**, and then select **Combo chart**.
8. In the Setup pane, in Data Range Dimension, hover over **minute (Date)** and click **X** to remove it.
9. In the Data pane, click **dashboard\_sort** and drag it to **Setup > Data Range Dimension > Add dimension**.
10. In **Setup > Dimension**, click **minute**, and then select **dashboard\_sort**.
11. In **Setup > Metric**, click **dashboard\_sort**, and then select **total\_rides**.
12. In **Setup > Metric**, click **Record Count**, and then select **total\_passengers**.
13. In **Setup > Metric**, click **Add metric**, and then select **total\_revenue**.
14. In **Setup > Sort**, click **total\_rides**, and then select **dashboard\_sort**.
15. In **Setup > Sort**, click **Ascending**.

Your chart should look similar to this:

**Note:** Visualizing data at a minute-level granularity is currently not supported in Data Studio as a timestamp. This is why we created our own dashboard\_sort dimension.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `35256bf4f31a32ed` | Provenance: `extracted_page`

16. When you're happy with your dashboard, click **Save and share** to save this data source.
17. If prompted to complete your account setup, type your country and company details, agree to the terms and conditions, and then click **Continue**.
18. If prompted which updates you want to receive, answer **no** to all, then click **Continue**.
19. If prompted with the **Review data access before saving** window, click **Acknowledge and save**.
20. If prompted to choose an account select your **Student Account**.
21. Whenever anyone visits your dashboard, it will be up-to-date with the latest transactions. You can try it yourself by clicking **More options** (), and then **Refresh data**.

## Task 8. Create a time series dashboard

In this task, you create a time series chart.

1. Click this [Data Studio link](https://lookerstudio.google.com) to open Data Studio in a new browser tab.
2. On the **Reports** page, in the **Start with a Template** section, click the **[+] Blank Report** template.
3. A new, empty report opens with the **Add data to report** window.
4. From the list of **Google Connectors**, select the **BigQuery** tile.
5. Click **Custom Query**, and then select your ProjectID. This should appear in the following format, **qwiklabs-gcp-xxxxxxx**.
6. In Enter Custom Query, paste the following query:

SELECT
\*
FROM
taxirides.realtime
WHERE
ride\_status='enroute'

7. Click **Add > Add To Report**.

A new untitled report appears. It may take up to a minute for the screen to finish refreshing.

### Create a time series chart

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650812
ID: `b77ad0e26a6f1676` | Provenance: `extracted_page`

1. In the **Data** pane, click **Add a Field** > **Add calculated field**.
2. Click **All Fields** on the left corner.
3. Change the **timestamp** field type to **Date & Time > Date Hour Minute (YYYYMMDDhhmm)**.
4. In the change timestamp dialog, click **Continue**, and then click **Done**.
5. In the top menu, click **Add a chart**.
6. Choose **Time series chart**.
7. Position the chart in the bottom left corner - in the blank space.
8. In **Setup > Dimension**, click **timestamp (Date)**, and then select
   **timestamp**.
9. In **Setup > Dimension**, click **timestamp**, and then select **calendar**.
10. In **Data Type**, select **Date & Time** > **Date Hour Minute**.
11. Click outside the dialog to close it. You do not need to add a name.
12. In **Setup > Metric**, click **Record Count**, and then select **meter reading**.

## Congratulations!

In this lab, you used Dataflow to stream data through a pipeline into BigQuery.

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

## 45. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650813

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650813
ID: `dedd4ed0265fc0c4` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650813

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650813/start)

Previous

Next

## 46. Module Introduction (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650814, https://www.youtube.com/watch?v=p3y94vRF2sE

### [page] Automation Techniques - Module Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650814
ID: `7e388df3b12027ef` | Provenance: `extracted_page`

# Automation Techniques - Module Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650814

Previous

Mark as completed
Next

### [video_transcript] Video p3y94vRF2sE
Source: https://www.youtube.com/watch?v=p3y94vRF2sE
Time: 0.0-31.41s | https://www.youtube.com/watch?v=p3y94vRF2sE&t=0s
ID: `c3bb58c59b86086a` | Provenance: `whisper_hq`

In this module, we discuss automation techniques. First, you review the automation patterns and options available for pipelines. Second, you explore Cloud Scheduler and workflows. Then, you review the functionality and use cases for Managed Service for Apache Airflow, commonly referred to as Managed Airflow. Next, you review the capabilities of Cloud Run functions. Finally, you look at the functionality and automation use cases for EventArc.

## 47. Automation Patterns and Options for Pipelines (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650815, https://www.youtube.com/watch?v=wt45ciEnOQo

### [page] Automation Techniques - Automation Patterns and Options for Pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650815
ID: `4119be37daadeca2` | Provenance: `extracted_page`

# Automation Techniques - Automation Patterns and Options for Pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650815

Previous

Mark as completed
Next

### [video_transcript] Video wt45ciEnOQo
Source: https://www.youtube.com/watch?v=wt45ciEnOQo
Time: 0.36-58.32s | https://www.youtube.com/watch?v=wt45ciEnOQo&t=0s
ID: `0440e15dd126ba0a` | Provenance: `whisper_hq`

Let's start with automation patterns and options for pipelines. On Google Cloud, ELT and ETL workloads can be automated for recurring execution. For example, in a scheduled ELT, a defined schedule triggers data extraction from BigQuery, transformation via dataform, and loading back into BigQuery. Meanwhile, in the example shown for an event-driven ETL, a file upload to cloud storage initiates batch process using managed service for Apache Spark, culminating in data landing in cloud storage. Google Cloud offers a suite of services to automate and orchestrate your workloads. For scheduled tasks or one-off jobs, you can leverage Cloud Scheduler and Managed Airflow. If your workflows require orchestration, Managed Airflow is the ideal choice. To trigger actions based on events, consider using Cloud Run Functions or EventArc.

## 48. Cloud Scheduler and Workflows (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650816, https://www.youtube.com/watch?v=yJAn2xVE2bA

### [page] Automation Techniques - Cloud Scheduler and Workflows | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650816
ID: `a0f47f5553d1d491` | Provenance: `extracted_page`

# Automation Techniques - Cloud Scheduler and Workflows | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650816

Previous

Mark as completed
Next

### [video_transcript] Video yJAn2xVE2bA
Source: https://www.youtube.com/watch?v=yJAn2xVE2bA
Time: 0.72-51.5s | https://www.youtube.com/watch?v=yJAn2xVE2bA&t=0s
ID: `4f8d76721059830e` | Provenance: `whisper_hq`

Cloud Scheduler empowers you to automate tasks by invoking your workloads at specified, recurring intervals. It grants you the flexibility to define both the frequency and precise time of day for job execution. Triggers can be based on HTTPS calls, App Engine HTTP calls, PubSub messages, or workflows. Cloud Scheduler can be used to trigger a dataform SQL workflow. workflow. In the example code, a scheduled job in Cloud Scheduler initiates the process, defined in a YAML config file. The workflow involves two main steps, creating a compilation result from your dataform code, and then triggering a workflow invocation using that result, ensuring only specific parts of your Dataform project execute based on included tags.

## 49. Managed Service for Apache Airflow (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650817, https://www.youtube.com/watch?v=-dW72nXOXMs

### [page] Automation Techniques - Managed Service for Apache Airflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650817
ID: `01714e036e4f95cc` | Provenance: `extracted_page`

# Automation Techniques - Managed Service for Apache Airflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650817

Previous

Mark as completed
Next

### [video_transcript] Video -dW72nXOXMs
Source: https://www.youtube.com/watch?v=-dW72nXOXMs
Time: 0.9-93.41s | https://www.youtube.com/watch?v=-dW72nXOXMs&t=0s
ID: `ac1923eed40f8e64` | Provenance: `whisper_hq`

Managed Airflow acts as a central orchestrator, seamlessly integrating your pipelines across diverse systems, whether on Google Cloud, on-premises, or even multi-cloud environments. Managed Airflow leverages Apache Airflow, incorporating essential elements like operators, tasks, and dependencies to define and manage your workflows. Additionally, Managed Airflow offers robust features for triggering, monitoring, and logging, ensuring comprehensive control over your pipeline executions. Developing and executing workflows using Apache Airflow and Managed Airflow is easily done using Python. First, you leverage Apache Airflow operators to craft your directed acyclic graph, or DAG, defining the tasks and their dependencies. Next, the DAG is deployed to Managed Airflow, which handles the parsing and scheduling of your workflow. Managed Airflow further manages the execution of your tasks, incorporating features like error handling, retries, and monitoring to ensure smooth operation. With minimal effort, Managed Airflow can be used to run a data analytics DAG. In the example code, the workflow retrieves a file from cloud storage, loads it into BigQuery, and then performs a join operation with an existing BigQuery table. table. The joined results are then inserted into a new BigQuery table. Finally, Manage Service for Apache Spark is used for further data transformation.

## 50. Cloud Run Functions (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650818, https://www.youtube.com/watch?v=UdtAa7t--n0

### [page] Automation Techniques - Cloud Run Functions | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650818
ID: `24947c59be73b935` | Provenance: `extracted_page`

# Automation Techniques - Cloud Run Functions | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650818

Previous

Mark as completed
Next

### [video_transcript] Video UdtAa7t--n0
Source: https://www.youtube.com/watch?v=UdtAa7t--n0
Time: 0.59-61.03s | https://www.youtube.com/watch?v=UdtAa7t--n0&t=0s
ID: `6fa9193805b1dad7` | Provenance: `whisper_hq`

Cloud Run functions allow you to execute code in response to various Google Cloud events. These events can originate from sources like HTTP requests, PubSub messages, cloud storage changes, Firestore updates, or custom events through EventArc. When triggered, a Cloud Run function provides a serverless execution environment where your code runs, supporting multiple programming languages for flexibility. Cloud Run functions easily automate routine tasks on Google Cloud. In the example code, a managed service for Apache Spark workflow template is triggered after a file is uploaded to Cloud Storage. A Cloud Run function is used to capture the Cloud Storage new file event and call the Dataproc API. The Dataproc API then executes the specified workflow template, using the uploaded file as an input parameter. parameter. The final result of the workflow execution is stored in cloud storage.

## 51. Eventarc (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650819, https://www.youtube.com/watch?v=MhatTPM4xAk

### [page] Automation Techniques - Eventarc | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650819
ID: `962d140ad77191cf` | Provenance: `extracted_page`

# Automation Techniques - Eventarc | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650819

Previous

Mark as completed
Next

### [video_transcript] Video MhatTPM4xAk
Source: https://www.youtube.com/watch?v=MhatTPM4xAk
Time: 0.56-97.11s | https://www.youtube.com/watch?v=MhatTPM4xAk&t=0s
ID: `9d79ad73cf94ff45` | Provenance: `whisper_hq`

Event Arc enables the creation of a unified, event-driven architecture for loosely coupled services. Event Arc connects various event sources, including Google Cloud Services, third-party systems, and custom events via PubSub, to a range of event targets like Cloud Run functions and more. By using a standardized cloud event message format, Event Arc simplifies the integration of diverse systems and facilitates the development of responsive, scalable applications. EventArc enables deep monitoring of logging and other events which occur less frequently on Google Cloud. In the example code, EventArc is used to trigger actions in response to data insertion events in BigQuery. When an insert operation occurs in a BigQuery table, it generates a Cloud Audit Log event. EventArc can capture this event and initiate various actions, such as rebuilding a dashboard, retraining an ML model, or executing any other custom action based on the specific requirements. In summary, there are various Google Cloud data-related automation options. Cloud Scheduler and Managed Airflow are suitable for scheduled or manual triggers, while Cloud Run Functions and EventArc are event-driven. Cloud Scheduler offers low coding effort with YAML, and Managed Airflow requires medium effort with Python. Cloud Run functions support multiple languages, while Event Arc is language agnostic. As a final note, all options except Managed Airflow are serverless.

## 52. Lab Intro: Use Cloud Run Functions to Load BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650820, https://www.youtube.com/watch?v=NUr7WZAEDLg

### [page] Automation Techniques - Lab Intro: Use Cloud Run Functions to Load BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650820
ID: `5df180a53812917d` | Provenance: `extracted_page`

# Automation Techniques - Lab Intro: Use Cloud Run Functions to Load BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650820

Previous

Mark as completed
Next

### [video_transcript] Video NUr7WZAEDLg
Source: https://www.youtube.com/watch?v=NUr7WZAEDLg
Time: 1.05-17.29s | https://www.youtube.com/watch?v=NUr7WZAEDLg&t=1s
ID: `7af0e28c5ba27421` | Provenance: `whisper_hq`

In this lab, you create a Cloud Run function to load BigQuery. You create a Cloud Run function using the Google Cloud SDK. You then deploy and test the Cloud Run function. Finally, you view data in BigQuery and review Cloud Run function logs.

## 53. Use Cloud Run Functions to Load BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/650821

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `24598a08ca7710ed` | Provenance: `extracted_page`

# Overview

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/650821

#### Checkpoints

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

Create a Cloud function

Check my progress

/ 30

Create a Cloud Storage bucket and BigQuery dataset

Check my progress

/ 30

Deploy your function

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

A Cloud Run function is a piece of code that runs in response to an event, such as an HTTP request, a message from a messaging service, or a file upload. Cloud events are *things* that happen in your cloud environment. These might be things like changes to data in a database, files added to a storage system, or a new virtual machine instance being created.

Since Cloud Run functions are event-driven, they only run when something happens. This makes them a good choice for tasks that need to be done quickly or that don't need to be running all the time.

This hands-on lab shows you how to create, deploy, and test a Cloud Run function which will load a BigQuery table using the Google Cloud SDK.

### What you'll do

- Create a Cloud Run function
- Deploy and test the Cloud Run function
- View data in BigQuery and Cloud Run function logs

## Setup and Requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `941faa29a34881f7` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `7dd377edc11c222e` | Provenance: `extracted_page`

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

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

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

**Note:** If you encounter a **"Regional Access Boundary HTTP request failed"** error message, you can safely ignore it and continue with the lab. This message is expected in this context and does not affect the successful completion of the lab.

## Task 1. Enable APIs

In this task, you enable the relevant APIs before you create the Cloud Run functions.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `f2028f4f5c49efda` | Provenance: `extracted_page`

1. In Cloud Shell, run the following command to set your Project ID variable:

export PROJECT\_ID=$(gcloud config get-value project)

2. Run the following commands to set the Region variable:

export REGION={{{project\_0.default\_region | "REGION"}}}
gcloud config set compute/region $REGION

3. Run the following commands to set the configuration variables:

gcloud config set run/region $REGION
gcloud config set run/platform managed
gcloud config set eventarc/location $REGION

4. Run the following commands to enable all necessary services:

gcloud services enable \
artifactregistry.googleapis.com \
cloudfunctions.googleapis.com \
cloudbuild.googleapis.com \
eventarc.googleapis.com \
run.googleapis.com \
logging.googleapis.com \
pubsub.googleapis.com
**Note:** For Eventarc, It may take a few minutes before all of the permissions are propagated to the service agent

## Task 2. Set required permissions

In this task, you grant the default Compute Engine service account the ability to receive Eventarc events, and the Cloud Storage service agent the permission to publish messages to Pub/Sub topics, enabling event-driven workflows and storage-triggered actions.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')

2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
--role="roles/eventarc.eventReceiver"

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `7ed2c66b1589fe38` | Provenance: `extracted_page`

3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
gcloud projects add-iam-policy-binding $PROJECT\_ID \
--member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
--role='roles/pubsub.publisher'

## Task 3. Create the function

In this task, you create a simple function named **loadBigQueryFromAvro**. This function reads an Avro file that is uploaded to Cloud Storage and then creates and loads a table in BigQuery.

1. In Cloud Shell, run the following command to create and open a file named `index.js`:

nano index.js

2. Copy the following code for the Cloud Function into the `index.js` file:

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `c75eba8c8c9d1b99` | Provenance: `extracted_page`

/\*\*
\* index.js Cloud Function - Avro on GCS to BQ
\*/
const {Storage} = require('@google-cloud/storage');
const {BigQuery} = require('@google-cloud/bigquery');
const storage = new Storage();
const bigquery = new BigQuery();
exports.loadBigQueryFromAvro = async (event, context) => {
try {
// Check for valid event data and extract bucket name
if (!event || !event.bucket) {
throw new Error('Invalid event data. Missing bucket information.');
}
const bucketName = event.bucket;
const fileName = event.name;
// BigQuery configuration
const datasetId = 'loadavro';
const tableId = fileName.replace('.avro', '');
const options = {
sourceFormat: 'AVRO',
autodetect: true,
createDisposition: 'CREATE\_IF\_NEEDED',
writeDisposition: 'WRITE\_TRUNCATE',
};
// Load job configuration
const loadJob = bigquery
.dataset(datasetId)
.table(tableId)
.load(storage.bucket(bucketName).file(fileName), options);
await loadJob;
console.log(`Job ${loadJob.id} completed. Created table ${tableId}.`);
} catch (error) {
console.error('Error loading data into BigQuery:', error);
throw error;
}
};

3. In nano press **(Ctrl+x)** , and then press **(Y)**, and then press **Enter** to save the file.

Create a function.

## Task 4. Create a Cloud Storage bucket and BigQuery dataset

In this task, you set up the background infrastructure to store assets used to invoke the Cloud Run function (a Cloud Storage bucket), and then store the output in BigQuery when it completes.

1. In Cloud Shell, run the following command to create a new Cloud Storage bucket as a staging location:

gcloud storage buckets create gs://$PROJECT\_ID --location=$REGION

2. Run the following command to create a BQ dataset to store the data:

bq mk -d loadavro

Create a Cloud Storage bucket and BigQuery dataset.

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `30d5b6bd623a184c` | Provenance: `extracted_page`

## Task 5. Deploy your function

In this task, you deploy the new Cloud Run function and trigger it so that the data is loaded into BigQuery.

1. In Cloud Shell, run the following command to install the two javascript libraries to read from Cloud Storage and store the output in BigQuery:

npm install @google-cloud/storage @google-cloud/bigquery

2. Run the following command to deploy the function:

gcloud functions deploy loadBigQueryFromAvro \
--gen2 \
--runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
--source . \
--region $REGION \
--trigger-resource gs://$PROJECT\_ID \
--trigger-event google.storage.object.finalize \
--memory=512Mi \
--timeout=540s \
--service-account=$PROJECT\_NUMBER-compute@developer.gserviceaccount.com
**Note:** If you see an error message relating to eventarc service agent propagation, wait a few minutes and try the command again.

3. Run the following command to confirm that the trigger was successfully created. The output will be similar to the following:

gcloud eventarc triggers list --location=$REGION

NAME: loadbigqueryfromavro-177311
TYPE: google.cloud.storage.object.v1.finalized
DESTINATION: Cloud Functions: loadBigQueryFromAvro
ACTIVE: Yes
LOCATION: europe-west1

4. Run the following command to download the Avro file that will be processed by the Cloud Run function for storage in BigQuery:

wget https://storage.googleapis.com/cloud-training/dataengineering/lab\_assets/idegc/campaigns.avro

5. Run the following command to move the Avro file to the staging Cloud Storage bucket you created earlier. This action will trigger the Cloud Run function:

gcloud storage cp campaigns.avro gs://{{{project\_0.project\_id |PROJECT\_ID}}}

Deploy a function.

## Task 6. Confirm that the data was loaded into BigQuery

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `b71c38c2c84e5fb5` | Provenance: `extracted_page`

In this task, you confirm that the data processed by the Cloud Run function has been successfully loaded into BigQuery by querying the `loadavro.campaigns` table using the `bq` command

1. In Cloud Shell, run the following command to view the data in the new table in BigQuery, using the **bq** command:

bq query \
--use\_legacy\_sql=false \
'SELECT \* FROM `loadavro.campaigns`;'
**Note:** The Cloud Run function will typically process very quickly but it is possible the query run against BigQuery may not return results. If that is the case for you please wait a moment and run the query again.

The query should return results similar to the following:

Example output:

+------------+--------+---------------------+--------+---------------------+----------+-----+
| created\_at | period | campaign\_name | amount | advertising\_channel | bid\_type | id |
+------------+--------+---------------------+--------+---------------------+----------+-----+
| 2020-09-17 | 90 | NA - Video - Other | 41 | Video | CPC | 81 |
| 2021-01-19 | 30 | NA - Video - Promo | 325 | Video | CPC | 137 |
| 2021-06-28 | 30 | NA - Video - Promo | 78 | Video | CPC | 214 |
| 2021-03-15 | 30 | EU - Search - Brand | 465 | Search | CPC | 170 |
| 2022-01-01 | 30 | EU - Search - Brand | 83 | Search | CPC | 276 |
| 2020-02-18 | 30 | EU - Search - Brand | 30 | Search | CPC | 25 |
| 2021-06-08 | 30 | EU - Search - Brand | 172 | Search | CPC | 201 |
| 2020-11-29 | 60 | EU - Search - Other | 83 | Search | CPC | 115 |
| 2021-09-11 | 30 | EU - Search - Other | 86 | Search | CPC | 237 |
| 2022-02-17 | 30 | EU - Search - Other | 64 | Search | CPC | 296 |
+------------+--------+---------------------+--------+---------------------+----------+-----+

## Task 7. View logs

### [page] Overview
Source: https://www.skills.google/paths/16/course_templates/1157/labs/650821
ID: `f35d225cb1ab38d7` | Provenance: `extracted_page`

In this task, you retrieve all log entries that are associated with your service named loadBigQueryFromAvro.

1. In Cloud Shell, run the following command to examine the logs for your Cloud Run function:

gcloud logging read "resource.labels.service\_name=loadBigQueryFromAvro"

Messages in the log appear similar to the following:

resource:
labels:
configuration\_name: loadbigqueryfromavro
location: europe-west1
project\_id: qwiklabs-gcp-04-16fde64676e4
revision\_name: loadbigqueryfromavro-00001-wim
service\_name: loadbigqueryfromavro
type: cloud\_run\_revision
spanId: '5804952652695382607'
textPayload: |
Job undefined completed. Created table campaigns.
timestamp: '2025-03-10T17:24:43.560594Z'

## Congratulations!

You used the Google Cloud SDK to create, deploy, and test a Cloud Run function that created and loaded a BigQuery table.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 54. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1157/quizzes/650822

### [page] Quiz
Source: https://www.skills.google/paths/16/course_templates/1157/quizzes/650822
ID: `a0aca71fe0325788` | Provenance: `extracted_page`

# Quiz

Origen: https://www.skills.google/paths/16/course_templates/1157/quizzes/650822

# Quiz

5 questions

15 minutes

80% Passing score

You're allowed to retake this quiz as many times as you like.

[Start quiz](/paths/16/course_templates/1157/quizzes/650822/start)

Previous

Next

## 55. Course Summary (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1157/video/650823, https://www.youtube.com/watch?v=LkrCv8BLlLI

### [page] Course Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650823
ID: `19144796ca0a7fd2` | Provenance: `extracted_page`

# Course Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650823

Previous

Mark as completed
Next

### [video_transcript] Video LkrCv8BLlLI
Source: https://www.youtube.com/watch?v=LkrCv8BLlLI
Time: 0.82-36.59s | https://www.youtube.com/watch?v=LkrCv8BLlLI&t=0s
ID: `dac7585ca640a962` | Provenance: `whisper_hq`

This concludes our course Introduction to Data Engineering on Google Cloud. In this course, you learned about the duties and responsibilities of a data engineer. How to identify data engineering tasks and core components used on Google Cloud to accomplish those tasks. How to create and deploy data pipelines of varying patterns on Google Cloud. how to identify and utilize various automation techniques on Google Cloud to complete data engineering tasks. We hope you had a great learning experience!

## 56. Course Resources (`document`)
Sources: https://www.skills.google/paths/16/course_templates/1157/documents/650824

### [page] Course Summary - Course Resources | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/documents/650824
ID: `9ce8478d51964b90` | Provenance: `extracted_page`

# Course Summary - Course Resources | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/documents/650824

Download document

Previous

Next

### [recovered_document] document: 650824
Source: https://www.skills.google/paths/16/course_templates/1157/documents/650824
ID: `80d687664adb13c8` | Provenance: `recovered_local_resource`

## Page 1

Introduction to Data
Engineering on Google Cloud
Course Resources
____
Access the following PDF documents to view the lecture content for this course.
Note that documentation and resource links referenced in the videos can be accessed in
these documents.
Course Introduction
Module 1: Data Engineering Tasks and Components
Module 2: Data Replication and Migration
Module 3: The Extract and Load Data Pipeline Pa ern
Module 4: The Extract, Load, and Transform Data Pipeline Pa ern
Module 5: The Extract, Transform, and Load Data Pipeline Pa ern
Module 6: Automation Techniques
Course Summary

## 99. Progress (`badge`)
Sources: https://www.skills.google/paths/16/course_templates/1157/badge

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/1157/badge
ID: `5933e6d03b4d68d7` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/1157/badge

### Use Cloud Run Functions to Load BigQuery

access\_time
45 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

## 99. Progress (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1157/labs/Limitations

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/1157/labs/Limitations
ID: `f4e49fb3416561e5` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/1157/labs/Limitations

### CRM Use Case: Social Media Sentiment Analysis

access\_time
7 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

