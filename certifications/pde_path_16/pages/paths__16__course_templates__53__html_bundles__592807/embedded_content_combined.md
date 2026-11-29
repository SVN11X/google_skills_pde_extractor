## Data integrity and duplication

Data integrity and duplication

Duplicate records

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

Transcript

Deduplication of large-scale data

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

Duplicate type

	

Root cause

	

Business impact




Exact duplicates

	

Technical glitches that cause the same data to be sent more than once, like a file being reloaded after a failed attempt.

	

Inflates row counts, skewing basic metrics like COUNT(*) and AVG().




	

	




Key-based duplicates

	

Business logic or architectural issues. Multiple source systems might be updating the same entity, or a single system might be generating multiple states for the same event (e.g., "created," "updated," "finalized").

	

Corrupts stateful analytics. Makes it impossible to get an accurate view of an entity's current state (e.g., a customer's final order status or current account balance).




	

	




Semantic duplicates

	

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

	

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

Dataflow: From GroupByKey to CombineFn

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

Click each tab to learn more.

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

Click the button below to expand and see a sample code snippet.

Dataflow deduplication with Python

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

Transcript

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

# The window function is the production-standard for deterministic deduplication in Spark.
from pyspark.sql import Window
from pyspark.sql.functions import row_number

# 1. Define the window specification.
# Partition by the unique key and order by timestamp to find the latest record.
window_spec = Window.partitionBy("transaction_id").orderBy(df.event_timestamp.desc())

# 2. Add the rank column, then filter to keep only the latest record (rank=1).
# The original schema is preserved without a complex aggregation.
clean_df = (df.withColumn("rank", row_number().over(window_spec))
              .filter("rank = 1")
              .drop("rank")) # Drop the temporary rank column

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

Semantic deduplication

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

Review

Match the duplicate type with its description:

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Exact duplicates
Selectable item
Key-based duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT


Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Data integrity and duplication

Duplicate records

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

Transcript

Deduplication of large-scale data

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

Duplicate type

	

Root cause

	

Business impact




Exact duplicates

	

Technical glitches that cause the same data to be sent more than once, like a file being reloaded after a failed attempt.

	

Inflates row counts, skewing basic metrics like COUNT(*) and AVG().




	

	




Key-based duplicates

	

Business logic or architectural issues. Multiple source systems might be updating the same entity, or a single system might be generating multiple states for the same event (e.g., "created," "updated," "finalized").

	

Corrupts stateful analytics. Makes it impossible to get an accurate view of an entity's current state (e.g., a customer's final order status or current account balance).




	

	




Semantic duplicates

	

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

	

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

Dataflow: From GroupByKey to CombineFn

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

Click each tab to learn more.

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

Click the button below to expand and see a sample code snippet.

Dataflow deduplication with Python

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

Transcript

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

# The window function is the production-standard for deterministic deduplication in Spark.
from pyspark.sql import Window
from pyspark.sql.functions import row_number

# 1. Define the window specification.
# Partition by the unique key and order by timestamp to find the latest record.
window_spec = Window.partitionBy("transaction_id").orderBy(df.event_timestamp.desc())

# 2. Add the rank column, then filter to keep only the latest record (rank=1).
# The original schema is preserved without a complex aggregation.
clean_df = (df.withColumn("rank", row_number().over(window_spec))
              .filter("rank = 1")
              .drop("rank")) # Drop the temporary rank column

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

Semantic deduplication

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

Review

Match the duplicate type with its description:

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Exact duplicates
Selectable item
Key-based duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT


Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.