## Deduplication with Dataflow

Deduplication with Dataflow

Handling source duplicates in batch pipelines

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

This works in three steps:

Click each button to expand the 3 items and learn more.

Extract a Unique Key
Apply the Transform
Windowing

Code example: Deduplicating a Batch PCollection

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
    raw_data = p | 'Create' >> beam.Create([
        {'id': 1, 'value': 'A'},
        {'id': 2, 'value': 'B'},
        {'id': 1, 'value': 'A'}, # Duplicate record
        {'id': 3, 'value': 'C'},
        {'id': 2, 'value': 'B'}  # Another duplicate
    ])
    
    # Deduplicate based on the 'id' field
    deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

    # Log the results
    deduplicated_data | 'Log' >> beam.Map(print)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

Method 2: Post-processing deduplication in BigQuery

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

This works in three steps:

Click each button to expand the 3 items and learn more.

Load All Data
Execute a SQL Query
Deduplicate with SQL

Code example: Using MERGE in BigQuery

MERGE INTO `<project>.<dataset>.final_table` T
USING (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
  FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
  INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

Choosing the right method

Consideration

	

Apache Beam
Deduplicate

	

BigQuery
Post-processing




Primary advantage

	

Simplicity and clarity within the pipeline code.

	

Leverages BigQuery's processing power, which is often more cost-effective for large batch loads.




	

	




Pipeline logic

	

Data is cleansed before it reaches the sink.

	

Keeps the Dataflow pipeline logic as simple as possible (e.g., just load the data).




	

	




Ideal use case

	

Pipelines writing to sinks that lack powerful deduplication features (like flat files in Cloud Storage).

	

Use cases where a slight delay between the initial data load and its availability in a final, clean table is acceptable.

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Deduplication with Dataflow

Handling source duplicates in batch pipelines

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

This works in three steps:

Click each button to expand the 3 items and learn more.

Extract a Unique Key
Apply the Transform
Windowing

Code example: Deduplicating a Batch PCollection

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
    raw_data = p | 'Create' >> beam.Create([
        {'id': 1, 'value': 'A'},
        {'id': 2, 'value': 'B'},
        {'id': 1, 'value': 'A'}, # Duplicate record
        {'id': 3, 'value': 'C'},
        {'id': 2, 'value': 'B'}  # Another duplicate
    ])
    
    # Deduplicate based on the 'id' field
    deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

    # Log the results
    deduplicated_data | 'Log' >> beam.Map(print)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Handles deduplication within the pipeline, before the data reaches the sink.

Offers you full control over the deduplication key and logic.

Click to flip

Drawbacks

Click to flip

Can be more computationally expensive as it requires data shuffling and storing state.

Adds some complexity to the pipeline's design.

Method 2: Post-processing deduplication in BigQuery

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

This works in three steps:

Click each button to expand the 3 items and learn more.

Load All Data
Execute a SQL Query
Deduplicate with SQL

Code example: Using MERGE in BigQuery

MERGE INTO `<project>.<dataset>.final_table` T
USING (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
  FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
  INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

The benefits and drawbacks of this method

Click each flashcard to learn more.

Click to flip

Benefits

Click to flip

Keeps your Dataflow pipeline design simple; no custom deduplication logic is needed.

It's very cost-effective, as it leverages BigQuery's optimized engine.

The two-table (staging and final) design is flexible and handles late-arriving data gracefully

Click to flip

Drawbacks

Click to flip

Requires a downstream process to run the SQL query.

Adds latency between the initial data load and when the final, clean data is available.

Choosing the right method

Consideration

	

Apache Beam
Deduplicate

	

BigQuery
Post-processing




Primary advantage

	

Simplicity and clarity within the pipeline code.

	

Leverages BigQuery's processing power, which is often more cost-effective for large batch loads.




	

	




Pipeline logic

	

Data is cleansed before it reaches the sink.

	

Keeps the Dataflow pipeline logic as simple as possible (e.g., just load the data).




	

	




Ideal use case

	

Pipelines writing to sinks that lack powerful deduplication features (like flat files in Cloud Storage).

	

Use cases where a slight delay between the initial data load and its availability in a final, clean table is acceptable.

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.