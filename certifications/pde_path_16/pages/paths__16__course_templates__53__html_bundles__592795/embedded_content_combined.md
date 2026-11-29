## Large scale data transformations

Large scale data transformations

Transform data at scale

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

Transcript

Core principles of transformation

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

•

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

What are transformations

Transformations involve a spectrum of operations.

•

Cleansing to correct errors and handle missing data.  

•

Standardization to ensure consistent formats and values.

•

Deduplication to remove redundant records.

•

Aggregation to summarize data.

•

Enrichment to combine data with external sources.

•

Restructuring to reshape data for specific needs.

Click each tab below to learn more about the principles that guide these processes.

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Immutability to ensure data records, once created, are not changed..

All these operations must be performed with effective parallelization to handle large volumes efficiently.

Dataflow transforms

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

ParDo
GroupByKey
Combine
CoGroupByKey

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

Transforms with Serverless for Apache Spark

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

Data Cleansing
Data Enrichment and Joins

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

Decision making with a holistic view

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

Transcript

Using job builder UI and Dataflow templates

You can implement joins and aggregations in Dataflow using the job builder by referencing a pre-built or custom template and defining its parameters. This method allows you to construct complex pipelines without writing explicit code.

The job builder UI in the Google Cloud console provides a form-based UI where you can quickly define your Dataflow job.  To perform transformations, you use a Google-provided template that encapsulates the necessary Apache Beam logic.

For example, to join two datasets from Cloud Storage, you would use a template like Join_two_files_and_write_to_BigQuery. In the YAML file, you would then specify the parameters for this template, such as:

inputFile1 and inputFile2: The Cloud Storage paths to your source files.

joinKey1 and joinKey2: The column headers to use as the join key from each file.

outputTable: The destination BigQuery table.

Similarly, for aggregations, you would use a template designed for that purpose and configure its specific parameters through the job builder UI.  This approach encapsulates underlying Beam transforms like CoGroupByKey (for joins) or GroupByKey and Combine (for aggregations) within the template, allowing you to focus on the pipeline's logic rather than its code implementation.

To learn more about using the job builder UI, see the official documentation
(opens in a new tab)
.

For details on available templates and how to use them, refer to the Dataflow templates documentation
(opens in a new tab)
.

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

You write the logic for joins and aggregations directly in your Python script. This gives you fine-grained control over the data transformations.

Joins: The Spark DataFrame API supports a wide range of join types, including inner, outer, left_outer, right_outer, full_outer, semi, and anti. You can execute these joins using either DataFrame methods (e.g., df1.join(df2, on="key", how="inner")) or by writing standard SQL queries against temporary views.

Aggregations: Spark SQL provides standard aggregate functions like COUNT, SUM, AVG, MIN, and MAX. For more complex analytical needs, you can use advanced window functions such as ROW_NUMBER, LEAD, LAG, and RANK to perform calculations across a set of rows related to the current row.

This code-centric approach allows for highly customized and optimized transformations directly within your batch pipeline.

For the latest information on join strategies and performance tuning, see the Apache Spark official documentation
(opens in a new tab)
.

To get more familiar with using Spark with Python, refer to the official PySpark Quick Start guide
(opens in a new tab)
.

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

Review

A pipeline reads raw transaction logs that only contain a product_id. To make the data useful for analysis, the pipeline must join this data with a separate "product" database to add the product's name, category, and price.

What is this transformation principle called?

Data aggregation

Data cleansing

Data enrichment

SUBMIT


Incorrect

Data Enrichment is the principle of combining a primary dataset with contextual data from other sources (like joining with a product database) to make it more useful.

Data Aggregation involves summarizing data (e.g., calculating a SUM or COUNT), not adding new contextual columns from another source.

Data Cleansing involves fixing or removing incorrect or malformed data, not adding new information.

TAKE AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Large scale data transformations

Transform data at scale

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

Transcript

Core principles of transformation

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

•

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

What are transformations

Transformations involve a spectrum of operations.

•

Cleansing to correct errors and handle missing data.  

•

Standardization to ensure consistent formats and values.

•

Deduplication to remove redundant records.

•

Aggregation to summarize data.

•

Enrichment to combine data with external sources.

•

Restructuring to reshape data for specific needs.

Click each tab below to learn more about the principles that guide these processes.

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Immutability to ensure data records, once created, are not changed..

All these operations must be performed with effective parallelization to handle large volumes efficiently.

Dataflow transforms

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

ParDo
GroupByKey
Combine
CoGroupByKey

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

Transforms with Serverless for Apache Spark

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

Data Cleansing
Data Enrichment and Joins

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

Decision making with a holistic view

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

Transcript

Using job builder UI and Dataflow templates

You can implement joins and aggregations in Dataflow using the job builder by referencing a pre-built or custom template and defining its parameters. This method allows you to construct complex pipelines without writing explicit code.

The job builder UI in the Google Cloud console provides a form-based UI where you can quickly define your Dataflow job.  To perform transformations, you use a Google-provided template that encapsulates the necessary Apache Beam logic.

For example, to join two datasets from Cloud Storage, you would use a template like Join_two_files_and_write_to_BigQuery. In the YAML file, you would then specify the parameters for this template, such as:

inputFile1 and inputFile2: The Cloud Storage paths to your source files.

joinKey1 and joinKey2: The column headers to use as the join key from each file.

outputTable: The destination BigQuery table.

Similarly, for aggregations, you would use a template designed for that purpose and configure its specific parameters through the job builder UI.  This approach encapsulates underlying Beam transforms like CoGroupByKey (for joins) or GroupByKey and Combine (for aggregations) within the template, allowing you to focus on the pipeline's logic rather than its code implementation.

To learn more about using the job builder UI, see the official documentation
(opens in a new tab)
.

For details on available templates and how to use them, refer to the Dataflow templates documentation
(opens in a new tab)
.

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

You write the logic for joins and aggregations directly in your Python script. This gives you fine-grained control over the data transformations.

Joins: The Spark DataFrame API supports a wide range of join types, including inner, outer, left_outer, right_outer, full_outer, semi, and anti. You can execute these joins using either DataFrame methods (e.g., df1.join(df2, on="key", how="inner")) or by writing standard SQL queries against temporary views.

Aggregations: Spark SQL provides standard aggregate functions like COUNT, SUM, AVG, MIN, and MAX. For more complex analytical needs, you can use advanced window functions such as ROW_NUMBER, LEAD, LAG, and RANK to perform calculations across a set of rows related to the current row.

This code-centric approach allows for highly customized and optimized transformations directly within your batch pipeline.

For the latest information on join strategies and performance tuning, see the Apache Spark official documentation
(opens in a new tab)
.

To get more familiar with using Spark with Python, refer to the official PySpark Quick Start guide
(opens in a new tab)
.

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

Review

A pipeline reads raw transaction logs that only contain a product_id. To make the data useful for analysis, the pipeline must join this data with a separate "product" database to add the product's name, category, and price.

What is this transformation principle called?

Data aggregation

Data cleansing

Data enrichment

SUBMIT


Incorrect

Data Enrichment is the principle of combining a primary dataset with contextual data from other sources (like joining with a product database) to make it more useful.

Data Aggregation involves summarizing data (e.g., calculating a SUM or COUNT), not adding new contextual columns from another source.

Data Cleansing involves fixing or removing incorrect or malformed data, not adding new information.

TAKE AGAIN