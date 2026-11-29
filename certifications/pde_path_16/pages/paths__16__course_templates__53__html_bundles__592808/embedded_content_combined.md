## Deduplication with Serverless for Apache Spark

Deduplication with Serverless for Apache Spark

Manage corrupted data

Cymbal Superstore collects customer data from multiple sources. Without proper cleansing, the same customer can appear multiple times, corrupting sales reports and marketing analytics. This is a common data quality challenge. Your goal is to ensure every customer is represented only once.

Duplicate data is a critical challenge in any data platform. When Cymbal Superstore ingests customer information from its website, mobile app, and internal CRM, the same customer might appear multiple times. This can lead to inaccurate analytics and flawed business decisions.

Cymbal needs to periodically analyze data.

This demo will follow a three-step process.

Source Data: The process starts with a clean, sampled Iceberg table in a Cloud Storage bucket.

Execution: Serverless Apache Spark job intentionally duplicates the data to simulate the real-world problem. Then, it processes the data for deduplication.

Validation: The original, duplicated, and final tables can all be queried in BigQuery to verify row counts and confirm the process was successful.

The window function pattern

The core of this demo is a common and highly efficient pattern for deduplication in Spark. It uses a window function to isolate duplicate records without requiring expensive joins or shuffles.

Click each tab to learn more about the key functions used.

GROUP
SEQUENCE
RANK

Window.partitionBy()

This function creates logical groups of data. Think of it like putting all identical items into separate boxes.

By partitioning by every column in the DataFrame (*[col(c) for c in df.columns]), we are telling Spark to create a new "box" for each unique combination of values across an entire row.

This is the key to identifying exact duplicates.

The PySpark script

Watch how this code is implemented to deduplicate a batch data pipeline on Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Click the buttons for the full scripts and code used in the demo.

Demo code: duplicate_data.py
Demo Execution Steps

Review

Your data engineering team is tasked with building a reliable master customer list by combining data from multiple sources, including a website, a mobile app, and third-party partners.

The process often results in duplicate records, which compromises the integrity of analytics. To resolve this, the team implements a scalable and efficient deduplication pattern.

What is the foundational first step in this pattern for isolating identical records?

Assigning a sequence number to each row to determine which one to keep.

Logically partitioning the data so that all identical rows are grouped together.

Filtering the dataset to remove all rows that have been flagged as duplicates.

Enriching the data by joining it with another dataset to add more columns.

SUBMIT


Incorrect

Logically partitioning is the correct first step.  Before you can remove duplicates, you must first define them by grouping all identical records together. This partitioning creates distinct "buckets" for each unique record, placing all its duplicates into the same bucket. This is the essential foundation for the entire deduplication process.

Assigning a sequence number is the second step. This step, known as ranking, happens after the data has been partitioned into groups. You need the groups first before you can rank the records within them.

Filtering is the final step of the process. You can only remove the duplicate records after they have been both grouped (to identify them) and ranked (to decide which one to keep).

Enriching the data is a different data transformation process called data enrichment. Enrichment is about adding more contextual data to a dataset, not removing duplicates.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Deduplication with Serverless for Apache Spark

Manage corrupted data

Cymbal Superstore collects customer data from multiple sources. Without proper cleansing, the same customer can appear multiple times, corrupting sales reports and marketing analytics. This is a common data quality challenge. Your goal is to ensure every customer is represented only once.

Duplicate data is a critical challenge in any data platform. When Cymbal Superstore ingests customer information from its website, mobile app, and internal CRM, the same customer might appear multiple times. This can lead to inaccurate analytics and flawed business decisions.

Cymbal needs to periodically analyze data.

This demo will follow a three-step process.

Source Data: The process starts with a clean, sampled Iceberg table in a Cloud Storage bucket.

Execution: Serverless Apache Spark job intentionally duplicates the data to simulate the real-world problem. Then, it processes the data for deduplication.

Validation: The original, duplicated, and final tables can all be queried in BigQuery to verify row counts and confirm the process was successful.

The window function pattern

The core of this demo is a common and highly efficient pattern for deduplication in Spark. It uses a window function to isolate duplicate records without requiring expensive joins or shuffles.

Click each tab to learn more about the key functions used.

GROUP
SEQUENCE
RANK

Window.partitionBy()

This function creates logical groups of data. Think of it like putting all identical items into separate boxes.

By partitioning by every column in the DataFrame (*[col(c) for c in df.columns]), we are telling Spark to create a new "box" for each unique combination of values across an entire row.

This is the key to identifying exact duplicates.

The PySpark script

Watch how this code is implemented to deduplicate a batch data pipeline on Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Click the buttons for the full scripts and code used in the demo.

Demo code: duplicate_data.py
Demo Execution Steps

Review

Your data engineering team is tasked with building a reliable master customer list by combining data from multiple sources, including a website, a mobile app, and third-party partners.

The process often results in duplicate records, which compromises the integrity of analytics. To resolve this, the team implements a scalable and efficient deduplication pattern.

What is the foundational first step in this pattern for isolating identical records?

Assigning a sequence number to each row to determine which one to keep.

Logically partitioning the data so that all identical rows are grouped together.

Filtering the dataset to remove all rows that have been flagged as duplicates.

Enriching the data by joining it with another dataset to add more columns.

SUBMIT


Incorrect

Logically partitioning is the correct first step.  Before you can remove duplicates, you must first define them by grouping all identical records together. This partitioning creates distinct "buckets" for each unique record, placing all its duplicates into the same bucket. This is the essential foundation for the entire deduplication process.

Assigning a sequence number is the second step. This step, known as ranking, happens after the data has been partitioned into groups. You need the groups first before you can rank the records within them.

Filtering is the final step of the process. You can only remove the duplicate records after they have been both grouped (to identify them) and ranked (to decide which one to keep).

Enriching the data is a different data transformation process called data enrichment. Enrichment is about adding more contextual data to a dataset, not removing duplicates.

TAKE AGAIN