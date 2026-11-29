# Batch data validation and cleansing

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592803` (kind: `html_bundle`, order: 13)
- Chunks: 24 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803

## [page] Control data quality in batch data pipelines - Batch data validation and cleansing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `521bda58723f1fd6` | Provenance: `extracted_page`

# Control data quality in batch data pipelines - Batch data validation and cleansing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `6bc1908afd442362` | Provenance: `recovered_local_resource`

## Batch data validation and cleansing

Batch data validation and cleansing

Control data quality in batch data pipelines

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

Transcript

Data validation

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `855b6430f523c534` | Provenance: `recovered_local_resource`

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Managing validation - a side by side comparison

Feature

Dataflow (Apache Beam)

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `24a73db48f1bc382` | Provenance: `recovered_local_resource`

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

Technical resources

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

Templates and job builder for data quality

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

Dataflow: Using the job builder UI and templates

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

•

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `f33fff2c60e158a0` | Provenance: `recovered_local_resource`

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

Serverless for Apache Spark: Using templates

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

•

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `90a47b723faf4483` | Provenance: `recovered_local_resource`

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
    source_df=raw_transactions_df, 
    not_null_cols=["transaction_id", "customer_id"],
    valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `594d09ee16942c7f` | Provenance: `recovered_local_resource`

Click the button that has the correct response to the question above.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Batch data validation and cleansing

Control data quality in batch data pipelines

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

Transcript

Data validation

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `01c537d152299af1` | Provenance: `recovered_local_resource`

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Managing validation - a side by side comparison

Feature

Dataflow (Apache Beam)

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `db0b84ea9d00f681` | Provenance: `recovered_local_resource`

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

Technical resources

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

Templates and job builder for data quality

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `cc7781ce5ee57815` | Provenance: `recovered_local_resource`

Dataflow: Using the job builder UI and templates

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

•

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

Serverless for Apache Spark: Using templates

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `7a1506b4067cdf61` | Provenance: `recovered_local_resource`

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

•

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
    source_df=raw_transactions_df, 
    not_null_cols=["transaction_id", "customer_id"],
    valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

## [recovered_html_bundle] html_bundle: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `ddf5958c1ed5d991` | Provenance: `recovered_local_resource`

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

Click the button that has the correct response to the question above.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `c67aadb7dc3e6461` | Provenance: `visible_rise_state_not_full_coverage`

# Batch data validation and cleansing

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
Identificador Rise: `3aeyZ0838KriPFb92Hqw-906lC__uMHG`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7g9ey9024b07jgddizavvg`

Control data quality in batch data pipelines

## Bloque `cmf7g9ey9024c07jg26o74xvg`

In Module 2, you focused on designing a high-performance and scalable architecture for your batch pipelines. You now have a blueprint for a system that can handle massive data volumes efficiently. However, a fast pipeline is only valuable if the data it produces is accurate and trustworthy.

## Bloque `cmf7g9ey9024d07jg8bubc7p3`

As Cymbal Superstore integrates billing data from its global operations, it encounters a host of data quality challenges.

Incorrect transaction amounts.

Missing customer IDs.

Duplicate entries from system glitches.

Variations in data structure (schema) from different data sources.

Customer addresses with varied character encodings.

These issues directly threaten the reliability of Cymbal's financial records and the accuracy of their customer invoicing, making data quality a top-priority business problem.

## Bloque `cmf7g9ey9024e07jgdqnx2l68`

The video below provides more details about what you'll cover in this module.

Click the play button to watch the video.

## Bloque `cmhp1mnos05qr07i46p72c7zw`

*(sin texto visible)*

## Bloque `cmfvjb7ru02i607m7c8q4b7bu`

Transcript

### Estado visible: Transcript

Transcript

Welcome to data quality in batch data pipelines. module three of the build batch data pipelines course. This module is divided into three lessons.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `6a9a0d540b38b0e5` | Provenance: `visible_rise_state_not_full_coverage`

In lesson 1, you will implement robust data, validation, and error handling directly within your batch pipelines to control data quality. Then, in lesson two, you'll design pipelines that can handle changes to data structure without breaking. And finally, in lesson three, you'll apply scalable strategies to identify and remove duplicate records.

In this module, you shift your focus from speed and scale to accuracy and reliability. Let's dive in.

## Bloque `cmf7gd31s004d07f86fdx6bkf`

Data validation

## Bloque `cmdjdfgv9002407gkeje10syr`

Data validation and cleansing are two essential processes in data management that ensure the quality and reliability of your data.

## Bloque `cmeunpxd304ir07jh16xec53l`

•

Data validation checks if your data meets predefined rules and standards, such as data type checks or format constraints.

•

Data cleansing identifies and corrects or removes inconsistent, inaccurate, or malformed data.

## Bloque `cmeunpx8w00bp07hoevko7u60`

For companies like Cymbal Superstore,  processing millions of daily transactions from various sources—online, in-store, and mobile apps, can lead to raw data that is often messy, containing:

## Bloque `cmeunhd9700a507g0bvd7at1v`

Missing values (e.g., empty city names).

Inconsistent records (e.g., leading/trailing whitespace).

Data type issues (e.g., negative amounts).

## Bloque `cmeunsw7d012h347g45zey2x3`

Without validation and cleansing, poor data quality can lead to erroneous reports and poor business decisions for Cymbal Superstore.

As a data engineer, your goal is to implement logic that checks for completeness, conformity, consistency, and reasonableness.

## Bloque `cmdkj5iu603zz07hy6bghhr79`

Click to flip

Completeness

Click to flip

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `101319703f2f3042` | Provenance: `visible_rise_state_not_full_coverage`

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 0

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 1

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 2

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 3

Click to flip

Completeness

Click to flip

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `b745e78ef721096d` | Provenance: `visible_rise_state_not_full_coverage`

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 4

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

### Estado visible: control 5

Click to flip

Completeness

Click to flip

All expected data values are present, with no missing or null fields

Click to flip

Conformity

Click to flip

Checks if a single data point follows a rule, a predefined format, type, or pattern.

Click to flip

Consistency

Click to flip

Checks if a data point makes sense when compared to other related data points, across different locations and over time.

## Bloque `cmdm5jjza001g0798chsc63kp`

Dead letter queue (DLQ)

A DLQ is a standard concept in data engineering. It’s a mechanism for handling bad data without stopping your entire pipeline. When a record fails a validation check (e.g., a missing ID, a negative price), instead of throwing an error and crashing the job, you route that "dead" record to a separate location (the "queue" or "letter" file) for later inspection.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `944fa15054a83f4a` | Provenance: `visible_rise_state_not_full_coverage`

The video below is a quick look at how Cymbal Superstore manages data validation using DLQs and how this is implemented in Dataflow and Serverless for Apache Spark.

Click the play button to watch the video.

## Bloque `cmhp1ofxs05re07i4dkszejr3`

*(sin texto visible)*

## Bloque `cmg77m6da0bpa07ofags2g1k2`

Transcript

### Estado visible: Transcript

Transcript

Cymbal Superstore's raw and global billing data is inherently messy. A single malformed record could cause the entire process to fail. For example, an incorrect data type, such as a string in a numerical field, would cause all mathematical operations to fail, crashing. The pipeline transforms cannot parse unexpected date formats, such as a regional format instead of a required standard, which would cause a fatal processing error.

And if a name with international characters is saved with the wrong text encoding, it will lead to data corruption and potential read failures. This would delay critical financial reporting and require constant manual intervention to build resilient pipelines. You must programmatically validate your data and gracefully handle errors.

We will implement the dead-letter queue (DLQ) pattern. Instead of halting the pipeline, we will route invalid records to a separate storage location, such as a dead-letter table in BigQuery or a bucket in Cloud Storage for later analysis. This ensures the main pipeline can complete successfully with only clean data, while preserving invalid records for accountability and debugging.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `d07896c53215346c` | Provenance: `visible_rise_state_not_full_coverage`

Dead-letter queues are a design pattern that describes what you want to do, and data processing engines, like Dataflow and Dataproc Serverless for Spark, provide the tools to easily implement the pattern. In Dataflow, a DLQ is executed using a ParDo transform with tagged side outputs.

ParDo stands for "parallel do," and its job is to perform a parallel operation on every single element in your dataset. You might use it to extract certain fields from a set of raw input records or convert raw input into a different format. You might also use ParDo to convert processed data into an output format, like table rows for BigQuery or strings for printing. When you apply a ParDo transform, a custom function known as a "Do function" processes each individual record. Your Do function code must be fully serializable, idempotent, and thread-safe.

In this example, we're just counting the number of words in a line and returning the length of the line. Transformations are always going to work on one element at a time here. Valid records are directed to the main output, while invalid records are sent to a specially designated side output. This method is highly efficient, processing data in a single pass, which is crucial for optimizing batch pipeline performance.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `54285200470c81f6` | Provenance: `visible_rise_state_not_full_coverage`

In Dataproc Serverless for Spark batch pipelines, the best way to validate data is through a declarative approach using the DataFrame API. This means you tell Spark what validation rules to apply, and it figures out the most efficient way. The key is to use Spark's built-in Spark SQL functions, which are highly optimized for performance. You should avoid Python user-defined functions (UDFs) or complex validation, as they significantly impact performance by forcing Spark to repeatedly convert data between its internal format and Python. The correct high-performance pattern is to use built-in Spark SQL functions.

You can create a new column in your DataFrame to store any error messages. Then, using functions like `when` and `array_union`, you can define multiple validation checks. This collects all errors for a given row into that new column, allowing you to easily split your DataFrame into clean, valid data and erroneous, invalid data for separate handling. This method ensures both high performance and accurate data quality in your batch pipelines.

## Bloque `cmdmzias8006b07ar50v0b5w6`

Managing validation - a side by side comparison

## Bloque `cmdm75qv000cs06i9evpjd6vn`

Feature

Dataflow (Apache Beam)

Serverless for Apache Spark

Core tool

ParDo transform.

A series of declarative steps

Inspection logic

Use a DoFn class to write a ParDo transform that contains the validation logic (e.g., if transaction_id is null...).

Use a series of built-in functions like withColumn, when, and array_union to check for errors and collect them in a new errors column.

Routing mechanism

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `7f10b1180ca5ece5` | Provenance: `visible_rise_state_not_full_coverage`

ParDo can be configured with multiple outputs. You send valid records to the main output PCollection (to continue down the pipeline) and invalid records to a special tagged side output, beam.pvalue.TaggedOutput.

Use a filter transformation to split the DataFrame into two separate DataFrames: one where the errors column is empty (valid records) and one where it is not (invalid records).

Result

The records sent to the side output PCollection, become your Dead-Letter Queue.

The DataFrame containing records with errors becomes your Dead-Letter Queue.

## Bloque `cmdn0ex4n006m07c797apbyx3`

Technical resources

## Bloque `cmdjdfisq002i07eydyzg3ska`

For a deeper dive into ParDo and DoFn within Apache Beam, you can refer to the official documentation on ParDo
(opens in a new tab)
. This resource provides comprehensive details on how to implement and optimize ParDo transforms for various data processing needs.

For more technical information on built-in and user defined functions in Apache Spark, refer to the official documentation on functions
(opens in a new tab)
 from Apache Spark.

## Bloque `cmf7gfmnf004s07b44fo38y8w`

Templates and job builder for data quality

## Bloque `cmf7gfc4e020207i1dk5218x7`

While writing code from scratch offers maximum flexibility, templates and UIs provide speed and standardization, which are equally important in an enterprise setting.  Both Dataflow and Serverless for Apache Spark provide higher-level tools that standardize this process, reduce boilerplate code, and accelerate development.

## Bloque `cmf7gfc4e020307i1594801wr`

Dataflow: Using the job builder UI and templates

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `50062711f9ef284f` | Provenance: `visible_rise_state_not_full_coverage`

For many common use cases, like moving data from Cloud Storage to BigQuery, you don't need to write a ParDo yourself. Google Cloud provides pre-built Dataflow templates that have DLQ functionality included automatically.

## Bloque `cmf7gfc4e020507i1dqwe65ux`

•

When you launch a Google-provided template, either through the job builder UI or the command line, when relevant, the parameters may include an option to add  a path to the dead-letter-queue directory.

•

You simply provide a path to a Cloud Storage bucket. The template is already programmed to handle two types of errors automatically:

Parsing Errors: If a row in a source file (like a CSV or JSON) doesn't match the expected schema, it's sent to the DLQ.

Conversion Errors: If a value can't be converted to the target BigQuery data type (e.g., trying to load the text "apple" into an INTEGER column), it's sent to the DLQ.

## Bloque `cmf7gfc4e020407i1al4yenw0`

Google provides open source Dataflow templates
(opens in a new tab)
 that you can use instead of writing pipeline code. This page lists the available templates. Container images for these templates are hosted at gcr.io/dataflow-templates
(opens in a new tab)
.

## Bloque `cmf7gfc4e020607i10s6dboim`

Without writing any custom ParDo logic, you get a fully functional DLQ. This is the fastest way to implement basic error handling for standard ingestion jobs. When you need more complex, business-specific validation (e.g., checking if a sale_amount is positive), you would then move to writing a custom DoFn.

For best practices regarding the use of DLQs for large batch pipelines, check out Dataflow's official documentation
(opens in a new tab)
.

## Bloque `cmf7gfc4e020707i18kev5uhu`

Serverless for Apache Spark: Using templates

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `80504e98e46428a8` | Provenance: `visible_rise_state_not_full_coverage`

Similarly, for Spark, you can avoid rewriting the same validation and filtering logic for every job by using Serverless for Apache Spark templates
(opens in a new tab)
.

## Bloque `cmf7gfc4e020807i127k1a71v`

The Serverless for Apache Spark templates are open source, not an official or supported Google product. The template code is located in the GoogleCloudPlatform/dataproc-templates
(opens in a new tab)
 GitHub repository.

## Bloque `cmf7gfc4e020907i15if15gsh`

•

You would create a standardized, reusable PySpark script that encapsulates the DLQ pattern. This template would be parameterized to accept inputs like the source DataFrame, a list of columns that cannot be null, and a set of valid values for a specific field.

•

The template performs the standard steps internally:

Adds the errors column.

Runs the validation checks based on the parameters passed to it.

Splits the DataFrame.

Returns two DataFrames: one for valid records and one for the DLQ.

## Bloque `cmf7gfc4e020a07i13ix79oba`

Instead of writing dozens of lines of validation code in every new job, you or anyone on your team can simply import and call this template.

The following Python code snippet provides a simple example of a DLQ template.

## Bloque `cmf7gfc4e020b07i1cwec89dg`

# --- Inside a new Spark job ---
from data_quality_templates import apply_standard_validations

# Call the template to get the clean data and the DLQ
clean_df, dlq_df = apply_standard_validations(
 source_df=raw_transactions_df, 
 not_null_cols=["transaction_id", "customer_id"],
 valid_country_codes=["DE", "FR", "US", "CA"]
)

# Now, write the resulting DataFrames to their destinations
clean_df.write.format("bigquery").save("project.dataset.main_table")
dlq_df.write.format("json").save("gs://my-bucket/dlq/")

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `effbdc908b61eaa5` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7gfc1f004e07dndcs57ofm`

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

## Bloque `cmdjdfndn002r07ez46cw8na6`

*(sin texto visible)*

## Bloque `cmfvgkynl00k607jd714agjkf`

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

Click the button that has the correct response to the question above.

## Bloque `cmfvgkyi0003407er0xchhq5o`

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

### Estado visible: Fail the entire pipeline on any error and alert the team.

Fail the entire pipeline on any error and alert the team.

Not quite. Halting a pipeline for individual bad records is inefficient and lacks the required resilience for large-scale batch processing.

Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

### Estado visible: Use a Dead Letter Queue to capture failed records for later analysis.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.

Correct. A DLQ is the industry-standard pattern that isolates invalid records, allowing the main pipeline to continue processing good data.

Write complex logic to attempt to correct all errors inline.

## [rise_deep_observation] Observación: 592803
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592803
ID: `ac0daa552ddb2daa` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: Write complex logic to attempt to correct all errors inline.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.

This is a high-risk approach. Attempting to auto-correct complex business rule violations can lead to silent data corruption. A DLQ is the safer, more robust pattern for handling such errors.

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

