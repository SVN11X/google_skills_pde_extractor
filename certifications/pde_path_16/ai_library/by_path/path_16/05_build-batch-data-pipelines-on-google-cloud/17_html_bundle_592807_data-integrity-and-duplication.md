# Data integrity and duplication

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592807` (kind: `html_bundle`, order: 17)
- Chunks: 22 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807

## [page] Control data quality in batch data pipelines - Data integrity and duplication | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `fbc2e95f824f2d43` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Data integrity and duplication | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `a6a21a021c86f201` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `2e3baaebb6e341e5` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `4707c8bf45a49b0e` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `5272d41d9f78482c` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `5a996852d477243e` | Provenance: `recovered_local_resource`

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

Review

Match the duplicate type with its description:

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e39dad4d783dc8cc` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `08823f266bd211f2` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `dd2fff1cb574da71` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `31840d681988adc8` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `833e3734e337390a` | Provenance: `recovered_local_resource`

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

Semantic deduplication

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

## [recovered_html_bundle] html_bundle: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e038fd48b6e397d1` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `86978a6c79b05c05` | Provenance: `visible_rise_state_not_full_coverage`

# Data integrity and duplication

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
Identificador Rise: `CVqHZ1MXKT8NmNLdqOf_kZSCAle2DJRH`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7gwewi021v07i1drhtgt6k`

Duplicate records

## Bloque `cmf7gwewi021w07i1h766ftqx`

You've learned to validate the content of individual records, and you managed changes to the data's schema. Now, you'll address a final challenge: cleaning the dataset of duplicate records.

Watch the video below to see how duplicate records impact our fictional company, Cymbal Superstore.

Click the play button to watch the video.

## Bloque `cmhp1y0xh046608erh5ohcf95`

*(sin texto visible)*

## Bloque `cmfwxcgx6029i07ksf5q9e2z8`

Transcript

### Estado visible: Transcript

Transcript

The finance team at Cymbal Superstore has reported that last month's sales figures for their German stores were unexpectedly high. An investigation revealed that a network issue caused a point of sale system to retry sending the same batch of transactions, multiple times, inflating the results.

In this lesson, you will learn the scalable production-grade strategies to prevent such errors.

Duplicate records are a direct threat to data integrity, the overall accuracy, completeness, and trustworthiness of your data in batch data pipelines.

Ensuring data integrity means tackling several types of duplicates and a robust strategy must address all of them. With exact duplicates, the entire record is a perfect copy of another. This is the simplest case, often caused by technical retries or system glitches.

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `6d87fe7d0cd2facf` | Provenance: `visible_rise_state_not_full_coverage`

On the other hand, key-based duplicates are records that share a unique identifier, like a transaction ID, but differ in other fields like event timestamp. The goal is to keep only one record based on a specific business rule such as keeping the most recent entry, and finally, semantic duplicates are records that represent the same real-world entity but have different data due to human error or system variations. For example, York Mueller versus Jorg Mueller, different spelling.

This is the most complex challenge and is best handled as a separate post load analysis step after the data has landed in the data warehouse.

## Bloque `cmf7gwowu005207b4gn1pdjlo`

Deduplication of large-scale data

## Bloque `cmdrglz9c00b508f580f6graf`

As a data engineer, your first step in managing duplicates in large-scale datasets is recognizing the different types of duplicates, as each type points to a different root cause and requires a distinct technical solution.

## Bloque `cmdrgtrx5000t07l181s7g764`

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

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `914685c43f4bb87b` | Provenance: `visible_rise_state_not_full_coverage`

Data modeling and identity resolution failures, often from manual data entry, system migrations, or merging datasets.

Breaks the "single customer view," leading to inaccurate customer lifetime value (LTV) calculations, and poor downstream analytics and customer experiences.

## Bloque `cmdrhkxp4000l07fc9t1g0nj5`

Now that you can identify the type of duplicate, your next step is in-pipeline deduplication, the process of handling exact and key-based duplicates within the batch processing pipeline itself.

As datasets grow, you need more scalable solutions, but some common approaches can face challenges when processing large-scale datasets.   At scale, your deduplication patterns need to be resilient to data skew.

## Bloque `cmdrhc6c3000g07h68wao0gj3`

Dataflow: From GroupByKey to CombineFn

When using Dataflow, for exact duplicates, beam.Distinct() is sufficient. For key-based deduplication, the fundamental concept is grouping. While GroupByKey is a powerful tool, at scale, it can create data skew problems.

## Bloque `cmdrgel0u073n07ig3qc82gkt`

Click each tab to learn more.

## Bloque `cmdrgel0u073o07igcuxg70iz`

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

GroupByKey works by shuffling all values for a given key to a single worker. If one key (a "hot key") has billions of records, that worker becomes a massive bottleneck and can fail the entire job.

### Estado visible: SOLUTION: TWO STAGE AGGREGATION

PROBLEM: "HOT KEY"
SOLUTION: TWO STAGE AGGREGATION

To build a more scalable solution, you can use beam.CombinePerKey with a custom beam.CombineFn. This pattern defeats data skew by distributing the heaviest load across the entire cluster.

## Bloque `cmdrhylet000r07fcexvj9fea`

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `7f2a8e02d94b206c` | Provenance: `visible_rise_state_not_full_coverage`

The two stage aggregation solution is the robust, production-grade pattern for stateful reduction. Here's how it works conceptually:

## Bloque `cmdrhyotc00bv07jq4i8pdklo`

1

Local combine (pre-shuffle): On each worker, the CombineFn reduces all records for a key down to a single "best" record for that worker. A million records for a hot key might become just one.

2

Global combine (post-shuffle): The shuffle now moves only these few pre-combined records. The final worker simply merges these candidates to find the globally "best" record.

## Bloque `cmdrgelua05c307gmbvuoa644`

Click the button below to expand and see a sample code snippet.

## Bloque `cmdrgelua05c407gm3ut41rue`

Dataflow deduplication with Python

### Estado visible: Dataflow deduplication with Python

Dataflow deduplication with Python

# The CombineFn is the robust, production-grade pattern for stateful reduction.

import apache_beam as beam

class GetLatestRecordFn(beam.CombineFn):

"""

A CombineFn to find the record with the latest timestamp.

This is inherently skew-resistant.

"""

def create_accumulator(self):

# The initial state is a placeholder for (record, timestamp)

return (None, float('-inf'))

def add_input(self, accumulator, new_record):

# Compare the new record's timestamp with the latest one seen so far.

current_record, max_timestamp = accumulator

new_timestamp = new_record['event_timestamp']

if new_timestamp > max_timestamp:

return (new_record, new_timestamp)

return accumulator

def merge_accumulators(self, accumulators):

# Merge the pre-combined results from different workers.

return max(accumulators, key=lambda acc: acc[1])

def extract_output(self, final_accumulator):

# The final output is just the record itself.

return final_accumulator[0]

# --- In the pipeline ---

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `f2249cdafc0333fe` | Provenance: `visible_rise_state_not_full_coverage`

latest_records = (p

| 'ReadData' >> beam.io.Read
(opens in a new tab)
(...)

| 'KeyByTransactionId' >> beam.WithKeys(lambda r: r['transaction_id'])

# CombinePerKey is the scalable alternative to GroupByKey for this use case.

| 'SelectLatestRecord' >> beam.CombinePerKey(GetLatestRecordFn())

# The output of CombinePerKey is (key, value), so we extract the value.

| 'ExtractValue' >> beam.Values()

)

## Bloque `cmdrgf76d00bb07jn71rid5gj`

Data shuffles are expensive and are often the most resource-intensive part of a batch pipeline. The key idea is that while a shuffle might be unavoidable for grouping operations, you can make it dramatically cheaper.

This pattern isn't about eliminating the shuffle, but about radically reducing the amount of data that needs to be shuffled, which is the best practice for handling these situations at scale.

## Bloque `cmdricmnp001q07ff5z06grka`

Key Consideration: CombinePerKey vs. GroupByKey

Question: Is CombinePerKey always better than GroupByKey?

Answer: Not always!

For non-aggregating use cases where you truly need all elements for a key (like joining two datasets), GroupByKey is the correct tool.

For associative and commutative aggregations like finding the max value, CombinePerKey is far more scalable and should be your default choice.

## Bloque `cmdrgf6dw007x07jg924qhjxv`

Deduplication in Spark: the window function

When you need to perform key-based deduplication in Spark batch jobs, the goal is to reliably and efficiently select just one record (like the most recent one) for each key. The industry-standard and most robust pattern for this task is using a window function. Watch the video below to learn more.

Click the play button to watch the video.

## Bloque `cmhp1zrip06y907i37yxkfm21`

*(sin texto visible)*

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `755c0a22bed2834e` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfwxkbzb029a07l2do6gbk8o`

Transcript

### Estado visible: Transcript

Transcript

A window function performs a calculation across a set of related rows but returns a value for each individual row. Let's look at a step-by-step visual breakdown of the duplication process using a window function.

Let's start with a table of raw data. Notice that transaction ID A123 and C789 have duplicate entries.

Your goal is to keep only the most recent for each one based on the latest event timestamp.

The first step is to create logical groups or windows for each unique transaction ID.

The windows are the set of rows you define and you control the window using the over clause. Inside the over clause, use partition by to define the groups or windows of related data. For example, partition by transaction ID creates a separate window for each unique transaction ID.

Next, you'll use order by. This sorts the rows within each window and is essential for functions that rely on order. Like calculating a running total or assigning a rank. Here, the records in each are now sorted by the event timestamp in descending order. This pushes the most recent record to the top of its group.

Now you'll apply the row number function. It assigns a sequential rank to each row within its window, following the new sorted order. The most recent record in each group is now easily identifiable with rank equals 1.

Finally, simply filter the data to keep only the rows where the rank is one. This leaves you with a clean deduplicated data set, where you have deterministically kept the latest record for every transaction. This guarantees you get the exact same result every time, a problem that simpler deduplication methods can't solve.

## Bloque `cmdrgf9rm00ki07kmabxk5sjr`

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `e5dd99c8bfb019b1` | Provenance: `visible_rise_state_not_full_coverage`

Now that you understand the steps for a window function, the Python code snippet below is an example of how a window function can be implemented,

## Bloque `cmdssznzh008b07efejh47fj1`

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

## Bloque `cmdsxpq4q064t07in310i6jv0`

Click each flashcard to learn why using a window function is a best practice. Then click the arrows to navigate to the next or previous card.

## Bloque `cmdsxpq4q064u07inckl54b5y`

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

### Estado visible: control 0

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `9f47a2945b3cbe1e` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: control 1

1 of 4
1 of 4
Click to flip

Absolute Determinism

Click to flip

This is the most critical advantage. By explicitly defining how to partitionBy a key and orderBy a timestamp, you guarantee that the exact same record is selected every single time the job runs.

This avoids the dangerous non-determinism of simpler methods like dropDuplicates().

## Bloque `cmf7gtte1004o07a95bup4x4i`

Semantic deduplication

## Bloque `cmf7gtmo2005007b4hoxz8llu`

Semantic deduplication is an analytics workload, not an ETL task. It is best handled in BigQuery after the clean, key-based deduplicated data has been loaded. The goal is to build a highly automated workflow that identifies potential duplicates and routes them for human validation, while minimizing manual overhead.

The process leverages several integrated Google Cloud services:

Identify Candidates with BigQuery ML: The process starts by running a scheduled query in BigQuery that uses ML.GENERATE_TEXT_EMBEDDING to create vector representations of customer data (e.g., name and address) and ML.DISTANCE to find pairs that are semantically similar. The output is a table of candidate duplicate pairs.

Orchestrate and Govern with Dataplex: This BigQuery ML job should be managed as a Dataplex Data Quality Task. This formalizes the process, allowing you to schedule scans, track data quality scores over time, and provide a centralized governance layer for auditors and data stewards.

Automate Notifications with Cloud Monitoring: A log-based alert in Cloud Monitoring is configured to watch for the successful completion log of the Dataplex task. When the alert fires, it signifies that a new list of candidate duplicates is ready for review.

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `a160f3e111ab2cac` | Provenance: `visible_rise_state_not_full_coverage`

Trigger the Hand-off with Pub/Sub and Cloud Functions: The Monitoring alert's notification channel should be a Pub/Sub topic. A lightweight Cloud Function (or Cloud Run service) subscribes to this topic. When a message is received, the function is triggered to execute the hand-off logic. This logic typically involves:

Reading the candidate duplicate pairs from the BigQuery results table.

Calling an external API to create review tasks in a system used by the data stewardship team (e.g., creating a Jira ticket, a Salesforce task, or a case in a custom review application).

This entire workflow is automated, from detection to routing. However, it critically maintains the human-in-the-loop principle: the final decision to merge records is always made by a person in the stewardship tool, ensuring data integrity and trust.

## Bloque `cmdrid0t9000z07h09r416cjy`

*(sin texto visible)*

## Bloque `cmhp68gvg00on07a7axzh2y4k`

Review

## Bloque `cmfwxuw2q005i07djbsrzgcgs`

Match the duplicate type with its description:

A. Records that represent the same real-world entity but have different data due to human error or system variations.
Selectable item
B. Records that are a perfect copy of another, often caused by technical retries or system glitches .
Selectable item
C. Records that share a unique identifier (like a transaction ID) but differ in other fields (like a timestamp).
Selectable item
Key-based duplicates
Selectable item
Exact duplicates
Selectable item
Semantic duplicates
Selectable item
SUBMIT

Correct

A: Semantic duplicates are the most complex type to handle. They represent the same entity in the real world but have different data due to issues like manual data entry errors or system variations.

## [rise_deep_observation] Observación: 592807
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592807
ID: `7faf88addfc5dd11` | Provenance: `visible_rise_state_not_full_coverage`

B: Exact duplicates are identical copies of a record and are often the result of technical issues like a process retrying and sending the same data multiple times. This type of error can inflate row counts and skew basic metrics.

C: Key-based duplicates occur when records share the same unique identifier but have different information in other fields, often due to business logic or issues in the system architecture. These duplicates can corrupt stateful analytics, making it impossible to get an accurate view of an entity's current state.

Imagen visible: `images/3847b7ff300edd35.png`
Descripción: " "

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

