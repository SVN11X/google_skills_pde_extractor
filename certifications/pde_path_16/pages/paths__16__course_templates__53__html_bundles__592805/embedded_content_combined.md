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

A CI/CD pipeline applies approved changes to the data warehouse before the data pipeline runs. This provides a full audit trail and makes the entire system more reliable.

The Facade View Pattern is the essential, tool-agnostic architecture for this.

Schema evolution

In a modern data lakehouse, business requirements change constantly. You might need to add a new field to a massive historical dataset to support a new analytics or machine learning use case. In the past, this often required a complete, time-consuming, and expensive rewrite of the entire table.

The demonstration video below, shows the modern approach to this problem using Serverless for Apache Spark to perform an in-place schema evolution on an Apache Iceberg table, a core capability for agile data engineering.

The business problem

Cymbal Superstore's data science team wants to build a model to understand user behavior based on their operating system. The events table contains a browser string (e.g., "Chrome on Windows NT"), but not a simple OS column (e.g., "Windows"). The team needs a simplified OS column derived from the browser information to easily integrate into their training models. Your task as a data engineer is to add this new OS column to the table and populate it with the correct data.

The technical approach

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

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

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

Watch the video below to see how schema evolution is implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Code from the demo video

Click the buttons to expand the 2 items and see the code used in the demo.

Demo: events_temp.py
Demo Execution Steps

Next up

On the next page, you'll take a short quiz about what you've learned so far.