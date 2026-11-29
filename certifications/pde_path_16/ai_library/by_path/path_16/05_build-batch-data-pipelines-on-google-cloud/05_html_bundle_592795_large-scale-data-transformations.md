# Large scale data transformations

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592795` (kind: `html_bundle`, order: 5)
- Chunks: 31 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795

## [page] Design and build batch data pipelines - Large scale data transformations | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `5aec246bdc74afa7` | Provenance: `extracted_page`

# Design and build batch data pipelines - Large scale data transformations | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `ebbd66996658f532` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `e777064a5eb45e09` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `87ec9a79e1479a5c` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `09b26fcaed47a9a4` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `4a90dea3701380ea` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `dd54c7f7e870ad49` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `f07a85eea72b2774` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `105de838c22d12a5` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `40bd958a96e0f3d1` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `42a8fc485d3a0780` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `201e4fc647905ffd` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `75be2b3b1ccc243c` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `b57f35baf3acfb03` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0563cecfb0e919c9` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0b24c4dee4b79d24` | Provenance: `visible_rise_state_not_full_coverage`

# Large scale data transformations

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
Identificador Rise: `jV7297KKC-qEouXDUBYxyS-sKk-P1INq`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cme6ddxf000q107pfeg8v63u5`

Transform data at scale

## Bloque `cme6ddxf000q207pf9nfzfap2`

In the previous lessons, you focused on designing scalable batch data pipelines. Now, you'll shift your attention to the critical process of transforming data at scale.

Click the play button to watch the video.

## Bloque `cmhp0umr305cl07i46pab7x7d`

*(sin texto visible)*

## Bloque `cme6ddx4g002f079iggfmbzhs`

Transcript

### Estado visible: Transcript

Transcript

For Cymbal Superstore, raw billing transactions require meticulous cleaning, standardization, and aggregation. In addition, it needs to join a range of different datasets to derive meaningful business insights.

In this lesson, you'll explore:

the core principles of transformation,

how to handle complex joins and aggregations,

and best practices for interacting with various data sources and sinks.

By the end of this lesson, you'll be able to apply these principles and implement transformations in your pipelines.

## Bloque `cme6de6fc002l079y9tsza67g`

Core principles of transformation

## Bloque `cmd8mlt40004s08e0hiumclvh`

Raw data is rarely ready for direct analysis. If not rigorously transformed, it can lead to erroneous reports and poor business decisions.

## Bloque `cmd8mq00t042v07fn89cscnmk`

•

Transforming data into a clean, consistent, and enriched format is paramount to unlocking its true business value, enabling accurate reporting, deeper analytical insights, and reliable downstream operations.

•

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `31c0644bb236abb6` | Provenance: `visible_rise_state_not_full_coverage`

This step is where raw information truly becomes actionable intelligence, preparing it for consumption by data analysts, machine learning models, or other applications.

## Bloque `RL082yiu63XmLVmwMYf_ZIZx_y5dmkRU`

In previous lessons, you covered key transformation principles for large-scale data, including immutability, idempotency, schema enforcement, data cleansing, enrichment, aggregation, and effective parallelization. However, the next step is about how to implement this principle using your preferred data processing engine, Dataflow or Serverless for Apache Spark.

## Bloque `cmd8mpw7d00cj07ce4mi9aj80`

What are transformations

Transformations involve a spectrum of operations.

## Bloque `cmd8n49vu059k347evdnfpyvq`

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

## Bloque `cmd8n34ok0583347e65wzme79`

Click each tab below to learn more about the principles that guide these processes.

## Bloque `cme6dh20w00ob07l1c7br14u9`

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Immutability to ensure data records, once created, are not changed..

### Estado visible: IDEMPOTENCY

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Idempotency means repeated execution of a transformation yields the same result.

### Estado visible: SCHEMA ENFORCEMENT

IMMUTABILITY
IDEMPOTENCY
SCHEMA ENFORCEMENT

Schema enforcement to ensure data conforms to a predefined structure.

## Bloque `cmd8mxpoz055p347exv339t11`

All these operations must be performed with effective parallelization to handle large volumes efficiently.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `faf94e2ea45c17d9` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `DSASADeuBDdUkr15BotbXS8YpNYjVyoL`

Dataflow transforms

## Bloque `kpYLPAENPoBQhxp3ZOOAMnzf7U7cz7X7`

In Dataflow, PCollections and Transforms are used to implement these principles. Key transforms are listed below.

Click each button to expand the 4 items and learn more.

## Bloque `4pVzSc38tvvpzppyb9kVO4dgWEj4KV_d`

ParDo
GroupByKey
Combine
CoGroupByKey

### Estado visible: ParDo

ParDo

A general-purpose parallel processing transform that applies a user-defined function (UDF) to each element in a PCollection, producing zero, one, or more output elements. Ideal for data cleansing (e.g., filtering invalid records, parsing complex fields, type conversion) or enrichment (e.g., adding calculated fields or looking up values from a side input).

GroupByKey
Combine
CoGroupByKey

### Estado visible: GroupByKey

ParDo
GroupByKey

Groups elements in a key-value PCollection by their key. Essential for preparing data for aggregation by bringing all related records together on a single worker or set of workers.

Combine
CoGroupByKey

### Estado visible: Combine

ParDo
GroupByKey
Combine

Aggregates values within PCollections. Used after GroupByKey (as Combine.PerKey) to compute sums, averages, counts, or other custom aggregations for each group, or globally (as Combine.Globally) across an entire PCollection.

CoGroupByKey

### Estado visible: CoGroupByKey

ParDo
GroupByKey
Combine
CoGroupByKey

Performs a multi-input join, grouping elements from two or more key-value PCollections by their common keys. This transform is crucial for complex data integration scenarios where you need to combine related data from multiple disparate sources.

## Bloque `cmd8mwuuv053r347e284ptysl`

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `e6cf56660bbc7f1e` | Provenance: `visible_rise_state_not_full_coverage`

In Dataflow, via Job Builder UI
(opens in a new tab)
 and Templates
(opens in a new tab)
, you'll implement transformations by configuring parameters in the Job Builder UI or by selecting and customizing pre-built Dataflow templates
(opens in a new tab)
. These templates encapsulate underlying Beam Transforms (like ParDo for cleansing and enrichment, GroupByKey and Combine for aggregations, CoGroupByKey for joins).

You define input/output paths, specify filtering rules, or map data fields directly within the UI, leveraging the optimized logic already built into the templates. For highly custom transformations, you would create your own Beam pipeline code and deploy it as a custom Dataflow template.

## Bloque `3fkZn-K_4ClQ--FDKfE-hVF9ssRkXv2E`

Understanding PCollections and Transforms provides you with the mental model of how Dataflow processes data, regardless of whether you're building a pipeline from scratch in code, configuring a pre-built one through the Job Builder UI, or deploying a template. This knowledge is crucial for:

Troubleshooting: If a template job fails, knowing what ParDo or GroupByKey does can help you interpret error messages and understand where the data processing logic might be breaking.

Customization: If a template doesn't quite fit your needs, understanding Beam concepts helps you identify where a custom transform might be needed or how to build a more specific custom template.

Optimization: Recognizing operations that involve heavy shuffling (often GroupByKey or CoGroupByKey) helps you anticipate performance bottlenecks and apply best practices for optimization, even if the template handles the low-level details.

## Bloque `mI8jovR5-I_z4lzXZdOh1GapJw6_8MEd`

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `4f5b17673108450b` | Provenance: `visible_rise_state_not_full_coverage`

For a complete list of transformations for Apache Beam workloads, refer to the official documentation, Apache Beam Programming Guide (transforms)
(opens in a new tab)
.

## Bloque `YAT2hT-3WRfvmEsN_ZLlnf33pFupG8aN`

Transforms with Serverless for Apache Spark

## Bloque `RD51N9xCJkmWtitZtFUsU08bvzr3GVxE`

In Serverless for Apache Spark (PySpark), Spark's DataFrame API and Spark SQL are the foundations that run transformations. Key transforms are listed within each category below.

Click each button to expand the 2 items and learn more.

## Bloque `qnjWOfVdPmj3DYpAoPIzYAOc17gWLmYJ`

Data Cleansing
Data Enrichment and Joins

### Estado visible: Data Cleansing

Data Cleansing

filter - to remove rows not meeting criteria

dropDuplicates - to eliminate duplicate rows

withColumn - to add or modify columns, often for type casting or derived fields

na.fill - to handle missing values

Data Enrichment and Joins

### Estado visible: Data Enrichment and Joins

Data Cleansing
Data Enrichment and Joins

Data enrichment is often done via join operations between DataFrames, and aggregations use groupBy combined with aggregate functions (sum, avg, count, etc.).

## Bloque `KqVbZ9yWgfSj4KsEpvgcwTdhEsPvfVN4`

You'll leverage reusable Spark applications (often packaged as JARs for Scala/Java or PySpark files for Python) and Serverless for Apache Spark templates (see Dataproc templates
(opens in a new tab)
). These applications implement transformations using Spark's DataFrame API and Spark SQL for tasks like filtering, joining, aggregating, and schema handling.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `30403841ebf7be79` | Provenance: `visible_rise_state_not_full_coverage`

Instead of writing the transformation logic directly for each job, you design parameterized Spark applications that can be submitted as templates, allowing you to specify input/output, transformation rules, or aggregation keys at runtime. This promotes reusability and operational efficiency.

For a complete list of transformations for Apache Spark workloads, refer to the official documentation, Common transformations supported by Spark
(opens in a new tab)
.

## Bloque `cmf7et0jp003n07bq0c0w0kxu`

Decision making with a holistic view

## Bloque `cmf7esrdu01xs07jgc2mohej7`

A single dataset rarely provides a complete picture. Combining data from disparate sources—such as transactional data with customer or product information—is essential for truly understanding business performance or user behavior. Without these joins and aggregations, business decisions are hindered by isolated data points.

Click each flashcard to learn more.

## Bloque `cmf7esrdu01xu07jg96abfi39`

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 0

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `d2f89bb4e123c3d3` | Provenance: `visible_rise_state_not_full_coverage`

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 1

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 2

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

### Estado visible: control 3

Click to flip

Joins

Click to flip

Joins combine rows from two or more datasets based on related columns, linking associated information.

Click to flip

Aggregations

Click to flip

Aggregations group rows and perform calculations (e.g., sum, average, count) to create summary statistics, reducing large datasets to meaningful metrics.

Common use cases include creating comprehensive customer views, sales performance analysis, and financial reconciliation.

## Bloque `cmf7esrdu01xv07jg6qtzao4r`

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `cfdef8ce93c9d183` | Provenance: `visible_rise_state_not_full_coverage`

Common use cases

Below are some practical use cases where joins and aggregations play a pivotal role in large-scale data transformations.

Click each button to expand the 5 items and learn more.

## Bloque `cmf7esrdu01xx07jg4bcs993v`

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Unified Entity Profiles

Unified Entity Profiles

Think about pulling together customer data from sales, website activity, and support interactions. Joins help you build a comprehensive profile (a "360-degree view") of that customer, product, or supplier.

This enables deeper analytics, segmentation, and personalized initiatives, all updated through batch processes.

Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Performance and Trend Analysis

Unified Entity Profiles
Performance and Trend Analysis

To understand how your business is doing, you'd aggregate operational metrics like sales volumes or service requests by dimensions such as product categories, regions, or time periods.

Then, you'd join this with other data, like cost information or market trends, to generate periodic performance reports, identify long-term trends, and calculate profitability.

Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Resource and Supply Chain Optimization

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `cb074c9cfa14d29c` | Provenance: `visible_rise_state_not_full_coverage`

Imagine bringing together current inventory levels, historical demand patterns, and supplier data.

Joins and aggregations help you forecast future needs, optimize inventory management, and boost overall supply chain efficiency through powerful batch-driven analytical models.

Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

### Estado visible: Financial Consolidation and Reconciliation

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation

For accurate month-end closing and auditing, you'll need to combine diverse financial records from various payment systems, point-of-sale terminals, and general ledgers.

Batch processing, with its robust join capabilities, is perfect for this kind of comprehensive financial consolidation.

Historical Pattern and Anomaly Detection

### Estado visible: Historical Pattern and Anomaly Detection

Unified Entity Profiles
Performance and Trend Analysis
Resource and Supply Chain Optimization
Financial Consolidation and Reconciliation
Historical Pattern and Anomaly Detection

By joining historical transactional data with known fraud patterns or external intelligence, you can identify anomalies or potential fraud within your batch analysis.

This provides valuable insights for your investigative teams to follow up on.

## Bloque `cmf7esrdu01xy07jgh5oycbfc`

Dataflow

For joins in Dataflow, you would typically use CoGroupByKey to perform a "cogroup" operation across multiple PCollections, grouping elements by a common key

## Bloque `cmf7esrdu01xz07jgcauj51j2`

Illustration of how CoGroupByKey aggregates values from multiple PCollections based on a common key, processed by a worker to produce a unified output.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `c18fe862a65a311a` | Provenance: `visible_rise_state_not_full_coverage`

This is a fundamental pattern for expressing joins in a distributed context.

Click to zoom the image.

## Bloque `cmf7esrdu01y007jg4cip5rji`

The video below provides a practical quickstart for building a batch data pipeline using Dataflow. You'll learn the essential steps of writing a simple data processing script with the Apache Beam SDK in Python and then executing it as a job on the managed Dataflow service.

Click the play button and check out this short video on Dataflow.

## Bloque `cmf7esrdu01y107jg9iv42cjd`

*(sin texto visible)*

## Bloque `cmg7az5kt00n607cygym5c5zg`

Transcript

### Estado visible: Transcript

Transcript

Apache Beam is built to handle large amounts of data, but what happens when you need to group data together or even work with multiple data sets? Let's go over a few different ways that you can join data in Beam.

To get things started, let's look at a simple example: grouping data on a specific key. We'll use some data from an e-commerce website that shows which items a user viewed. Each row in this PCollection represents a user viewing a specific item from the store. The first column shows the ID of the user, and the second column shows a unique ID of the item that they viewed.

If you're just looking for a count of items, you don't need to do anything fancy. Using Beam's count aggregation does exactly what it sounds like and counts the number of elements. Of course, you'll probably also want to look at each user independently, so you can count per key to get the number of items each user looked at.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `0898bfec15133ad3` | Provenance: `visible_rise_state_not_full_coverage`

While that's fine for getting the number of elements, you might also want the actual elements themselves. That could give you an idea for what types of item each user was most interested in, so you could give personalized recommendations. For that, you'll want to use GroupByKey. GroupByKey is a Beam transform that will take a PCollection and group all of the values for each key. With the key of user ID, GroupByKey gives us a list of all the items that each user viewed. So now we can use this information to do further processing in Beam or another system to generate recommendations. After all, it's pretty easy to see that user 1 is into cameras.

Grouping by key inside of a single PCollection is simple enough, but what happens when you join that collection with even more data?

Let's take a look at another set of example data. Now we're looking at a PCollection of users and the physical stores they've bought things from. Just like before, we have our user ID as the first column and the store ID as the second column. However, the store ID doesn't give us much information to work off of, does it? That's because the store information is stored somewhere else. This pattern is sometimes called relational data, where the ID is used as a reference to another collection or table where the other data is stored. Here, we're storing some additional information for the store, like the ID number for the point of sale system and the address of the store.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `b2c3ea31dd976ded` | Provenance: `visible_rise_state_not_full_coverage`

In order to get the data joined together efficiently, you can consider how much data you're looking to join with your primary data. We know that we'll have lots of items in the first collection, which grows each time a purchase happens. But our store information won't change nearly as often. In fact, the store data can probably fit into memory, which means Beam can efficiently hold onto our stored data as a side input. This is similar to a broadcast join in other systems. Remember that Beam is designed to handle distributed and large data processing, so using a side input keeps the data in memory on the workers and avoids needing to do a shuffle operation on the data. Joining our user order data with our store side input gives us the user ID combined with the store information we need. Now we can hand this off for further processing.

But what would we do if we wanted to join with the order information as well? If our orders data set is too large and won't fit into memory, a side input won't work. For that, we'll need to join larger sets of data.

There are actually a few different ways Beam allows for making joins, but we recommend using schemas whenever possible. Schemas provide a type system for Beam records that are independent of any specific programming language type. In our example data, we can use the order ID as our key. In Java, our schema for the purchase data might look like this, where we have different fields for our collections, including the user's ID and the order ID. We can combine that with a schema for orders, which will also include the order ID as well as the products they purchased. Joining these together using order ID as the key will return rows that contain all the information from each collection, which is perfect for further processing.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `69071f0ae3044131` | Provenance: `visible_rise_state_not_full_coverage`

We'll have a link in the description for more information about schemas and how to use them. If you're not able to use schemas, you can use CoGroupByKey. The data is aggregated by shared keys across multiple collections. However, the syntax can be more verbose, especially when you're working with complex data structures, so it's definitely recommended to try and use schemas when possible.

So far, we've been looking at examples for joining together bounded sets of data for batch processing. But you can still join batch and streaming data together using most of the same logic. If you're working with streaming data, like our previous physical store example, and you need to join with a small set of data, like the store locations, you can still use side inputs. You can use a global window for your side input and join it with your windowed streaming data. The side input's global window will be projected onto the streaming data windows.

Even if the side input sometimes changes, like when a new store is added, there's a pattern for dealing with a slowly updating side input. I'll put a link that has some more details in the description, but it's essentially just an additional step to update the side input. Since the data is stored in memory, it's most efficient to only update this when you need to, which will depend on what type of data you're storing. If you're joining your streaming data with something larger than a side input and it updates regularly, then you're looking at joining two sets of streaming data. In that case, you'll need to consider how your data is being windowed.

## Bloque `cmf7esrdu01y207jgeia0a7q0`

Using job builder UI and Dataflow templates

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `bb4f5aadd5ed87d0` | Provenance: `visible_rise_state_not_full_coverage`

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

## Bloque `cmf7esrdu01y307jg3a9q33qz`

Implementing transformations with PySpark

You can implement complex joins and aggregations in a Serverless for Apache Spark job by writing a PySpark application that leverages Spark's powerful DataFrame API and Spark SQL.

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `27d25a29a22c7e1e` | Provenance: `visible_rise_state_not_full_coverage`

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

## Bloque `cmf7esr3d003r07d88w7y64fa`

Reusable Spark applications and templates

Your reusable Spark application, submitted as a template, will contain the logic for joins and aggregations using Spark's DataFrame API and Spark SQL.

This allows you to leverage a rich set of join types (e.g., inner, outer, left_outer) and powerful aggregation functions (e.g., sum, avg, count, window functions).

Parameters can be passed at job submission time to specify join conditions, aggregation columns, or filtering criteria, making the Spark application highly flexible and reusable for various analytical needs.

## Bloque `TKBDZn3EVfif37Xmon9CPNA_QhhPsAfX`

## [rise_deep_observation] Observación: 592795
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592795
ID: `513ad9c362c59f21` | Provenance: `visible_rise_state_not_full_coverage`

*(sin texto visible)*

## Bloque `cmfpxqe0h002a07d6e61k3scn`

Review

## Bloque `cmfpxu7og011f07ii3wg72lsj`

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

Imagen visible: `images/aee89cbce4ab4c6b.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

