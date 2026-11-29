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

Using templates in this way ensures that all jobs adhere to the same data quality standards, reduces code duplication, and allows engineers to focus on business logic rather than boilerplate error handling.

Review

A batch pipeline must process records into a data warehouse, handling errors ranging from bad formatting to complex business rule violations. The pipeline must process valid records without interruption while isolating all invalid ones for review.

What is the best architectural pattern for this requirement?

Click the button that has the correct response to the question above.

Fail the entire pipeline on any error and alert the team.
Use a Dead Letter Queue to capture failed records for later analysis.
Write complex logic to attempt to correct all errors inline.