## Log and analyze errors

Log and analyze errors

Beyond routing

The DLQ pattern is about routing bad records. But, there's a complementary and equally important aspect: the logging and analysis of data quality issues. A DLQ tells you what failed, but effective logging tells you why and how often.

While a DLQ is essential for separating bad data, a mature data quality strategy also involves robust logging and analysis to identify trends and triage issues.

Simply routing records isn't enough; you need to understand the nature and volume of your data errors. This is where error logs and error tables come into play.

Click each button to expand the 2 items and learn more.

Error Logs (The "Why")
Error Tables (The "How Often")

Dataflow: using the job builder UI and templates

When you launch a Google-provided template, either through the job builder UI or the command line, you will get two outputs

1

The DLQ: the series of files containing the raw, problematic records.

2

The error log: the template logs detailed error messages to Cloud Logging
(opens in a new tab)
.

Each log entry includes the reason for the failure (e.g., "Failed to parse JSON" or "Field 'sale_amount' has an invalid value"), which is critical for debugging.

You can then create a log-based metric in Cloud Monitoring
(opens in a new tab)
 to count these specific errors and build an error table by sinking these logs to BigQuery, for example.

Serverless for Apache Spark: using templates

Serverless for Apache Spark automatically streams all driver and executor logs from your Spark application directly into Cloud Logging. A well-designed template leverages this integration for robust error analysis.

Instead of just silently filtering invalid records, a production-grade template is designed to be "loud" about its findings.

When the template's validation logic detects a bad record, it uses a logger to write a structured message to its standard output.

This message, containing details like the transaction_id and the specific error ("sale_amount cannot be negative"), becomes an "Error Log" entry in Cloud Logging.

This approach separates real-time debugging from long-term analytics:

1

DLQ: The DataFrame of invalid records is written to Cloud Storage, preserving the failed data.

2

Error log (in Cloud Logging): You can immediately go to the Logs Explorer in the Google Cloud console, filter for your batch job, and see the detailed, row-level error messages your template generated. This is your primary tool for troubleshooting a specific job run.

3

Error table (in BigQuery): As a final step, the template should also aggregate the errors from the DLQ DataFrame (e.g., count errors by type) and write this summary to a dedicated error table in BigQuery. This provides the "How Often" view for long term trend analysis and dashboarding.

By incorporating error logs in Cloud Logging and creating dedicated error tables, you move from simply handling bad data to actively monitoring and improving our data quality, one of your key responsibilities as a data engineer.

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Validate and cleanse with Serverless for Apache Spark

In the following demo, you'll cover the practical implementation of data validation and cleansing, which are two critical processes in data management to ensure data quality and reliability.

•

Data validation is about ensuring data meets predefined rules and standards, like checking data types or formats.

•

Data cleansing is the process of identifying, correcting, and removing inconsistent or bad data.

Data cleansing process flow

Implementing a pipeline that automatically handles data quality issues can be broken down in five steps:

Click each button to expand the 5 items and learn more.

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

Implementation with PySpark functions

You'll need to use PySpark script to implement this logic. The script uses a combination of Spark's DataFrame API and built-in functions to apply the rules.

Watch the video below to see how data validation and cleansing are implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Key PySpark functions

•

when(): This is a conditional function used to apply a rule. For example,

when(isnull(col("created_at")), ...) checks if the created_at column is null.

•

trim(): A cleansing function that removes leading and trailing whitespace from a string column. This is used to fix data inconsistencies, such as an empty string that contains only spaces.

•

concat(): Used to build a new string by joining multiple values. In our case, we use it to add a validation error message to a new column for each rule a record fails.

•

filter(): This function is used to split the data. You can filter the DataFrame to keep only the valid records or only the invalid records.

Code from the demo video

The following Python script reads data from the input Iceberg table, applies validation rules and cleansing logic, and separates valid from invalid records. Invalid records are enriched with a `validation_errors` column and written to a separate Iceberg table.

Click the button to expand the item and see the code used in the demo.

PySpark script for data validation and cleansing

For more details on how to manage Serverless for Apache Spark batch workloads using operators in Cloud Composer DAGs, check out the official documentation, Run Dataproc Serverless workloads with Cloud Composer.
(opens in a new tab)

Review

Which component is primarily used for long-term trend analysis and understanding systemic data quality problems by aggregating error information?

Dead Letter Queue (DLQ)

Error log (e.g., in Cloud Logging)

Data cleansing functions

Error table (e.g., in BigQuery)

SUBMIT


Incorrect

Error tables are structured to aggregate data quality issues, making them suitable for querying to understand trends, prioritize fixes, and identify systemic problems.

The DLQ is primarily for isolating and storing the raw, problematic records so the main pipeline can continue. While essential for not losing data, it's not structured for aggregated analysis.

Error logs provide detailed, event-level context for each failure, crucial for troubleshooting specific instances.

Data cleansing functions are used to correct or remove inconsistencies in the data, but they don't inherently provide aggregated error analysis.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Log and analyze errors

Beyond routing

The DLQ pattern is about routing bad records. But, there's a complementary and equally important aspect: the logging and analysis of data quality issues. A DLQ tells you what failed, but effective logging tells you why and how often.

While a DLQ is essential for separating bad data, a mature data quality strategy also involves robust logging and analysis to identify trends and triage issues.

Simply routing records isn't enough; you need to understand the nature and volume of your data errors. This is where error logs and error tables come into play.

Click each button to expand the 2 items and learn more.

Error Logs (The "Why")
Error Tables (The "How Often")

Dataflow: using the job builder UI and templates

When you launch a Google-provided template, either through the job builder UI or the command line, you will get two outputs

1

The DLQ: the series of files containing the raw, problematic records.

2

The error log: the template logs detailed error messages to Cloud Logging
(opens in a new tab)
.

Each log entry includes the reason for the failure (e.g., "Failed to parse JSON" or "Field 'sale_amount' has an invalid value"), which is critical for debugging.

You can then create a log-based metric in Cloud Monitoring
(opens in a new tab)
 to count these specific errors and build an error table by sinking these logs to BigQuery, for example.

Serverless for Apache Spark: using templates

Serverless for Apache Spark automatically streams all driver and executor logs from your Spark application directly into Cloud Logging. A well-designed template leverages this integration for robust error analysis.

Instead of just silently filtering invalid records, a production-grade template is designed to be "loud" about its findings.

When the template's validation logic detects a bad record, it uses a logger to write a structured message to its standard output.

This message, containing details like the transaction_id and the specific error ("sale_amount cannot be negative"), becomes an "Error Log" entry in Cloud Logging.

This approach separates real-time debugging from long-term analytics:

1

DLQ: The DataFrame of invalid records is written to Cloud Storage, preserving the failed data.

2

Error log (in Cloud Logging): You can immediately go to the Logs Explorer in the Google Cloud console, filter for your batch job, and see the detailed, row-level error messages your template generated. This is your primary tool for troubleshooting a specific job run.

3

Error table (in BigQuery): As a final step, the template should also aggregate the errors from the DLQ DataFrame (e.g., count errors by type) and write this summary to a dedicated error table in BigQuery. This provides the "How Often" view for long term trend analysis and dashboarding.

By incorporating error logs in Cloud Logging and creating dedicated error tables, you move from simply handling bad data to actively monitoring and improving our data quality, one of your key responsibilities as a data engineer.

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Validate and cleanse with Serverless for Apache Spark

In the following demo, you'll cover the practical implementation of data validation and cleansing, which are two critical processes in data management to ensure data quality and reliability.

•

Data validation is about ensuring data meets predefined rules and standards, like checking data types or formats.

•

Data cleansing is the process of identifying, correcting, and removing inconsistent or bad data.

Data cleansing process flow

Implementing a pipeline that automatically handles data quality issues can be broken down in five steps:

Click each button to expand the 5 items and learn more.

Step 1: Input
Step 2: Process
Step 3: Split
Step 4: Output 1 - Curated data
Step 5: Output 2 - Invalid data

Implementation with PySpark functions

You'll need to use PySpark script to implement this logic. The script uses a combination of Spark's DataFrame API and built-in functions to apply the rules.

Watch the video below to see how data validation and cleansing are implemented using Google Cloud Serverless for Apache Spark.

Click the play button to watch the video.

Transcript

Key PySpark functions

•

when(): This is a conditional function used to apply a rule. For example,

when(isnull(col("created_at")), ...) checks if the created_at column is null.

•

trim(): A cleansing function that removes leading and trailing whitespace from a string column. This is used to fix data inconsistencies, such as an empty string that contains only spaces.

•

concat(): Used to build a new string by joining multiple values. In our case, we use it to add a validation error message to a new column for each rule a record fails.

•

filter(): This function is used to split the data. You can filter the DataFrame to keep only the valid records or only the invalid records.

Code from the demo video

The following Python script reads data from the input Iceberg table, applies validation rules and cleansing logic, and separates valid from invalid records. Invalid records are enriched with a `validation_errors` column and written to a separate Iceberg table.

Click the button to expand the item and see the code used in the demo.

PySpark script for data validation and cleansing

For more details on how to manage Serverless for Apache Spark batch workloads using operators in Cloud Composer DAGs, check out the official documentation, Run Dataproc Serverless workloads with Cloud Composer.
(opens in a new tab)

Review

Which component is primarily used for long-term trend analysis and understanding systemic data quality problems by aggregating error information?

Dead Letter Queue (DLQ)

Error log (e.g., in Cloud Logging)

Data cleansing functions

Error table (e.g., in BigQuery)

SUBMIT


Incorrect

Error tables are structured to aggregate data quality issues, making them suitable for querying to understand trends, prioritize fixes, and identify systemic problems.

The DLQ is primarily for isolating and storing the raw, problematic records so the main pipeline can continue. While essential for not losing data, it's not structured for aggregated analysis.

Error logs provide detailed, event-level context for each failure, crucial for troubleshooting specific instances.

Data cleansing functions are used to correct or remove inconsistencies in the data, but they don't inherently provide aggregated error analysis.

TAKE AGAIN