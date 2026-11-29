# Schema evolution for batch pipelines

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592805` (kind: `html_bundle`, order: 15)
- Chunks: 27 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805

## [page] Control data quality in batch data pipelines - Schema evolution for batch pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0d3a457809b5cc85` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Schema evolution for batch pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `de0b360d228258fd` | Provenance: `recovered_local_resource`

## Schema evolution for batch pipelines

Schema evolution for batch pipelines

Managing structural changes

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

Transcript

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4511fe59bb6b19fa` | Provenance: `recovered_local_resource`

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

For Simple, Additive Changes
For Breaking, Structural Changes

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

Schema-on-Write vs. Schema-on-Read

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

Click each flashcard to learn more.

Click to flip

Schema-on-write

Click to flip

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `85655f1f628fe504` | Provenance: `recovered_local_resource`

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

Click each button to expand the 2 items and learn more.

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

Click each flashcard to learn more.

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `c09fb8c828c05ac7` | Provenance: `recovered_local_resource`

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

Schema evolution

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

The technical approach

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `e4f36023553f4b1a` | Provenance: `recovered_local_resource`

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

A process flow diagram

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `121894f3e524e3f9` | Provenance: `recovered_local_resource`

Next up

On the next page, you'll take a short quiz about what you've learned so far.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Schema evolution for batch pipelines

Managing structural changes

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

Transcript

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4aec09f86864477a` | Provenance: `recovered_local_resource`

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

For Simple, Additive Changes
For Breaking, Structural Changes

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

Schema-on-Write vs. Schema-on-Read

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `7ab1f2d78889dab0` | Provenance: `recovered_local_resource`

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

Click each flashcard to learn more.

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

Click each button to expand the 2 items and learn more.

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

Click each flashcard to learn more.

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a57c90fdbb0e267` | Provenance: `recovered_local_resource`

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

Schema evolution

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

The technical approach

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0f31ae66b0494993` | Provenance: `recovered_local_resource`

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

A process flow diagram

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

## [recovered_html_bundle] html_bundle: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `8da25701d6a93324` | Provenance: `recovered_local_resource`

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

Next up

On the next page, you'll take a short quiz about what you've learned so far.

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `02660246558509d0` | Provenance: `visible_rise_state_not_full_coverage`

# Schema evolution for batch pipelines

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
Identificador Rise: `rMvFE7NGrTu69nY7_c1ps9u0n5usXKtw`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmdkxeho3045d07jm331qg3wp`

Managing structural changes

## Bloque `cmdkxehlj004w07g04xwh5mau`

At this point in your pipeline, you've cleaned and validated your data's content, and implemented a strategy to handle and log errors - but now, you face another important challenge: managing changes to the data's structure.

## Bloque `cmdn3zhx1009807dgd7pc32nc`

Business requirements evolve (a marketing team might add a new loyalty_points_earned field).

New data sources are added (a subsidiary might send extra fields in their billing files).

Source systems are updated.

All of these can cause data schemas to change. A pipeline built with a rigid, fixed schema is brittle and will fail on the next run, when these changes occur.

## Bloque `cmdn6pc1c004x07l28d5kc3v7`

Crucially, for batch pipelines, you cannot update a running job. Therefore, "handling" a schema change means deploying a new version of your pipeline that can process the new data structure correctly on its next scheduled run.

In the video below, you'll see how changes to Cymbal Superstore's business needs can affect its batch data pipelines.

Click the play button to watch the video.

## Bloque `cmhp1ubp206ww07i39pd4hwu6`

*(sin texto visible)*

## Bloque `cmfwmai5k06zu07klgk453lxr`

Transcript

### Estado visible: Transcript

Transcript

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `4d485c95c0832936` | Provenance: `visible_rise_state_not_full_coverage`

When the mobile app team at Cymbal Superstore, adds a new device type field to their transaction records, the main billing pipeline cannot simply crash. Such failures, create data backlogs and require reactive maintenance.

A resilient batch data pipeline must be designed to anticipate and accommodate schema changes without manual intervention and schema evolution is the management of changes to a data set structure over time.

## Bloque `cmdn4w5hn00dy07cw5gip8zqu`

Common challenges

For large-scale pipelines writing to a data sink, challenges generally fall into two categories:

Additive (Non-Breaking): Adding new, nullable columns. This is the most common and simplest case to handle.

Breaking: Deleting columns, changing a data type (e.g., STRING to INTEGER), or renaming a field. These require more advanced patterns to avoid pipeline failures and downstream impact.

The goal is to design the sink to automatically add these new columns to the destination, ensuring the data can land and the pipeline job is not interrupted.

For pipelines built with templates or job builder UI (Dataflow), the goal remains the same: to handle changes without breaking the pipeline on the next run. While developers can control this in code, templates and UIs offer simpler, parameter-based approaches.

## Bloque `cmdo1j0zm001u07cc6boj7aj0`

A critical technical constraint in Dataflow is that you cannot update a running batch pipeline.  Therefore, for batch jobs, "managing schema evolution" means ensuring the next version or next run of the pipeline can execute successfully without manual intervention.

The key distinction is that you are configuring the behavior of a new batch job at launch time, not updating a job that is already running.

## Bloque `cmdo3x04800k2347ehm1i70w8`

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3d19228fdb87e286` | Provenance: `visible_rise_state_not_full_coverage`

Managing schema evolution

The strategy for handling schema evolution depends entirely on the nature of the change. The approach is standard across the industry, regardless of the specific ETL tool you use.

## Bloque `cmdn4vswr05f207mr9ub36a4f`

For Simple, Additive Changes
For Breaking, Structural Changes

### Estado visible: For Simple, Additive Changes

For Simple, Additive Changes

Simple changes, like adding new fields to source data, are typically managed by a feature within the data processing tool itself.

In Dataflow templates (e.g., "Cloud Storage Text to BigQuery") or the Job Builder UI, you enable schema evolution through job parameters presented in the user interface.

The UI will present options to configure the behavior of the underlying connector.

Write Disposition: You would typically set this to Append to table or Overwrite table.

Schema Update Options: You may see a dedicated checkbox or option list. To allow new fields, you would enable the equivalent of Allow field addition.

With Serverless for Apache Spark templates, you enable schema merging by providing a specific parameter via the command line. When you run the template, you'll include an argument like --merge-schema=true. This configures the underlying Spark job to automatically add new columns found in the source data to the destination, ensuring the job doesn't fail.

For Breaking, Structural Changes

### Estado visible: For Breaking, Structural Changes

For Simple, Additive Changes
For Breaking, Structural Changes

Breaking changes, such as altering a field's data type or renaming a column, cannot be handled automatically as they would corrupt the existing table structure. The industry-standard, tool-agnostic solution for this is the Facade View Pattern.

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a5e356b04a5215a` | Provenance: `visible_rise_state_not_full_coverage`

This architectural pattern isolates data consumers from backend changes, ensuring a seamless transition with no downtime.

Deploy a New Pipeline. Configure and deploy an updated version of your pipeline to write the transformed data to a new, separate destination table (e.g., data_v2).

Create a Unifying View. In your data warehouse, create or update a single VIEW that sits in front of both the old and new tables. This view uses a UNION ALL statement to combine the data and present it as a single, consistent table.

Redirect Consumers. Point all downstream dashboards, reports, and applications to this stable facade view instead of the underlying physical tables.

## Bloque `cmdnnaqpn0192347e1tuqe0lg`

Strategies for complex schema changes

Templates are designed for common patterns. While they excel at handling simple changes like adding new fields, more complex scenarios often require a custom-coded pipeline.

Field type changes: A standard template will likely fail if it encounters a data type change (e.g., a STRING that is now a FLOAT). Handling this requires custom transformation logic that is typically beyond the scope of a pre-built template.

## Bloque `cmf7gmbqs004i07f8268uagsp`

Schema-on-Write vs. Schema-on-Read

## Bloque `cmf7gm5ka020n07i1a6xa6q8f`

As a data engineer, it's important that you understand the difference between two data modeling approaches: schema-on-write vs. schema-on-read. Understanding both schema models is critical because your batch pipeline's primary job is often to read from one and write to the other.

## Bloque `cmf7gm5ka020o07i10b916fla`

Click each flashcard to learn more.

## Bloque `cmf7gm5ka020p07i14i2v7t5a`

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `5c47b1f1ea08beb9` | Provenance: `visible_rise_state_not_full_coverage`

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 0

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 1

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 2

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

### Estado visible: control 3

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `0b8107e7eb6e78e4` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Schema-on-write

Click to flip

The schema is strictly enforced when the pipeline tries to write the data.

BigQuery operates on this model, requiring data to conform to a predefined table structure.

Click to flip

Schema-on-read

Click to flip

Data is stored in its raw format, often in files like JSON or CSV in a Cloud Storage data lake.

The structure is flexible, and a schema is only applied when the pipeline reads the data

## Bloque `cmf7gm5ka020q07i1f88u25xp`

This choice fundamentally determines where the work of data structuring and validation occurs, which in turn impacts pipeline design, query performance, and overall data governance.

For a business like Cymbal Superstore, which relies on timely and accurate financial reporting, the chosen approach has direct consequences for business trust and operational efficiency.

## Bloque `cmf7gm5ka020r07i15bvldd9d`

Click each button to expand the 2 items and learn more.

## Bloque `cmf7gm5ka020s07i1coh5eisq`

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

### Estado visible: Schema-on-write: the data warehouse approach

Schema-on-write: the data warehouse approach

Pipelines clean, structure, and validate data before loading it into a data warehouse.

This "write-time" enforcement guarantees two key benefits: high query performance and excellent data quality, as the warehouse only accepts data that conforms to a predefined structure.

The trade-off is ingestion rigidity. Your pipeline must be explicitly designed to manage source schema changes to prevent write failures when incoming data doesn't match the destination's schema.

Schema-on-read: the data lake approach

### Estado visible: Schema-on-read: the data lake approach

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `a87f62163f8e8992` | Provenance: `visible_rise_state_not_full_coverage`

Schema-on-write: the data warehouse approach
Schema-on-read: the data lake approach

Raw data is loaded directly into a data lake, like Cloud Storage, with minimal upfront transformation.

This approach offers maximum flexibility for ingesting complex or evolving datasets, but it pushes the complexity downstream. The primary drawback is slower query performance, as data must be parsed and validated every time it's read.

Without rigorous governance, this model risks creating a "data swamp"—a collection of inconsistent and poorly documented files that shifts the burden of cleansing and interpretation entirely onto the analyst.

## Bloque `cmf7gm5ka020t07i19sp79plq`

The strategy

For reliable, high-performance analytics, the schema-on-write model is often chosen. But there are challenges inherent to that choice and you must decide how you'll manage schema changes. There are two primary strategies:

## Bloque `cmf7gm5ka020u07i15d4wcntj`

Click each flashcard to learn more.

## Bloque `cmf7gm59b004g07dn5vr1aahd`

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `5c4c577732b245fe` | Provenance: `visible_rise_state_not_full_coverage`

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 0

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 1

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 2

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `b5d57c45ace7746e` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

### Estado visible: control 3

Click to flip

Reactive Management

Click to flip

This approach uses pipeline features to handle simple, additive changes automatically at runtime.

It's easy to implement for adding new fields but lacks formal governance and will fail on any breaking change.

Templates and UI-based tools are perfect for implementing a reactive strategy.

Click to flip

Proactive Management ("Schema as Code")

Click to flip

This is a more robust strategy where schema definitions are stored in version control (like Git) and managed through a formal review process.

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

## Bloque `cmf7gojkt004w07b49txjgnoj`

Schema evolution

## Bloque `cmf7go5ek026a07jghz9b224i`

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3a8a9fa84cf7e845` | Provenance: `visible_rise_state_not_full_coverage`

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

## Bloque `cmf7go5ek026b07jg161mey1q`

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

## Bloque `cmf7go5ek026c07jg56xe9kza`

The technical approach

The solution is to run a Serverless for Apache Spark job that executes Spark SQL commands to directly modify the Iceberg table. For safety and simplicity, the demo first targets a sampled version of the main table, random_events_sampled, which has the same structure and data but fewer rows.

Apache Iceberg's transactional capabilities ensure that these changes are atomic and safe. This means the operation either fully succeeds or leaves the table untouched, preventing data corruption during the modification.

## Bloque `cmf7go5ek026d07jg0i774rz3`

A process flow diagram

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `b7c3cdb1d9f147d9` | Provenance: `visible_rise_state_not_full_coverage`

The diagram below  illustrates the steps the Serverless Apache Spark job takes to evolve the table schema and backfill the new data.

## Bloque `cmf7go5ek026e07jgbr4b2kyn`

*(sin texto visible)*

### Estado visible: Marker, Initial state, 1, Not viewed

Initial state

Initial data table.

### Estado visible: Marker, Initial state, 1, Viewed

*(sin texto visible)*

### Estado visible: Marker, Initial state, 1, Viewed

Initial state

Initial data table.

### Estado visible: Marker, Final state, 5, Not viewed

Final state

Updated table.

### Estado visible: Marker, Final state, 5, Viewed

*(sin texto visible)*

### Estado visible: Marker, Final state, 5, Viewed

Final state

Updated table.

### Estado visible: Marker, Validation, 6, Not viewed

Validation

Verify table update.

### Estado visible: Marker, Validation, 6, Viewed

*(sin texto visible)*

### Estado visible: Marker, Validation, 6, Viewed

Validation

Verify table update.

## Bloque `cmf7go5ek026f07jggqlwhlc4`

1

Initial state: The process starts with the random_events_sampled Iceberg table stored on Google Cloud Storage. This table does not have the OS column.

2

Spark logic: A PySpark script (events_temp.py) is written containing the logic to first alter the table's schema and then update its data.

3

Execution engine: This script is submitted as a batch job to Serverless for Apache Spark, which handles all the underlying compute infrastructure. The job can be monitored from the Dataproc UI in the console.

4

Table modification: Spark executes two key SQL commands. The ALTER TABLE command adds the new column to Iceberg's metadata, and the UPDATE command scans the table to populate the new column based on the specified logic.

5

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `cbd96f4929aaaa9b` | Provenance: `visible_rise_state_not_full_coverage`

Final state: After the job succeeds, the Iceberg table on Cloud Storage is updated with the new schema and data. No data was moved, and no new table was created; the change happened in place.

6

Validation: Because Iceberg tables can be registered in BigLake, you can immediately query the table using standard BigQuery SQL to verify the change is live and correct.

## Bloque `cmf7go5ek026g07jg7szv0dr5`

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1w3r606x607i39xocf671`

*(sin texto visible)*

## Bloque `cmf7go5ek026i07jg4jcm2uys`

Transcript

### Estado visible: Transcript

Transcript

In this demo on schema evolution, we'll focus on the events table, which contains several columns.

The primary goal is to extract a new column for a machine learning use case. We need to identify the operating system, or OS, from which each user event originated.

While the table already has a browser column that can act as a proxy, we want to create a simpler, derived OS column. This will allow our machine learning models to more easily integrate this information for training purposes. To achieve this, we will use a Spark batch job to create a new column named OS and populate it. For simplicity, instead of running this on the entire events table, we have created a sample version called random_events sampled. This table is a small subset of the original but uses the same schema and data, allowing us to perform a test run and see how the new column will look.

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `86190964561a305a` | Provenance: `visible_rise_state_not_full_coverage`

The Spark job is configured to point to the Data Catalog and the input table, "random_events_sampled." The query logic performs two main functions. First, it adds the new OS column to the table, and second, it updates the table to populate this new column. The population logic infers the OS type, such as iOS, Android, Mac, or Windows, based on the browser string. If the OS cannot be determined, it's classified as unknown.

In the terminal, I'll start the Spark job to modify the existing Iceberg table by adding and populating the new column.

Once submitted, we can monitor the batch job's progress, logs, and status from the Dataproc Batches page in the console. Both in the console and in the logs, we get confirmation that the batch run is finished and was successful.

Now, let's query the random events sample table again to confirm the schema has changed. What we see is a new column that contains the updated OS types for each row. By re-running the query in the BigQuery interface, we can now see the new OS column in the results.

This demonstrates a successful schema evolution, where we modified the existing table in place. We were able to add a new column, populate it with data, and can now use this enhanced table for future use cases.

## Bloque `cmf7go5ek026j07jgcvwi0j0z`

Code from the demo video

## Bloque `cmf7go5ek026k07jgdvvm5y17`

Click the buttons to expand the 2 items and see the code used in the demo.

## Bloque `cmf7go52f004a07d9dxbcdi8m`

Demo: events_temp.py
Demo Execution Steps

### Estado visible: Demo: events_temp.py

Demo: events_temp.py

import datetime

from pyspark.sql import SparkSession

from pyspark.sql.functions import col, current_timestamp, lit

# --- Configuration ---

# Define your GCS paths for the Iceberg and BigQuery jars

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `3aff48d215781866` | Provenance: `visible_rise_state_not_full_coverage`

ICEBERG_SPARK_RUNTIME_JAR = "gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar"

ICEBERG_BIGQUERY_CATALOG_JAR = "gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar"

# Define your catalog properties

CATALOG_NAME = "bqms"

CATALOG_IMPL = "org.apache.iceberg.spark.SparkCatalog"

CATALOG_BIGQUERY_IMPL = "org.apache.iceberg.gcp.bigquery.BigQueryMetastoreCatalog"

WAREHOUSE_PATH = "gs://dw-387711160261-bucket/warehouse"

GCP_PROJECT = "<your-project-ID>"

GCP_LOCATION = "<your-region>"

# Input and output table names

INPUT_EVENTS_TABLE = f"{CATALOG_NAME}.ecommerce.random_events_sampled"

# --- SparkSession Initialization ---

# Create a SparkSession with the necessary Iceberg and BigQuery configurations.

spark = (

SparkSession.builder.appName("DemonstrateSchemaEvolution")

.config("spark.jars", f"{ICEBERG_SPARK_RUNTIME_JAR},{ICEBERG_BIGQUERY_CATALOG_JAR}")

.config(f"spark.sql.catalog.{CATALOG_NAME}", CATALOG_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.catalog-impl", CATALOG_BIGQUERY_IMPL)

.config(f"spark.sql.catalog.{CATALOG_NAME}.warehouse", WAREHOUSE_PATH)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_project", GCP_PROJECT)

.config(f"spark.sql.catalog.{CATALOG_NAME}.gcp_location", GCP_LOCATION)

# Ensure Iceberg extensions are enabled for Spark SQL

.config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")

.getOrCreate()

)

spark.sparkContext.setLogLevel("WARN")

try:

spark.sql(f"""

ALTER TABLE {INPUT_EVENTS_TABLE}

ADD COLUMN OS STRING COMMENT 'Operating System derived from browser agent string'

""").show()

spark.sql(f"""UPDATE {INPUT_EVENTS_TABLE}

SET OS = CASE

WHEN browser ILIKE '%iPhone%' OR browser ILIKE '%iPad%' OR browser ILIKE '%iOS%' THEN 'iOS'

## [rise_deep_observation] Observación: 592805
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592805
ID: `a05f4d4c1605b5b6` | Provenance: `visible_rise_state_not_full_coverage`

WHEN browser ILIKE '%Android%' THEN 'Android'

WHEN browser ILIKE '%Mac OS X%' OR browser ILIKE '%Macintosh%' THEN 'Mac'

WHEN browser ILIKE '%Windows NT%' THEN 'Windows'

ELSE 'Other/Unknown' -- Handle cases that don't match or are not relevant

END

WHERE OS IS NULL; -- Only update rows where OS is NULL for initial data population

""").show()

except Exception as e:

print(f"An error occurred: {e}")

raise e

finally:

# Stop the SparkSession

spark.stop()

Demo Execution Steps

### Estado visible: Demo Execution Steps

Demo: events_temp.py
Demo Execution Steps

export ICEBERG_SPARK_RUNTIME_JAR=gs://<your-bucket-name>/iceberg/jars/iceberg-spark-runtime-3.5_2.12-1.6.1.jar

export ICEBERG_BIGQUERY_CATALOG_JAR=gs://spark-lib/bigquery/iceberg-bigquery-catalog-1.6.1-1.0.1-beta.jar

gcloud dataproc batches submit pyspark events_temp.py     --deps-bucket=gs://<your-bucket-name>     --network=<your-network-name>     --region=<your-region>    --jars=$ICEBERG_SPARK_RUNTIME_JAR,$ICEBERG_BIGQUERY_CATALOG_JAR   --version=2.2 --project google.com:hadoop-cloud-dev

## Bloque `cmdkxek7500aj07gk8szxdhh1`

*(sin texto visible)*

## Bloque `cmfxa0qv5000r07dng0d59dny`

Next up

On the next page, you'll take a short quiz about what you've learned so far.

Imagen visible: `images/74aba5f26b5b4613.png`
Descripción:

Imagen visible: `images/6c3913d103ab04fd.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

