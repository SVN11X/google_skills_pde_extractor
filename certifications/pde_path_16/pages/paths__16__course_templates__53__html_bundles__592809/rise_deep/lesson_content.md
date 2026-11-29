# Deduplication with Dataflow

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592809
Identificador Rise: `otS02DydWgmdYlD00iIv-q1czxI-rENO`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmeuatd4j012u07jh02k9eep5`

Handling source duplicates in batch pipelines

## Bloque `cmeuatd1v002c07efgfiw1fnd`

While Google Cloud Dataflow's exactly-once processing prevents your pipeline from creating duplicate records, it won't clean up duplicates that already exist in your source data. When your source data is the culprit, you need a clear strategy to ensure data integrity.

This lesson explores the two primary methods for handling source-level data duplication in a Cloud Dataflow batch pipeline.

## Bloque `cmeuatjzo002f07fm74i8fsj7`

Method 1: Use the Deduplicate transform

This is the recommended method. This approach removes duplicates from within the pipeline itself, before the data ever reaches its destination (the sink).

This is a high-level, built-in Apache Beam transform designed specifically for this task. It is the simplest and most direct way to remove duplicate elements. It works by inspecting each element and discarding any it has seen before based on the element's entire value or a key you define. It does not require you to manually use GroupByKey.

## Bloque `cmeuatvwd015607g2gpmz0cnk`

This works in three steps:

Click each button to expand the 3 items and learn more.

## Bloque `cmeuatvwd015707g2f6fw277o`

Extract a Unique Key
Apply the Transform
Windowing

### Estado visible: Extract a Unique Key

Extract a Unique Key

You'll first need to derive a unique key from each data record that identifies it. This could be a single field like a transaction_id or a composite key made from multiple fields.

For a collection of complex objects (like dictionaries), you provide a function (lambda) to extract a unique key.

Apply the Transform
Windowing

### Estado visible: Apply the Transform

Extract a Unique Key
Apply the Transform

Use the Deduplicate transform (e.g., Deduplicate.by(key_function)) to filter out records with a key that has already been processed.

Windowing

### Estado visible: Windowing

Extract a Unique Key
Apply the Transform
Windowing

For batch pipelines, you don't need to specify a time duration. The transform will operate over the entire input PCollection.

## Bloque `cmeuaup9h010a07luf05t2381`

Code example: Deduplicating a Batch PCollection

## Bloque `cmeuau8ha002t07cr9xuc32bg`

import apache_beam as beam
from apache_beam.transforms.deduplicate import Deduplicate

# Example PCollection with duplicate records
with beam.Pipeline() as p:
 raw_data = p | 'Create' >> beam.Create([
 {'id': 1, 'value': 'A'},
 {'id': 2, 'value': 'B'},
 {'id': 1, 'value': 'A'}, # Duplicate record
 {'id': 3, 'value': 'C'},
 {'id': 2, 'value': 'B'} # Another duplicate
 ])
 
 # Deduplicate based on the 'id' field
 deduplicated_data = raw_data | 'Deduplicate' >> Deduplicate.by(lambda row: row['id'])

 # Log the results
 deduplicated_data | 'Log' >> beam.Map(print)

## Bloque `cmeubfcbc002i07g06fhyb3jm`

The benefits and drawbacks of this method

## Bloque `cmeubcpw700tf347htg4wdg49`

Click each flashcard to learn more.

## Bloque `cmeuaup9h010b07lu316g8k6v`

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

### Estado visible: control 0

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

### Estado visible: control 1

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

### Estado visible: control 2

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

### Estado visible: control 3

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

## Bloque `cmeuaxgtx002g07b98cp2amx0`

Method 2: Post-processing deduplication in BigQuery

This is a highly effective and common pattern for batch pipelines that load data into BigQuery. It offloads the work of deduplication from Dataflow to the more specialized, cost-effective environment of the data warehouse.

## Bloque `cmeuaxr9s014r07jh51osd2js`

This works in three steps:

Click each button to expand the 3 items and learn more.

## Bloque `cmeuaxr9s014s07jh59d51khv`

Load All Data
Execute a SQL Query
Deduplicate with SQL

### Estado visible: Load All Data

Load All Data

Run your Dataflow pipeline to load all records—including duplicates—into a staging table in BigQuery.

Execute a SQL Query
Deduplicate with SQL

### Estado visible: Execute a SQL Query

Load All Data
Execute a SQL Query

Use a process like a BigQuery scheduled query, Dataform, or Cloud Composer to periodically run a SQL query on the staging table.

Deduplicate with SQL

### Estado visible: Deduplicate with SQL

Load All Data
Execute a SQL Query
Deduplicate with SQL

This SQL query will copy only unique records from the staging table into your final production table. A common and powerful way to do this is with a MERGE statement, which can update existing records and insert new ones while ignoring duplicates.

## Bloque `cmeuaxzjc002h07ef0mjtbwa8`

Code example: Using MERGE in BigQuery

## Bloque `cmeuayk97002i07ef49rjdnby`

MERGE INTO `<project>.<dataset>.final_table` T
USING (
 SELECT *,
 ROW_NUMBER() OVER (PARTITION BY id ORDER BY timestamp DESC) AS rn
 FROM `<project>.<dataset>.staging_table`
) S
ON T.id = S.id
WHEN NOT MATCHED BY TARGET AND S.rn = 1 THEN
 INSERT (id, value, timestamp) VALUES(S.id, S.value, S.timestamp)

## Bloque `cmeuc6zqi00an347hc9nkhwkc`

The benefits and drawbacks of this method

## Bloque `cmeuayuzt016z07g2fmx8bvbq`

Click each flashcard to learn more.

## Bloque `cmeuayuzt017007g28604hubl`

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

### Estado visible: control 0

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

### Estado visible: control 1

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

### Estado visible: control 2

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

### Estado visible: control 3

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

## Bloque `cmeudn8v300nr347hohoaq8nk`

Choosing the right method

## Bloque `cmeudnwa8023e07lu3we3hnk1`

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

## Bloque `cmeuawkmh002907g9f8im6gq5`

*(sin texto visible)*

## Bloque `cmfxa5qkx001207ep38la0i24`

Next up: Hands on practice

In the next lab you'll get hands-on practice implementing the data validation tasks you learned thus far.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción: 
