# Design batch pipelines

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `html_bundle_592794` (kind: `html_bundle`, order: 4)
- Chunks: 21 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794

## [page] Design and build batch data pipelines - Design batch pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c3d85d7579d184ff` | Provenance: `extracted_page`

# Design and build batch data pipelines - Design batch pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `ee767e33cdedcc6d` | Provenance: `recovered_local_resource`

## Design batch pipelines

Design batch pipelines

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

Click the play button below to an overview of module 2.

Transcript

Pipelines solve business challenges

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

What is pipeline design

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `0e5d62ab6fc51db9` | Provenance: `recovered_local_resource`

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

Distributed processing for scale

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

When failures happen

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `5a1da107e849e1f2` | Provenance: `recovered_local_resource`

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

Resolution in this scenario typically involves:

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

Distributed processing on Google Cloud

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `f2a65d759e1d70bb` | Provenance: `recovered_local_resource`

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

Design for high throughput

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

Click each button to expand the 4 items and learn more.

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

•

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `59c41460367658ce` | Provenance: `recovered_local_resource`

Transcript

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

Review

To optimize a large-scale batch pipeline, you must address common bottlenecks.

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
Effective data partitioning
Selectable item
I/O optimization
Selectable item
SUBMIT

Correct

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `81cd7ac0aee4b4ca` | Provenance: `recovered_local_resource`

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-BATCHD-I/3.0.0/T-BATCHD-I/index.html

SKIP TO LESSON
Design batch pipelines

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `7f00120871f60823` | Provenance: `recovered_local_resource`

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

Click the play button below to an overview of module 2.

Transcript

Pipelines solve business challenges

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

What is pipeline design

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

Distributed processing for scale

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `f89b1b9dedfe3b00` | Provenance: `recovered_local_resource`

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

When failures happen

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

Resolution in this scenario typically involves:

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

Distributed processing on Google Cloud

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c4b1eca7456208a3` | Provenance: `recovered_local_resource`

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

Design for high throughput

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

Click each button to expand the 4 items and learn more.

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

•

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `0ef3a68cde025fd5` | Provenance: `recovered_local_resource`

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

Transcript

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

Review

To optimize a large-scale batch pipeline, you must address common bottlenecks.

## [recovered_html_bundle] html_bundle: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `559ee7a29b0460b7` | Provenance: `recovered_local_resource`

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
I/O optimization
Selectable item
Effective data partitioning
Selectable item
SUBMIT

Correct

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `1e6e86c04b9efb14` | Provenance: `visible_rise_state_not_full_coverage`

# Design batch pipelines

Lección de origen: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
Identificador Rise: `hsZRtDgGB_z5JchFCHSvcfcc_0PVTih1`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7e0anc01mg07hn754ubyr3`

Design and build batch data pipelines

In module 1, you built a strong foundation in batch data pipelines, understanding their role and common challenges. In module 2, you'll focus on the architectural and design principles required to effectively build a pipeline, and you'll explore how Cymbal Superstore can transform raw billing transactions into actionable insights.

Before any code is written or data is moved, a solid architectural design is paramount. This is especially true for batch data pipelines, because the challenge is no longer just processing data, but doing so at a massive scale, handling complex transformations, and ensuring both high performance and cost-efficiency.

By the end of this module, you will have a clear framework for how to approach the design of a large-scale batch data pipeline on Google Cloud, enabling you to make informed architectural decisions from the start of a project.

## Bloque `cmf7e0anc01mh07hne9usbtm5`

For Cymbal Superstore, its success depends on its ability to ingest and transform immense volumes of daily billing transactions to ensure accurate financial reporting and timely invoicing. The task is to create a solution to handle this high throughput and is sophisticated enough to perform complex logic across varied datasets.

## Bloque `cmf7e0anc01mi07hng3pbanuv`

Click the play button below to an overview of module 2.

## Bloque `cmhp0otx603lz08erfneo9fsn`

*(sin texto visible)*

## Bloque `cmf7e0anc01mk07hnhn0d4dh9`

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `da44da70b7092453` | Provenance: `visible_rise_state_not_full_coverage`

Transcript

### Estado visible: Transcript

Transcript

Welcome to Design and Build Batch Data Pipelines, module 2 of the Build Batch Data Pipelines course. This module is divided into three key lessons.

In lesson one, batch data pipeline design, you'll explore core design strategies for scalable batch data pipelines and batch jobs for high throughput and cost efficiency.

Then, in lesson two, large-scale data transformation, you'll focus on the principles of large-scale data transformations, use cases for complex joins and aggregations, and best practices for handling data sources and sinks.

And finally, in lesson three, you'll optimize the batch pipeline by implementing techniques for analyzing and improving pipeline performance, identifying bottlenecks, and creating strategies for high throughput.

## Bloque `cme2xe3yr091z07d669re1zke`

Pipelines solve business challenges

## Bloque `cme2xe3yr091y07d60uly6t0b`

Cymbal Superstore's massive transaction data often overwhelms single servers, leading to delays and failures, especially during peak seasons like holidays.

Distributed processing is essential for ensuring scalable, timely financial reporting and processing large datasets, like customer loyalty data or supply chain logistics.

## Bloque `cmf7e1js803cd347hcj2ex8bs`

What is pipeline design

## Bloque `cme2xe3yr092007d61jp0ej35`

Pipeline design is the comprehensive process of conceptualizing, structuring, and implementing data processing workflows to efficiently move, transform, and analyze bounded datasets.

Bounded datasets refer to data that has a fixed size and is available in its entirety before processing begins. The dataset is then processed as a batch.

Unbounded datasets represent continuous streams of data, so data is processed in real-time.

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `23ceffc37a76e929` | Provenance: `visible_rise_state_not_full_coverage`

Pipeline design is about making strategic choices to ensure your data pipelines are scalable, reliable, cost-effective, and meet your business's analytical needs.

## Bloque `cme2xe3yr092107d6gq5o3yce`

Distributed processing for scale

## Bloque `cme2xe3yr092207d6ezu0hoh1`

Distributed processing is fundamental because it breaks down large tasks into smaller, independent sub-tasks that can run concurrently across multiple computing nodes, rather than being confined to a single machine.

The image below illustrates how distributed processing enhances batch pipelines:

Start with a larger task or dataset, which contains the raw data.

This is broken into smaller subtasks or data chunks.

These subtasks are then processed in parallel by multiple compute resources that act as workers to transform the data.

This parallel execution significantly boosts throughput.

The diagram also shows fault tolerance, where if a worker or data chunk fails, the subtask can be reassigned or retried (indicated by arrows returning to workers after a 'failed' step), ensuring the entire job is done despite individual component failures.

Click on each number in the image below, for detailed information of the following six components:

Larger tasks

Subtasks

Worker nodes

Job completion

Subtask failures

Worker level failures

## Bloque `cme2xe3yr092307d6fjgpcwjb`

*(sin texto visible)*

## Bloque `cme2xe3yr092407d6ebcq3fbq`

When failures happen

When a failure occurs between the larger task and a subtask (meaning the subtask itself, or the data for it, is faulty before being processed), it cannot be 'reassigned to a different worker' because the problem lies with the definition or integrity of that specific subtask itself, not with a worker failing to process it.

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `c5ab55043594eaaa` | Provenance: `visible_rise_state_not_full_coverage`

Resolution in this scenario typically involves:

## Bloque `cme2xe3yr092507d6b5hhg98c`

•

Error Reporting/Logging: The system would likely log the failure, indicating that a particular subtask (or range of data designated for a subtask) is problematic.

•

Skipping (if permissible): In some cases, if the integrity of the overall job isn't critically dependent on that specific subtask's completion, the system might be configured to skip it and continue with other subtasks. This is less common in critical data pipelines.

•

Human Intervention/Data Curation: More often, this type of failure requires human intervention.

## Bloque `cme2xe3r500a007c9dl3x99g1`

Distributed processing on Google Cloud

Dataflow (with Apache Beam) and Serverless for Apache Spark leverage distributed processing automatically. These services manage compute resources, orchestration, and scaling behind the scenes, allowing data engineers to focus on defining the data transformation logic without worrying about infrastructure management.

For Cymbal Superstore, this means engineers can quickly set up pipelines to process daily sales transactions efficiently without needing to manage server clusters.

For a high level overview of Dataflow and its capabilities, check out this short video on Dataflow
(opens in a new tab)
.

To learn more about Google Cloud Serverless for Apache Spark and its built in features, optimizations for AI/ML workloads,  check out this blog post, "Google Cloud Serverless for Apache Spark: high-performance, unified with BigQuery
(opens in a new tab)
."

## Bloque `cme6d7jct0004079b5hb74apu`

Design for high throughput

## Bloque `cmcxqixj7000207f94iv52bf3`

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `88e225d2b70bdf7c` | Provenance: `visible_rise_state_not_full_coverage`

Efficient processing of high-volume transactions is crucial. In the case of our fictional company, Cymbal Superstore, slow pipelines delay critical reports and impact invoicing.

High-throughput design ensures fast, cost-effective data ingestion, transformation, and delivery, directly supporting Cymbal Superstore's need for timely business intelligence.

High-throughput design aims to minimize processing time while maximizing resource utilization and reducing operational costs. To do this, as a data engineer, you will use a variety of strategies for optimizing batch jobs for high throughput and cost-efficiency.

## Bloque `cmcxqq4l8002h07gp1y6o257i`

Click each button to expand the 4 items and learn more.

## Bloque `cmcxqq4l8002i07gp5h3rgf68`

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

### Estado visible: Optimal Batch Sizing

Optimal Batch Sizing

Determining the right volume of data to process in a single operation to balance latency and efficiency.

Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

### Estado visible: Effective Data Partitioning

Optimal Batch Sizing
Effective Data Partitioning

Dividing large datasets into smaller independent chunks (also called sharding) based on a key (e.g., date, region) to enable parallel processing and minimize data shuffling.

Data shuffling refers to the process of redistributing data across the nodes or workers in a distributed processing system, and it is a computationally expensive and potentially slow operation.

I/O Optimization
Efficient Resource Utilization

### Estado visible: I/O Optimization

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `2148ba6a65110cf8` | Provenance: `visible_rise_state_not_full_coverage`

Using efficient file formats and techniques that minimize redundant reads and writes, often leveraging columnar storage and compression.

Efficient Resource Utilization

### Estado visible: Efficient Resource Utilization

Optimal Batch Sizing
Effective Data Partitioning
I/O Optimization
Efficient Resource Utilization

Maximizing the use of compute resources through effective parallelism, memory management, and workload balancing.

## Bloque `cme2xeskk01od347fz8s6mxry`

Dataflow and Serverless for Apache Spark

Dataflow and Serverless for Apache Spark inherently support high-throughput pipelines.

## Bloque `cmcydb9yg03x007l9eo7xc5vb`

•

Dataflow achieves this through its managed services and dynamic work rebalancing, which automatically adapts to data volume.

•

Serverless for Apache Spark provides optimized connectors for BigQuery and Cloud Storage, facilitating rapid data movement.

## Bloque `cmcydbhw20099347dgfdqxz68`

Both services abstract infrastructure complexities, allowing Cymbal Superstore to scale its data ingestion capabilities to handle millions of transactions daily without manual server provisioning.

In the video below, you'll consider how the strategies for high throughput can be applied to Cymbal Superstore.

Click the play button to watch the video.

## Bloque `cmhp0rpp103nr08erdpd80zpt`

*(sin texto visible)*

## Bloque `cme1haioo009607ko56xy9w7c`

Transcript

### Estado visible: Transcript

Transcript

Think back to Cymbal Superstore and its challenges.

It generates a massive new data set daily.

Its data comes from a broad range of sources and is in a variety of formats,

It needs timely and accurate reports for Cymbal Superstore's daily transaction data.

Optimal Batch Sizing

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `9eae02266751bbb7` | Provenance: `visible_rise_state_not_full_coverage`

Optimal batch sizing means determining how many transactions are processed at once by a worker node.

Too small a batch size can lead to excessive overhead, like frequent setup and teardown costs for each batch.

Too large a batch size can overwhelm a worker's memory, lead to longer processing times for individual batches, and increase the risk of failure for that batch if an error occurs.

Setting the right batch size for Cymbal's data ensures efficient use of cloud resources, minimizes processing costs, and delivers processed data when needed.

Partitioning

Partitioning is about how a large data set is divided into smaller, non-overlapping, manageable batches, called partitions, based on a specific key, for example, customer ID, transaction date, or geographical region.

Each record typically belongs to exactly one partition.

This allows different parts of the data to be processed in parallel across multiple distributed worker nodes.

If Cymbal Superstore's data is not effectively partitioned, like when the data is not evenly distributed across keys, it creates data skew.

In a distributed environment, this means one worker node would be overloaded with a disproportionate amount of data while others sit idle, creating a severe bottleneck.

This slows down the entire distributed pipeline and increases latency and costs due to inefficient resource utilization.

I/O Optimization

I/O optimization for Cymbal Superstore focuses on efficiently making data reads and writes to and from distributed storage.

File formats that are optimized for distributed systems, like Parquet, have two important features.

Columnar storage allows distributed processing engines to quickly read only the necessary columns.

Compression reduces storage costs and network transfer times.

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `ef8ee7e6a33656f2` | Provenance: `visible_rise_state_not_full_coverage`

Efficient Resource Utilization

Efficient resource utilization is achieved by maximizing the use of compute resources across all worker nodes through effective parallelism, memory management, and workload balancing.

## Bloque `cmcykoekg003a07ap19lq50zh`

High throughput pipelines with Apache Iceberg

For a batch pipeline, high throughput isn't just about raw speed—it's about sustaining that speed reliably. Pipeline failures, data corruption, and management overhead are the biggest threats to throughput.

Apache Iceberg is an open table format that integrates reliability with performance, making high-throughput pipelines on Cloud Storage practical. It helps in three key ways:

Click each tab to learn more.

## Bloque `cme2x4f0w094z07fi4zlu91sl`

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's atomic transactions ensure that write operations are all-or-nothing.

This allows failed jobs to be safely and automatically retried without corrupting tables or creating duplicate data, keeping the pipeline flowing without manual cleanup.

### Estado visible: I/O OPTIMIZATION

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Iceberg's detailed file-level metadata enables query engines to perform advanced file pruning, reading only the files necessary for a job.

This drastically reduces the amount of data scanned from Cloud Storage, providing a critical boost to speed.

### Estado visible: PERFORMANCE

ERRORS AND IDEMPOTENCY
I/O OPTIMIZATION
PERFORMANCE

Data access patterns change over time, but your pipelines need to remain fast.

Iceberg's partition evolution allows you to update the physical data layout to maintain optimal query performance without breaking downstream jobs.

## Bloque `cme2xagcn010z347fxs01e6cy`

## [rise_deep_observation] Observación: 592794
Source: https://www.skills.google/paths/16/course_templates/53/html_bundles/592794
ID: `b206c1670d5e8979` | Provenance: `visible_rise_state_not_full_coverage`

In short, Iceberg provides the data reliability needed to turn a fast but brittle pipeline into a truly robust, high-throughput system. For more details on Apache Iceberg, check out the following article, What is Apache Iceberg?
(opens in a new tab)
, from the engineers at Google Cloud.

## Bloque `cmcxqveot000d07a3aqikfiy5`

*(sin texto visible)*

## Bloque `cmhp65z1100ok07a7hjjkddn0`

Review

## Bloque `cmfpwd2qa02zz3b7gp3q9ydhu`

To optimize a large-scale batch pipeline, you must address common bottlenecks.

Match the performance problem with the design strategy that best solves it.

A. A single worker is overloaded processing all data for one key (e.g., region = 'NA'), while other workers are idle.
Selectable item
B. The pipeline is slow because it reads entire 500-column CSV files just to use 5 columns.
Selectable item
C. The pipeline is inefficient, creating massive overhead by processing millions of tiny, individual files.
Selectable item
Optimal batch sizing
Selectable item
Effective data partitioning
Selectable item
I/O optimization
Selectable item
SUBMIT

Correct

A: This problem is called data skew. It is solved by effective data partitioning (or re-keying) to distribute the data more evenly across workers.

B: This is an I/O optimization problem. Columnar formats (like Parquet or ORC) allow the pipeline to read only the 5 columns needed, skipping the other 495.

C: Processing millions of small files creates significant overhead. Optimal batch sizing (e.g., compacting them into larger files) is far more efficient for batch systems.

Imagen visible: `images/b26fc643e3702077.png`
Descripción: alt=""

Imagen visible: `images/6299761864a8a342.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

