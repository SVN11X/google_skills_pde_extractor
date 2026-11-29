# Dataflow and Serverless for Apache Spark

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592796` (kind: `html_bundle`, order: 6)
- Chunks: 47 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796

## [page] Design and build batch data pipelines - Dataflow and Serverless for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `405052c90a6ca427` | Provenance: `extracted_page`

# Design and build batch data pipelines - Dataflow and Serverless for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `b3fc87a40a846d97` | Provenance: `recovered_local_resource`

## Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark

Dataflow

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

Transcript

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

PCollections (Parallel Collections)
PTransforms
Pipeline

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

Distributed processing for batch pipelines

Scalability

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `bdee7817175928f1` | Provenance: `recovered_local_resource`

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

Job builder UI and Dataflow templates

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6a457434d91f533e` | Provenance: `recovered_local_resource`

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

Click each flashcard to learn more.

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

How the pipeline flows

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `fbae067a5c1b98de` | Provenance: `recovered_local_resource`

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

Click the play button to watch the video.

Transcript

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

Apache Spark applications

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

Click each button to expand the 4 items and learn more.

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Key design principles for Serverless for Apache Spark

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ae0d0cdd5a0c5377` | Provenance: `recovered_local_resource`

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

Modularity and reusable pipeline design

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `72b32d2eab53d784` | Provenance: `recovered_local_resource`

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

Design in practice

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

Click each flashcard to learn how pipeline design principles apply.

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f35998979aad1cfb` | Provenance: `recovered_local_resource`

Choose the "right" data processing engine

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

12:18
1x
Transcript

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

Next up: Hands on practice

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `38bcdd52c824625f` | Provenance: `recovered_local_resource`

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Dataflow and Serverless for Apache Spark

Dataflow

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

Transcript

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

PCollections (Parallel Collections)
PTransforms
Pipeline

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

Distributed processing for batch pipelines

Scalability

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6cfdc1b12f03a6a2` | Provenance: `recovered_local_resource`

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `b620e2ccfcbd8ca5` | Provenance: `recovered_local_resource`

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

Job builder UI and Dataflow templates

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

Click each flashcard to learn more.

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `26e34315188719b3` | Provenance: `recovered_local_resource`

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

How the pipeline flows

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

Click the play button to watch the video.

Transcript

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

Apache Spark applications

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ee819b9a09482a35` | Provenance: `recovered_local_resource`

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

Click each button to expand the 4 items and learn more.

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Key design principles for Serverless for Apache Spark

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f5e372875df53caf` | Provenance: `recovered_local_resource`

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

Modularity and reusable pipeline design

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

Click each tab to learn more.

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

Design in practice

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

Click each flashcard to learn how pipeline design principles apply.

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `9b90573d784b6820` | Provenance: `recovered_local_resource`

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

Choose the "right" data processing engine

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

0:00
1x
Transcript

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

## [recovered_html_bundle] html_bundle: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `d9bffb2a579cfdb4` | Provenance: `recovered_local_resource`

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

Next up: Hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `f813b0f6e84b9b7d` | Provenance: `visible_rise_state_not_full_coverage`

# Dataflow and Serverless for Apache Spark

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
Identificador Rise: `DrgIX5PxNQV2QVNlgXxmQIxYcpUOLmcH`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7e5ufc01lr07i1063g4hpc`

Dataflow

## Bloque `cmf7e5ufc01ls07i19le3edt9`

Dataflow is built on Apache Beam, an open-source unified programming model; therefore, having a solid understanding of Beam fundamentals is crucial for effective pipeline design. Watch the following video for a quick overview of Apache Beam basics and primitives.

Click the play button to watch the video.

## Bloque `cmf7e5ufc01lt07i18y9f5hi2`

*(sin texto visible)*

## Bloque `cmg7aiw4h00n907f0cdge2hc4`

Transcript

### Estado visible: Transcript

Transcript

Beam is designed to allow folks the freedom to compose highly expressive batch or streaming pipelines with the language of their choice and to run those pipelines on a number of different runners. Supported languages include Java, Python, Go, and SQL. And you can also choose the runner, which is where the pipeline will actually be executed. For these videos, we'll be using Google Cloud Dataflow as our example runner. The flexibility of Beam goes beyond programming languages. It also covers lots of use cases. You can set up pipelines to deal with everything from simple transportation, which mainly involves ingestion and simple transformations, all the way to creating a continuous intelligence solution.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `58d319ded59acb69` | Provenance: `visible_rise_state_not_full_coverage`

As you can probably see, portability and scale are key parts of Apache Beam. So let's look deeper into how Beam works by going over pipelines and a few key concepts. Pipelines are basically the description of how you'll be working with data. Pipelines are essentially made up of one or more data sources, a collection of transformations, and then one or more places for the data to end up. This pipeline also represents a directed, acyclic graph.

Let's talk about some of the core primitives that make up a pipeline. A PCollection is an immutable, unordered collection of values. And it can contain a bounded or unbounded number of elements. Beam uses PCollection objects as inputs and outputs, operating on them with transforms. A PTransform is an operation in a pipeline. These transforms are basically functions applied to each element of one or more input PCollections. Depending on the runner, multiple workers that cause a cluster may execute the code in parallel. Ultimately, the transform produces one or more output PCollections after the function is applied. Since PTransforms input and output PCollections, you can chain them together to make a pipeline.

And then there's the pipeline itself. The pipeline object helps describe the relationship between PCollections and PTransforms. Since it can support one or more inputs and outputs, you can even chain together pipelines to support whatever kind of business logic you might need.

## Bloque `cmf7e5ufc01lu07i1fkia8smp`

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `c9d868369b78738c` | Provenance: `visible_rise_state_not_full_coverage`

At the heart of every robust Dataflow pipeline lies a deep understanding of its foundational elements. Understanding these core concepts isn't just academic; it's essential for you to build, optimize, or even troubleshoot the complex data processing workflows that will drive critical business insights. From the fundamental representation of your data and the powerful transforms that manipulate it, to the overarching pipeline that orchestrates the entire flow, the following terms are key.

Click each button to expand the 3 items and learn more.

## Bloque `cmf7e5ufc01lv07i1huow3eot`

PCollections (Parallel Collections)
PTransforms
Pipeline

### Estado visible: PCollections (Parallel Collections)

PCollections (Parallel Collections)

These represent distributed datasets that your pipeline operates on. A PCollection is an immutable, distributed collection of elements, basically the initial large dataset before any distribution or processing begins is the "collection."

In batch pipelines, you primarily deal with bounded PCollections, meaning the data has a fixed size and is available in its entirety before processing begins.

Designing involves understanding how your input data will be represented as a PCollection and how intermediate and output data will flow through them.

PTransforms
Pipeline

### Estado visible: PTransforms

PCollections (Parallel Collections)
PTransforms

These are the operations that process or transform data within PCollections. They are the building blocks of your pipeline's logic.

Pipeline design involves selecting and composing the right transforms to achieve your desired data transformations

Pipeline

### Estado visible: Pipeline

PCollections (Parallel Collections)
PTransforms
Pipeline

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3e90c67fca5cc233` | Provenance: `visible_rise_state_not_full_coverage`

This represents the entire workflow, from data ingestion to output.

Designing the pipeline means defining the sequence of transforms that will be applied to your PCollections to achieve the desired end result.

## Bloque `cmf7e5ufc01lw07i10p8sax0v`

Dataflow design principles

Effective Dataflow pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency.

## Bloque `cmf7e5ufc01lx07i180x78nta`

Distributed processing for batch pipelines

Scalability

Distributed processing: Dataflow inherently supports this by distributing tasks across multiple worker nodes. As illustrated in the provided image, a large dataset is broken down into smaller chunks that are then processed in parallel by different workers. Your design should leverage this by ensuring operations can be parallelized effectively.

Optimal batch sizing: Determine the right volume of data to process in a single Dataflow job to balance latency and efficiency.

Data partitioning: For optimal performance, especially with grouping or joining operations, consider how data is partitioned to minimize data shuffling across the network.

## Bloque `cmf7e5ufc01ly07i13tac1i1n`

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Choose efficient file formats (e.g., Avro, Parquet) for input and output, especially when dealing with Cloud Storage, to reduce read/write times and storage costs.

Native connectors: Utilize Dataflow's optimized I/O transforms (e.g., TextIO, BigQueryIO) for high-throughput interaction with Google Cloud services.

Resource tuning: Design your pipeline to allow for appropriate worker machine types and autoscaling settings, ensuring you have enough compute resources without over-provisioning.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3bf1b3ed26f29160` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7e5ufc01lz07i1e9e0b8jt`

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Plan for defining and enforcing data schemas and consider how you will handle changes to input schemas over time without breaking your pipeline.

Error handling and dead letter queues (DLQs): Implement robust mechanisms to catch and route erroneous records to a DLQ (e.g., a Cloud Storage bucket or Pub/Sub topic) so that the main pipeline can continue processing valid data. The image from our discussion also demonstrates fault tolerance; if a "Worker" or a data chunk processing fails, the system (implied Dataflow runtime) can re-assign or retry the failed sub-task, ensuring the overall "Job Done" state is reached.

## Bloque `cmf7e5ufc01m007i1hpz64q02`

Job builder UI and Dataflow templates

## Bloque `cmf7e5ufc01m107i169xecjdx`

Designing for maintainability and reusability involves breaking down complex transformations into smaller, modular components and leveraging Dataflow templates (both pre built and custom) for common, parameterized workflows to promote consistency and simplify deployment across your organization.

The fundamental concepts of pipeline design in Dataflow (PCollections, transforms, etc.) remain constant, regardless of the tool you use to deploy your pipeline. What changes is your level of direct interaction with these concepts and how you implement your pipeline design.

## Bloque `cmf7e5ufc01m207i1d4fr7fbn`

Click each flashcard to learn more.

## Bloque `cmf7e5u5f002z07f8d6bo5sua`

Click to flip

Job builder UI

Click to flip

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `17fc11dec425cb18` | Provenance: `visible_rise_state_not_full_coverage`

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 0

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 1

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7f097edc070b458e` | Provenance: `visible_rise_state_not_full_coverage`

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 2

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 3

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `01a25e90c612448a` | Provenance: `visible_rise_state_not_full_coverage`

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 4

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

### Estado visible: control 5

Click to flip

Job builder UI

Click to flip

The job builder UI simplifies pipeline deployment by letting you configure pre-existing designs via a visual interface and parameters, abstracting the underlying Beam code.

Click to flip

Pre built templates

Click to flip

These are fully developed pipeline designs.

Your role is to supply specific parameters  (e.g., input/output paths) to customize their execution.

Click to flip

Custom templates

Click to flip

For custom templates, you directly design the pipeline by writing Apache Beam code, defining PCollections and applying transforms.

You then package your design into a template for reuse, allowing others to deploy your specific workflow by providing only parameters.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `bc4370d19ad561dd` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf7g1vgv004k07bq0x28b4f3`

How the pipeline flows

## Bloque `cmf7fpe70022k07jgat5cfdgo`

You've learned that transforms are the fundamental building blocks of any pipeline, because this is where the work of data processing and transformation occurs.  In Dataflow, a key focus is on ParDo, the essential transform for applying custom, element-wise processing logic in parallel across your entire dataset.

Watch the following video to understand how to use ParDo to implement your business logic and see how multiple transforms are chained together to create a powerful and efficient batch processing workflow.

## Bloque `cmf7fpe70022l07jg5lwn756b`

Click the play button to watch the video.

## Bloque `cmf7fpe70022m07jgciuehdo6`

*(sin texto visible)*

## Bloque `cmg7at2k8001k07efhllafsh7`

Transcript

### Estado visible: Transcript

Transcript

Here's what the pipeline looks like. The first thing we'll do is read from a text file that contains the entire copy of "King Lear." After that, we'll use transforms to split each line into individual words, count the instances of each word, and output the results. Each PTransform takes a PCollection as input and sends one out as output so we can chain together the transforms.

So first things first. We can check out the input file. This is just a short snippet, but the entire book is included in the text file we'll be using. Of course, there's lots of words in this book. So let's get started counting them.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `707dd83e45796641` | Provenance: `visible_rise_state_not_full_coverage`

In this example, we're using Python. So the first step is to install the Apache Beam files we need. After that, we can run the word count example and specify the input and output files. Since we're not specifying a runner, the default is to use the direct runner, which runs the pipeline right on your machine. If you're just getting started or looking to debug, the direct runner is likely how you'll want to run your pipelines. After all, Beam is designed so you can run the same pipeline code on different runners.

Your local environment might be fine for "King Lear," but what if your batch data job was counting all of the words for an entire library's worth of books? In that case, we can just provide a few more options to the code and use Google Cloud Dataflow as the runner instead. The input file comes from a publicly-accessible Cloud Storage file, while the output will be a Cloud Storage bucket that I created earlier. We're also specifying to use the Dataflow runner and some other details, like which Google Cloud project this runs on. Once we run this command, the job will be created and Dataflow and start processing.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `e4095f07d13118d5` | Provenance: `visible_rise_state_not_full_coverage`

Let's take a closer look at the code. The core part of the code happens here, after the pipeline has been set up with these options that we provided. This first part of the pipeline reads the text from the input file and creates a PCollection of each line from the file. From here, we use read transform from the line's PCollection. The first transform to split the line into separate words, one transform to turn each word into a single kind of one, and another transform to group and sum all of the words and counts. The pipe operator for Beam and Python is short for applying a transformation to a collection. So with this short block of code, we're able to chain the PTransforms together by using the output PCollection of the previous transform as the input. ParDo is a transformation that takes each element from the input PCollection and performs a function on it. In this case, we have a custom regex that simply looks for groups of non-white space characters and splits each line of text into words. The final transform formats the text using a custom function and finally outputs it to the bucket. This is a fairly straightforward pipeline, so these few transforms are all we need.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7ee6fda5e1d73574` | Provenance: `visible_rise_state_not_full_coverage`

While this is running, let's take a look at Dataflow in the Cloud Console. You can see the status of the job in each step of the pipeline. The name for each transform step comes from the code. You can also click on each step to see more details. Over time, the interface will update, and pretty soon, the pipeline will be complete. Beam is designed to run pipelines with parallel processing. So if you're working on a large batch or a streaming data job, the pipeline still looks the same. Thankfully, Google Cloud and Dataflow will handle all the infrastructure details for us. So with just that short bit of code, we've been able to get a count of all the words.

Now, if we take a look at the output file, we can see the count of all the words in "King Lear." However, you might notice that there are two separate counts for the word "king." That's because we didn't take capitalization to account when grouping. The easiest way to fix that would be to add another PTransform. After we split the sentence up into words, we could simply lowercase all the words and then pass that PCollection over to the group and sum transformation.

## Bloque `cmf7fpe35004e07bqbg813s1q`

Dataflow offers an easy and intuitive way to start building pipelines quickly, even if you are not familiar with code.   Now that you've got the fundamentals down, check out this quick video, How to build a data pipleline with Google Cloud
(opens in a new tab)
.  The video will walk you through implementing a simple Dataflow pipeline from within the Google Cloud console, from data sources (in Cloud Storage) to transformation to landing the data in a sink (BigQuery).

## Bloque `5iSq5tY576VswFQYwqc3Y48G_tkZNtCx`

Apache Spark applications

## Bloque `cmdfgvmti00ak07g4gq95bcdk`

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `9b05f26ad3b155f9` | Provenance: `visible_rise_state_not_full_coverage`

Dataproc Serverless is now Google Cloud Serverless for Apache Spark. Until updated, some documents will refer to the previous name.

## Bloque `OgMV02BwN5j3XUmt2YgfGZcmNLT47vya`

Just like with Dataflow, pipeline design with Serverless for Apache Spark is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets using the Apache Spark framework.

It's about making strategic choices to ensure your Spark pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs without managing clusters.

## Bloque `cmd7v0agb000307gfbgwoghql`

Apache Spark concepts

Since Serverless for Apache Spark is a fully managed service, a solid understanding of Spark's fundamental abstractions and architecture is crucial for effective pipeline design.

## Bloque `UGFl4bm5Bgh5HAHYLsyHF2IJFFv8R6RB`

Click each button to expand the 4 items and learn more.

## Bloque `njRcInP7L_Xerr3ep2rbIbBkCoxI1-JP`

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

### Estado visible: Core Abstractions

Core Abstractions

DataFrames
(opens in a new tab)
: Structured data organized into named columns, similar to database tables. DataFrames simplify data manipulation with rich APIs and are highly optimized by Spark for faster job execution.

Datasets
(opens in a new tab)
: An advanced abstraction, primarily for Java and Scala, combining DataFrame's structured benefits with type-safety for enhanced error prevention.

Transformations and Actions
Execution Model
Spark SQL

### Estado visible: Transformations and Actions

Core Abstractions
Transformations and Actions

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `785cf5e1a34b6f7d` | Provenance: `visible_rise_state_not_full_coverage`

Transformations: Operations that create a new Spark abstraction (DataFrame, or Dataset) from an existing one. Transformations are lazy, meaning they are not executed until an action is called. Examples include map, filter, groupBy, union, join, select, where, withColumn.

Actions: Operations that trigger the execution of the transformations and return a result to the driver program or write data to external storage. Examples include count, collect, show, write.

Execution Model
Spark SQL

### Estado visible: Execution Model

Core Abstractions
Transformations and Actions
Execution Model

Driver Program: The process that runs the main() function and creates the SparkContext. It coordinates distributed operations on the cluster.

Executors: Worker processes that run tasks and store data.

Tasks: Individual units of work performed by executors on partitions of data.

Stages: A physical execution plan broken into sets of tasks that can run in parallel. A shuffle operation typically marks the boundary between stages.

Spark SQL

### Estado visible: Spark SQL

Core Abstractions
Transformations and Actions
Execution Model
Spark SQL

Spark SQL
(opens in a new tab)
 is a module for working with structured data using SQL queries, offering high performance and deep integration with Spark DataFrames.

This is crucial for complex data transformations that can be expressed in a SQL-like syntax.

## Bloque `gxYiNEygOjYv4SQmHPudK1zVFUSKKaK3`

Key design principles for Serverless for Apache Spark

Effective Serverless for Apache Spark pipeline design incorporates several best practices to ensure optimal performance, reliability, and cost-efficiency, leveraging Spark's capabilities in a managed environment.

## Bloque `V8EXhsol3ZMN78Kx6AqubCQI3v7uO-YO`

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ce4b64a61fabc6f6` | Provenance: `visible_rise_state_not_full_coverage`

Distributed processing for batch pipelines

Scalability

Distributed processing: Serverless for Apache Spark natively supports this by automatically provisioning and managing Spark clusters.

Data partitioning: Design your data storage (e.g., in Cloud Storage, BigQuery) with partitioning strategies (e.g., by date, region) to enable efficient data pruning, minimize reads, and avoid data skew.

Click to zoom the image.

## Bloque `l2ZuzPuo0FaVrkjvXPVLCX7zjMveD25P`

Efficiently manage data in the pipeline

Efficiency and cost-optimization

I/O optimization: Use columnar/compressed formats (e.g., Parquet, Avro) for input/output to reduce overhead and costs, especially with Cloud Storage.

Optimized connectors: Leverage high-performance, native Spark connectors for Google Cloud services for efficient data movement.

Resource tuning: Configure Spark properties (e.g., executor memory, cores) within job submissions to fine-tune resource utilization.

## Bloque `gs3Iqy4PJaKRZWFBnFQIvT1-UMRKm1AN`

Build in fault tolerance, to continue processing valid data.

Reliability and data quality

Schema enforcement and evolution: Spark DataFrames enforce schemas. Design pipelines to gracefully handle schema changes in input data.

Error handling and dead letter queues (DLQs): Implement robust mechanisms in Spark code to route erroneous records to a DLQ (e.g., Cloud Storage, Pub/Sub) for inspection and reprocessing, ensuring main pipeline continuity.

## Bloque `LuwMgnpi09akM1II4ovbk2ztP4fOayyQ`

Modularity and reusable pipeline design

## Bloque `6IoU35Rbtm5LxlbQ_xlCdQ2JabYJCX3S`

Building robust data pipelines often involves common tasks that can be standardized and reused. This approach enhances consistency, reduces development time, and simplifies ongoing maintenance.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `d0e40aae1d4ec500` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmd7z01yu009o07fnbjlh9r5n`

Click each tab to learn more.

## Bloque `cmd7z01yu009p07fn5zhxfzda`

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

These are pre packaged Spark applications (often a JAR for Scala/Java or a Python file for PySpark) that have defined parameters. Once created, these templates can be shared and run by anyone with the necessary permissions, simply by specifying the parameter values. This is ideal for:

Standardizing workflows: Ensuring all teams use the same validated logic for common tasks.

Simplifying operations: Non-developers can launch complex Spark jobs without needing to understand the underlying code or Spark intricacies.

Accelerating development: Quickly deploy new pipelines by reusing existing, tested templates.

### Estado visible: PARAMETERIZED SPARK APPLICATIONS

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

A powerful way to make your Spark applications reusable is to make them parameterized. This means your Spark job accepts input values (parameters) that define how it should run for a specific use case, rather than having these values hardcoded.

For example, a single sales processing pipeline could take parameters like input_date, output_table_name, or region_filter, allowing it to be used for daily, weekly, or regional sales reports without code changes.

You pass these parameters when you submit the job to Serverless for Apache Spark.

### Estado visible: MODULAR SPARK APPLICATIONS

SERVERLESS FOR APACHE SPARK (DATAPROC) TEMPLATES
PARAMETERIZED SPARK APPLICATIONS
MODULAR SPARK APPLICATIONS

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ea72b729e5aaad1a` | Provenance: `visible_rise_state_not_full_coverage`

Think of breaking down a large Spark application into smaller, self-contained units. Instead of one massive script, you can create separate functions or modules for specific transformations (e.g., data cleansing, aggregation, joining).

This makes your code easier to read, test, and debug. When a part of your logic needs to change, you only modify that specific module, minimizing the risk to the entire pipeline.

## Bloque `cmd7wajqv04cx347eh3mjrt0o`

Design in practice

## Bloque `cmd7wafz904ce347e75n105j0`

Serverless for Apache Spark abstracts away the complexities of cluster management, allowing you to focus purely on your Spark application logic.

## Bloque `DeJFTNuCkww97WVHtQEfacFzVjAOR2A5`

Click each flashcard to learn how pipeline design principles apply.

## Bloque `oN-7huUwZMkwjIoYoFA4dfzkoLbCBkxm`

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 0

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6f8cfd6f3ef5abeb` | Provenance: `visible_rise_state_not_full_coverage`

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 1

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 2

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 3

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `552d39ebce660361` | Provenance: `visible_rise_state_not_full_coverage`

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 4

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

### Estado visible: control 5

Click to flip

Logic focused

Click to flip

Serverless for Apache Spark manages infrastructure, so you focus on writing efficient Spark code for data transformation, rather than cluster management.

Click to flip

Simplified deployment

Click to flip

Jobs are submitted directly, eliminating cluster setup.

Serverless for Apache Spark automatically scales compute resources based on job needs and Spark configurations.

Click to flip

Fine tuning

Click to flip

You define job submission scripts to include your Spark application files and fine-tune performance via Spark configurations.

## Bloque `cmf7eh3ty003307d2d86k35sq`

Choose the "right" data processing engine

## Bloque `cmf7egt5v01nw07i1b24f9xg1`

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `dbec1c2f0caf38fe` | Provenance: `visible_rise_state_not_full_coverage`

Welcome to "The Deep Dive,"  a podcast that unpacks key ideas related to batch data pipelines! In this episode, you'll hear about a crucial decision for anyone in data: choosing the right engine for your batch data.

Click the play button to listen to the audio clip.

## Bloque `cmf7egt5v01ny07i1f4e25wtb`

12:18
1x

## Bloque `cmf7egt5v01nz07i17h6768lj`

Transcript

### Estado visible: Transcript

Transcript

Welcome to the Deep Dive today. We're plunging into a decision many of you may be grappling with, challenges like our friends at Cymbal Superstore are facing. Oh yeah, a common one: choosing the right tool for your batch data pipelines. We're talking about this friendly but still pretty competitive battle between Google Cloud Dataflow and Serverless for Apache Spark. Both serverless, both powerful, but yeah, really different philosophies under the hood. Exactly. So making the best choice really depends on your specific context, doesn't it? Totally. Our mission today is to give you the insights, the key points you need to navigate this choice with hopefully a bit more confidence. Let's do it.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `a3aa90ee6219f1ac` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so let's unpack this a bit. Imagine you're running the data show for a big digital Superstore: mountains of data, right? Transactions, inventory, customer clicks, all that stuff. Yep, standard stuff but massive scale, and you need to process it efficiently, reliably. How do you pick the engine? I kind of think of it like choosing between two, you know, high-performance cars. Okay, I like the analogy. One is Dataflow. That's like the sleek, custom-built EV engineered from scratch for efficiency, handles different roads, batch, and stream, purpose-built. The other, Serverless Spark. That's your powerful, familiar sports car. You know how it drives, but it's got all this cutting-edge self-driving techno. Nimble, fast, but you don't have to manage the engine yourself anymore. Nice. So, familiar power, but automated. I get it.

So, let's kick off with Dataflow, powered by Apache Beam. If you're building something totally new, cloud-native pipelines, this often feels like the architect's choice. Yeah, it has that design-for-the-cloud feel. Its real core strength, I think, is that unified programming model. Handles both batch and streaming data with the same code, more or less, which is a pretty big deal conceptually.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `8acf7e0165bc9038` | Provenance: `visible_rise_state_not_full_coverage`

So for engineers, maybe at Cymbal, you define these portable pipelines, these transformation DAGs, basically a map of your data steps. No loops, just dependencies. Focus on the what – the logic. Yes, exactly. Purely the logic. And Dataflow handles all the, well, the grunt work: dynamic work rebalancing, auto-scaling, spinning up resources, tearing them down. Yeah, the operational overhead is really minimized. That's the promise. Makes it pretty ideal for complex ETL, intricate transformations, especially if you're thinking maybe down the line, "Hey, we need real-time streaming."

That's a key point. And the abstraction you mentioned with Dataflow and Beam, it's deep. You really are just saying what you want done, not how to configure the cluster for it. Precisely. The service figures out the how: scaling, parallelizing work across VMs, and it's designed for exactly-once processing by default, which is huge, right, for data integrity? Massive. Knowing every piece of data gets processed just once. No duplicates, no loss. That's critical for anything financial or even just accurate customer profiles. Super important.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `4dd71ad31c004577` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so that's Dataflow. Now, let's switch gears, Serverless for Apache Spark. Right, the upgraded sports car? Yeah, this is your go-to if your team basically breathes Spark, if you've got that expertise in-house already. Absolutely. Less ramp-up time. It gives you a managed environment for your native Apache Spark apps. All the APIs you know—Spark SQL, DataFrames—they just work. So for a place like Cymbal, if they already have Spark or maybe even Hadoop workloads, it's a smooth migration path to Google Cloud. Lift and shift becomes much more realistic. Yeah, much less friction. And it's obviously a powerhouse for data science, machine learning. Spark's libraries are just so rich there. That's true. Now, it still manages the clusters on demand, serverless-style, but you do get access to the Spark UI for digging deeper, which a lot of Spark devs really appreciate, right? That familiar view into the job's execution. Even without managing the cluster itself, you get the best of both worlds. Kind of the Spark experience, yeah, minus the cluster management headaches. Exactly.

And, you know, connecting this to the bigger picture: Serverless Spark on Google Cloud really came about to solve that specific problem. How do we run Spark batch jobs without messing with clusters, right? Without needing a dedicated platform team just for Spark infra. It scales automatically, charges you only when it's running. For companies with big investments in Spark or Hadoop skills, this is, well, it's a game changer. Makes that lift and shift of existing notebooks, existing jobs, actually feasible. Speeds up cloud adoption for sure.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `3d1b7aa14b0daf42` | Provenance: `visible_rise_state_not_full_coverage`

Okay, so we have these two powerful options. When it comes down to making your choice or helping our hypothetical Cymbal Superstore decide, what are like the core decision points? Good question. It boils down to a few key things, I think. First up, feels like it has to be existing expertise. Does your team already know Spark inside and out? If yes, Serverless Spark is almost a no-brainer, offers that seamless transition. But if you're starting fresh or want that abstraction, then Dataflow might be more appealing. Baggage, maybe.

Second point, data transformation complexity and future ambition, right? How complex are your pipelines? Are you looking at real-time down the road? For those really intricate flows, maybe mixing batch and stream eventually, greenfield projects, Dataflow often feels a cleaner, more robust path. It's designed for that unified future. Yeah, it feels more forward-looking if streaming is definitely on the cards.

And third, kind of related: workload migration versus new builds. Are you just moving existing Spark jobs or building totally new stuff from scratch in the cloud? Big difference in mindset and tooling choice there. Definitely.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7df6cb9110ef9307` | Provenance: `visible_rise_state_not_full_coverage`

This brings up an interesting point, though. Something we hear a lot: How portable is Apache Beam really compared to Spark? The portability question, good one, because, you know, Beam is open source. Theoretically, you can run those pipelines on Spark, on Flink, whatever, right? Different runners. But in practice, what people often find is that the other Beam runners, they might be less mature, maybe less performant than just running Spark natively or Flink natively. The promise of "write once, run anywhere" has some caveats. It often does. Yeah, whereas Spark code itself, because it's so widely adopted, the APIs are consistent.

It often offers a more practical kind of portability across different clouds or environments. People know Spark. That makes sense. And the developer experience, some find Beam a bit different. Yeah, quirky is a word I've heard. Some developers just really prefer Spark's DataFrame API. Find it more intuitive than the Beam model, even though Beam is very powerful. Okay, that's a really significant distinction: conceptual portability via Beam versus maybe more practical, ecosystem-driven portability with Spark. Hmm.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `8f0f206b6c29ed79` | Provenance: `visible_rise_state_not_full_coverage`

But let's talk speed. Raw performance. Always a fun topic, because we saw this experiment, right? Where Serverless Spark absolutely smoked Dataflow on a specific batch task, like three times faster. Yeah, that was an interesting one. 100 gigs of ASCII data. Serverless Spark finished in about what, 12 and a half minutes, and Dataflow took around 36 minutes. Wow. But big caveats here, that was using Dataflow's Python SDK. Performance could be very different with Java or especially with optimized Flex templates. Okay? So, Python SDK might not be Dataflow's fastest gear potentially not for that specific type of job. Plus, that Dataflow job had worker limits imposed in the test. So, you know, while it's an impressive result for Serverless Spark in that specific scenario, it's not like a universal guarantee. Don't just assume Spark is always 3x faster. Exactly. But it does highlight that for certain large-scale batch jobs, Spark's engine can be incredibly efficient. That 3x number, even with caveats, it really makes you think about the underlying optimizations.

But okay, speed is one thing for batch. What about when data doesn't wait, the real-time game? Who wins there? Oh, that's much clearer. Dataflow takes the crown for streaming analytics. No contest, really, designed for it from the start. Absolutely. Built ground up for unified stream and batch, it excels at handling those fluctuating volumes of real-time data, super low latency. And Serverless Spark, it's batch only currently anyway, and it has that 24-hour job duration limit. So, if your future involves real-time data, continuous analytics, maybe ML on streams, Dataflow's the path. End of story, pretty much.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `899be18baa83241e` | Provenance: `visible_rise_state_not_full_coverage`

Yeah. Okay. So you've got these jobs running, batch or stream. How do you keep tabs on them? Monitoring, debugging? That's crucial. Super crucial. And here, Dataflow offers a really robust, very visual monitoring interface right in the Google Cloud console: graphical pipelines, progress tracking. Yep. All that detailed metrics.

Makes it much easier to spot bottlenecks, figure out what's going wrong if something does. And Serverless Spark, how's the monitoring story there? Well, you get logs, of course. Driver logs, executor logs are all in Cloud Logging, but it doesn't currently have that same kind of direct, consolidated monitoring dashboard like Dataflow provides. No single pane of glass. I'm the same way. And getting to the actual Spark UI isn't always as straightforward for some teams who really rely on that visual dashboard for quick troubleshooting. That could be a factor. Might slow down debugging a bit. It certainly can impact operational efficiency for some users. Yeah. Right.

Okay. Last big piece of the puzzle. Yeah. Cost. Always important for businesses like Cymbal. How do they stack up? Good news is both are priced per second with a one-minute minimum, which is great compared to, you know, provisioning servers on-prem for peak and paying for idle time. True. Serverless billing, exactly. Dataflow's pricing depends on vCPU, memory, disk usage, and also those data shuffle operations. Okay. Resource consumption, plus data movement. Serverless Spark uses something called Data Compute Units, DCUs. It's like a blended unit of CPU and memory, plus shuffle storage. So slightly different models.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `7013df24bb1e5f71` | Provenance: `visible_rise_state_not_full_coverage`

Does more abstraction, like in Dataflow, generally mean higher cost? Not necessarily. It can sometimes. But both platforms get huge cost benefits from auto-scaling really effectively. And with Spark, you have the ability to really fine-tune Spark properties yourself. You can tweak the engine more. Yeah. And you can leverage things like preemptible VMs, those spot instances, which can give you like up to an 80% discount. That can drastically cut costs for fault-tolerant batch jobs. Wow, 80%. Okay, so it's not always simple. Sometimes the efficiency gains of the two options can make one surprisingly cheaper than the other, depending on the workload. Right? Need to factor in potential discounts and tuning capabilities too.

Okay, so wrapping this up. Yeah, what does this all mean for you, the listener, in your data engineering context? Yeah, the bottom line isn't really about one being better, it's about the best fit, right? Best fit for your needs, your team's skills, where you want to go in the future. So maybe we can summarize the ideal scenarios. Good idea. Okay, choose Dataflow if you're building brand new cloud-native pipelines, need that unified solution for both batch and streaming now or later, you really want minimal operational management, or your team is ready to embrace Apache Beam's whole Dataflow paradigm. The architect's dream for clean, new builds. Like you said. Exactly.

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `ac70c33791178fa0` | Provenance: `visible_rise_state_not_full_coverage`

Now, choose Serverless for Apache Spark if you're migrating existing Spark or Hadoop workloads, your team has deep Spark expertise you want to leverage directly, your main focus is batch processing, maybe data science, ML where Spark's library is key, or maybe you just prefer that more hands-on feel with Spark, even serverlessly. Wanting access to those properties for tuning. Precisely. It's that seamless path if Spark is already your world, powerful, familiar processing.

So ultimately, both are delivering powerful serverless batch processing. Dataflow, Serverless Spark. The best choice for Cymbal Superstore, or for you, really comes down to looking carefully at your current setup, your team, and what your data really needs. Couldn't agree more. It's about context. Now that you have this deep dive in your toolkit, here's something to chew on. In this constantly changing world of cloud data, how much value do you put on practical, immediate portability across platforms versus aiming for that unified, highly abstracted programming model when you make your next big architectural decision? Something to think about.

## Bloque `cmf7egt5v01o007i19jpb7bct`

Google Cloud data processing engines

The table below, outlines the key distinctions between Dataflow and Serverless for Apache Spark, crucial for making informed architectural decisions for data processing at your organization.

## Bloque `cmf7egt5v01o107i107yseql7`

Feature

Dataflow

Serverless for Apache Spark

Core Abstraction

Unified programming model (Apache Beam SDK) for batch and streaming; defines pipelines as transformation DAGs.

Managed environment for native Apache Spark applications; supports standard Spark APIs.

Primary Use Case

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `44be7eb6b8805c55` | Provenance: `visible_rise_state_not_full_coverage`

Scalable, cloud-native pipelines; ideal for complex ETL, new robust data solutions, and real-time streaming.

Migrating existing Spark/Hadoop workloads; strong for data science/ML workflows relying on Spark's libraries.

Operational Model

Fully serverless and automated; manages all worker resources, auto-scaling, and rebalancing.

Handles on-demand provisioning, management, and scaling of Spark clusters.

Engineer Experience

Works with Apache Beam SDK; focuses on pipeline logic; monitoring via Dataflow UI and Cloud Logging/Monitoring.

Leverages existing Spark expertise; monitoring via Spark History Server UI and Cloud Logging/Monitoring.

Ultimately, your choice will be based on weighing:

## Bloque `cmf7egsr5003d07d85v6n0rzf`

1

Existing team expertise.

2

The volume and complexity of data transformations.

3

Whether the focus is on new cloud-native solutions or migrating existing workloads.

## Bloque `i8niG_wpy6MjoMg0aL40WIBwS_msvzmD`

*(sin texto visible)*

## Bloque `cmfpznncl000s07g62vmi2ret`

Next up: Hands on practice

Coming up next, you'll get hands-on practice applying what you've learned by building a simple Dataflow batch pipeline using the Apache Beam SDK for Python.

This is your chance to gain real-world experience as you implement pipeline filtering and then execute your code both locally and on the managed Dataflow service on Google Cloud.

Imagen visible: `images/7a751cfbc899cd1d.png`
Descripción:

Imagen visible: `images/1724397f75bd566e.jpg`
Descripción: alt=""

Imagen visible: `images/1c713b3140fb83e6.png`
Descripción:

Imagen visible: `images/065b17dc5513f969.png`
Descripción:

Imagen visible: `images/0c985b25d49155f2.jpg`
Descripción: alt=""

Imagen visible: `images/6c75d3c541909d58.png`
Descripción:

## [rise_deep_observation] Observación: 592796
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592796
ID: `6228e78cf39a3182` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

