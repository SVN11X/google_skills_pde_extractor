## Visual pipeline management

Visual pipeline management

Visual ETL/ELT pipeline design

Cymbal Superstore's marketing team has just signed up for a new SaaS platform for campaign analytics. They need to integrate this new data source into BigQuery as quickly as possible.

Cloud Data Fusion is a low-code pipeline tool.

The core data engineering team is busy optimizing the financial pipelines, and their backlog is full.

Waiting for them to hand-code a new ingestion pipeline could take weeks.

This is a perfect scenario for a visual approach.

It allows a data analyst on the marketing team, who is an expert in the data and proficient in SQL but not in Python or Spark, to build the integration pipeline themselves, drastically reducing the time to insight.

Data Fusion

Data Fusion
(opens in a new tab)
 is Google Cloud's fully managed, cloud-native data integration service. Its primary purpose is to help you build and manage scalable ETL/ELT data pipelines with minimal coding.

It achieves this through a visual, drag-and-drop interface and a large library of pre-built connectors. This empowers data engineers and analysts to quickly ingest, transform, and blend data from hundreds of different systems.

Behind the scenes, Data Fusion translates these visual designs into optimized open-source frameworks like Apache Spark, abstracting away the underlying complexity.

Check out this short video on Data Fusion.

Click the play button to watch the video.

Transcript

Where Data Fusion fits

It's common to wonder how Data Fusion compares to Dataflow and understanding the difference is key to choosing the right tool for the job, because they are two distinct, alternative services that do not work together.

The key difference is the approach:

Click each tab to learn more.

DATA FUSION
DATAFLOW

Data Fusion is a visual-first service. You design pipelines in a graphical user interface (GUI), and Data Fusion runs them on a managed Dataproc cluster.

It's built for rapid development and accessibility for those on your team (or other stakeholders) who may not be expert coders. It's ideal when your team is building connector-heavy integration workflows.

Navigating the interface: Console versus Studio

Data Fusion has two main interfaces and each serves a distinct role in the pipeline development lifecycle.

Click each flashcard to learn more.

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

Data Fusion use cases

Click each button to expand the 3 items and learn more.

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

For more information of the full capabilities and features available in Data Fusion, check out the official documentation
(opens in a new tab)
.

Next up: Build a batch pipeline with Cloud Data Fusion

In the next hands-on lab, you will practice using Cloud Data Fusion to build a complete batch data pipeline. You'll extract data from a standard CSV file, apply powerful transformations with the interactive Wrangler tool, and load the clean data into a BigQuery table, making it ready for analysis.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Visual pipeline management

Visual ETL/ELT pipeline design

Cymbal Superstore's marketing team has just signed up for a new SaaS platform for campaign analytics. They need to integrate this new data source into BigQuery as quickly as possible.

Cloud Data Fusion is a low-code pipeline tool.

The core data engineering team is busy optimizing the financial pipelines, and their backlog is full.

Waiting for them to hand-code a new ingestion pipeline could take weeks.

This is a perfect scenario for a visual approach.

It allows a data analyst on the marketing team, who is an expert in the data and proficient in SQL but not in Python or Spark, to build the integration pipeline themselves, drastically reducing the time to insight.

Data Fusion

Data Fusion
(opens in a new tab)
 is Google Cloud's fully managed, cloud-native data integration service. Its primary purpose is to help you build and manage scalable ETL/ELT data pipelines with minimal coding.

It achieves this through a visual, drag-and-drop interface and a large library of pre-built connectors. This empowers data engineers and analysts to quickly ingest, transform, and blend data from hundreds of different systems.

Behind the scenes, Data Fusion translates these visual designs into optimized open-source frameworks like Apache Spark, abstracting away the underlying complexity.

Check out this short video on Data Fusion.

Click the play button to watch the video.

Transcript

Where Data Fusion fits

It's common to wonder how Data Fusion compares to Dataflow and understanding the difference is key to choosing the right tool for the job, because they are two distinct, alternative services that do not work together.

The key difference is the approach:

Click each tab to learn more.

DATA FUSION
DATAFLOW

Data Fusion is a visual-first service. You design pipelines in a graphical user interface (GUI), and Data Fusion runs them on a managed Dataproc cluster.

It's built for rapid development and accessibility for those on your team (or other stakeholders) who may not be expert coders. It's ideal when your team is building connector-heavy integration workflows.

Navigating the interface: Console versus Studio

Data Fusion has two main interfaces and each serves a distinct role in the pipeline development lifecycle.

Click each flashcard to learn more.

Click to flip

Google Cloud Console

Click to flip

For administrative tasks:

Provisioning the Data Fusion instance itself.

Managing its network peering.

Setting IAM permissions for the environment.

Click to flip

Data Fusion Studio

Click to flip

For application-level work:

Designing the pipeline logic.

Using the preview feature to test it.

Deploying or running the final job.

Data Fusion use cases

Click each button to expand the 3 items and learn more.

Pipeline Design
Build for Reusability
Automated Data Lineage
From Deployment to Production

For more information of the full capabilities and features available in Data Fusion, check out the official documentation
(opens in a new tab)
.

Next up: Build a batch pipeline with Cloud Data Fusion

In the next hands-on lab, you will practice using Cloud Data Fusion to build a complete batch data pipeline. You'll extract data from a standard CSV file, apply powerful transformations with the interactive Wrangler tool, and load the clean data into a BigQuery table, making it ready for analysis.