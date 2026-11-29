# BigQuery: The analytical engine

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `html_bundle_592755` (kind: `html_bundle`, order: 10)
- Chunks: 36 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755

## [page] Product deep dives - BigQuery: The analytical engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `7a684997967a091e` | Provenance: `extracted_page`

# Product deep dives - BigQuery: The analytical engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `5e385914c054eb81` | Provenance: `recovered_local_resource`

## BigQuery: The analytical engine

BigQuery: The analytical engine

At this point, the streaming data pipeline has taken shape. You've leveraged the ingestion layer of Pub/Sub (and learned about Managed Service for Apache Kafka) to capture a massive stream of data from the Galactic Grand Prix. Then you used the powerful processing engine of Dataflow to cleanse, enrich, and transform that data making it usable. But what happens after the data is processed? Where does it go so that it can be analyzed and used to generate insights? And what if you want to leverage real-time stream processing by simply running a SQL statement?

BigQuery is the right tool when you need to answer questions using a large dataset, even if the query pattern is unknown.

This image highlights BigQuery, the focus of this section, as well as where you are within the streaming data pipeline journey.

BigQuery is a serverless, highly scalable, and cost-effective analytical data platform that can query petabytes of prepared streaming data in a matter of seconds. Because BigQuery is a SQL columnar storage system, it's optimized for analytical queries making it perfect for answering business-critical questions, in our case, questions like:

Which drivers have the most consistent lap times across different races?

What is the correlation between gear changes and driver incidents?

How does the weather affect race outcomes?

In this section we'll perform deep analytics in order to bring Cymbal Gaming's Galactic Grand Prix to life as we move through the various ways to leverage BigQuery including:

Click each tab to learn more about what we'll cover.

DATA INGESTION AND STREAMING
CONTINUOUS QUERIES AND ANALYTICS
ETL AND REVERSE ETL

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `1eb49e4aab4d7ef2` | Provenance: `recovered_local_resource`

You'll explore various data ingestion methods including how to configure Pub/Sub to BigQuery Streaming. This will allow us to move our real-time race data directly into BigQuery tables. You'll also dive into architecting robust BigQuery streaming pipelines using common design patterns.

Let's dive right in! This first section explores the landscape of BigQuery and 6 different data ingestion methods.

BigQuery's various data ingestion methods

Batch vs. streaming ingestion

First, let's take a look at when to use batch vs. streaming ingestion methods. This decision is determined by your data and whether or not it must be processed on a set schedule in large chunks, or continuously in real-time as it arrives.

Ingestion type

When to use

How it works

Key products

Limitations + cost

Batch ingest

Large, bounded datasets where data freshness is not the primary concern. Think hourly loads of historical data, logs, or data from other systems.

Data is collected and loaded into BigQuery in discrete, large chunks. This is the most cost-effective method for high-volume data that isn't needed in real-time.

BigQuery load jobs, BigQuery data transfer service (DTS), Spark/Hadoop connectors

While highly scalable and cheap for bulk data, it introduces latency. You're operating on data that is hours or even a day old. Load jobs are free, but you pay for storing data and compute for any transformations

Streaming ingest

Essential for real-time analytics, anomaly detection, and operational dashboards where immediate data availability is critical. Think IoT sensor data, application clickstreams, or financial transactions.

Data is written to BigQuery row-by-row or in small micro batches, making it available for query within seconds.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `328ca535471fabe0` | Provenance: `recovered_local_resource`

BigQuery Storage Write API, Pub/Sub (with a BigQuery subscription), Dataflow

Streaming comes at a higher cost per GiB compared to batch loading as you are paying for an always-on, low-latency ingestion mechanism. The legacy tabledata.insertALL API has limitations on row size and throughput, making the Storage Write API the preferred choice for new development.

ETL vs. ELT

Your choice of ingestion tool is directly influenced by when and where you plan to transform your data, which brings us to a crucial refresher on ETL vs. ELT.

•

Traditional ETL: You extract data from a source, transform it in a separate processing engine (like Dataflow, a dedicated Spark cluster, or a traditional ETL tool), and finally load the clean, structured data into the warehouse.

•

Modern ELT with BigQuery: You extract data from a source and immediately load it into a staging table in BigQuery. BigQuery's immense, low-cost compute power is then used to perform the transformations in place using SQL.

BigQuery's architecture and power fundamentally shift the paradigm towards ELT because it:

1

Reduces pipeline complexity by removing the need for a separate transformation engine for many use cases.

2

Leverages BigQuery’s serverless, massively parallel processing engine for transformations.

3

Preserves raw data, allowing you to re-run transformations or perform new types of analysis without having to re-ingest it.

So if your goal is to load raw data into BigQuery first, the next logical question is, "How do I do that efficiently for streaming data?" And the answer is the BigQuery Storage Write API.

The BigQuery Storage Write API

Click the play button to learn about the BigQuery Storage Write API including how it works, when to use it, supported client libraries, and best practices.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `ca2f2a7879dc0b19` | Provenance: `recovered_local_resource`

Play video

BigQuery Data Transfer Service (DTS)

While the Storage Write API is ideal for real-time ingestion, many data integration tasks are based on a schedule. For scenarios where you need to automatically and reliably pull data from other applications or cloud storage, we use the BigQuery Data Transfer Service.

This is a high level BigQuery Data transfer Service architecture.

Scheduled loads: BigQuery Data Transfer Service

Not all data is streaming data. Many systems operate on a batch or scheduled basis. For this, BigQuery provides the BigQuery Data transfer Service.

BigQuery Data transfer Service is not a streaming service.

BigQuery Data transfer Service is a fully managed, automated data loading service for scheduled transfers which is incredibly useful for pull data from other Google applications like Ads and YouTube, or from cloud storage services like Amazon S3 on a recurring schedule.

BigQuery Data transfer Service is a "set it and forget it" way to ingest data from supported third-party sources.

Click to zoom the image.

BigQuery Data transfer Service solves the problem of automated batch loading, however, it operates on schedules and moves large chunks of data. For use cases that demand a near-instant, row-by-row mirror of a production database in BigQuery, we need a different technology altogether.

Change data capture (CDC)

The video below explains BigQuery change data capture (CDC), a design pattern that streams changes from source databases directly into BigQuery. It details how this method, unlike historical manual processes, provides real-time data for analysis by automatically tracking changes like deletions and updates.

Click the play button to watch the video.

Play video

Complex transformations: Dataflow and continuous queries

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `9f0e17118d1b362f` | Provenance: `recovered_local_resource`

While BigQuery's built-in CDC capabilities are ideal for keeping your tables current with a source system's changes, handling more complex transformations and stateful processing requires a dedicated processing engine like Dataflow.

Watch the last data ingestion video below to learn how Dataflow can be used to perform complex transformations, aggregations, and enrichment on streaming data before it is loaded into BigQuery for analysis.

Click the play button to watch the video on complex transformations.

Play video

Now that you've learned how to get your streaming data into BigQuery, it's time to learn how to process and act on that data in real-time.

In this next section, you'll explore the concepts of continuous queries and reverse ETL, and how they can be used to power a new generation of event-driven applications.

Understanding BigQuery Continuous Queries

Earlier in this section you read that your choice of ingestion tool is directly influenced by when and where you plan to transform your data, and that traditional ETL has long been used to transform and prepare data before it's loaded into a warehouse.

BigQuery continuous queries are a modern evolution of the classic ETL process, powerful enough for real-time transformations. They are SQL statements that execute continuously, processing data as it arrives in your BigQuery tables in real-time. This allows you to perform time-sensitive tasks, such as generating real-time insights, applying machine learning models, and replicating data to other platforms. It’s like having an analyst who is always on, constantly monitoring your data streams and triggering actions the moment something noteworthy occurs.

The following terms describe how continuous queries work and what they're used for.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `b07a9ff26572f9e8` | Provenance: `recovered_local_resource`

Click each button to learn more about the terms.

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance
Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

Reverse ETL

In addition to ETL, a key benefit to streamlining data is reverse ETL. In this section you'll explore exactly what that means and how you can use continuous queries to send real-time insights from BigQuery back into your operational applications, which include Bigtable as you'll see later on.

Reverse ETL is the process of moving data from a storage system, like BigQuery, back into operational systems. This allows you to activate your data by making it available in the tools your business teams use every day like CRMs, marketing automation platforms, and advertising networks.

Let's take a look how to set up continuous queries for Cymbal Gaming's Galactic Grand Prix:

1

Write a standard SQL query.

2

Enable the job to run continuously.

3

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `8feebaee67394a03` | Provenance: `recovered_local_resource`

Writes into BigQuery will be continuously pushed to Bigtable as they are received.

This image shows how to enable continuous queries

The image above shows writes continuously pushed to Bigtable, but the following are also supported destinations:

•

Pub/Sub: Publish continuous query output to Pub/Sub topics to trigger downstream applications.

•

Spanner: Export data to Spanner to serve data to application users without exhausting BigQuery quotas.

•

Other BigQuery tables: Write the results of a continuous query into another BigQuery table for further analysis.

Note: Continuous queries require BigQuery reservations, and they're designed to be stateless.

Demo: A new use case

The following demo highlights how the foundational BigQuery principles you've explored in the context of the Galactic Grand Prix can be applied to a completely different domain: real-time network security analysis. Just as you processed race telemetry data to identify in-game threats, now you'll see how a streaming pipeline can be built to analyze network events and detect potential security threats. You'll follow the same architectural patterns and data flow principles, demonstrating their value beyond the gaming world.

This first part of the demo explains the architecture you see, and the three key things you'll takeaway which include:

•

Seeing an end-to-end streaming pipeline that's orchestrated and built with SQL and LLM prompts.

•

The BigQuery continuous query is triggering an Agent Developer Kit (or ADK) to process the event.

•

This pipeline demonstrates the potential of combining real-time data, stream processing, multi-modal data, as well as agentic AI.

Click the play button to watch the first part of the demo.

Play video

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `62624204db72807b` | Provenance: `recovered_local_resource`

The second half of the demo explores the ADK environment and the three agents involved in the continuous query. It also explores the console for the Security Operations Center (or SOC) analysis team, diving into the events they would see including the threat analyses, how to submit responses for false positives or genuine threats, how those escalations are logged into the BigQuery table, and the value this brings to their workflow.

Click the play button to watch the video.

Play video

Architecting for BigQuery performance: Partitions and schema design

Now that you've seen how BigQuery can be used to analyze real-time data, let's see how to design an effective schema for streaming this data. This next video describes BigQuery's storage and query optimization strategies. It explains how BigQuery's columnar storage is designed for efficient analytical queries, and how partitioning and clustering are used to reduce the amount of data scanned, which lowers cost and improves performance.

Click the play button to watch the video.

Play video

For more information on how the connection between columnar storage and query optimization directly translates to significant savings, check out the official documentation
(opens in a new tab)
 on BigQuery pricing.

Let's review!

The primary purpose of clustering a BigQuery table is to automatically segment the data by a specific date or timestamp column, which can help prune partitions and reduce query costs.

True

False

SUBMIT

Incorrect

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `6c0c922096ddecd3` | Provenance: `recovered_local_resource`

This statement describes partitioning, not clustering. Partitioning divides a table into segments based on a date, timestamp, or integer column. Clustering, on the other hand, co-locates related data within partitions based on the values in one or more specified columns, which improves the performance of queries that filter or aggregate on those clustered columns.

TAKE AGAIN

A data engineering team manages a very large, time-series BigQuery table that is partitioned by day on a TIMESTAMP column. To control costs and ensure query performance, they want to programmatically enforce a rule that all queries against this table must include a filter on the partitioning column.

What is the most effective and direct way to enforce this requirement?

Expand the response to the correct answer.

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

Throughout this section you've learned about the foundational strategies that make BigQuery an impressive and dynamic tool for analytics, from its efficient columnar storage to the critical, cost-saving techniques of partitioning, clustering, and query design. Now, you get to apply these concepts in a real-world scenario. In the upcoming hands-on lab, you will build an end-to-end streaming data solution for the global gaming sensation, the Galactic Grand Prix. Your challenge is to architect a pipeline that can ingest a high-velocity stream of player data, design an optimized BigQuery schema to store it, and enable the creation of the fast, cost-effective leaderboard views needed for the player dashboards.

Lab: Stream e-sports data with Pub/Sub and BigQuery

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `88eac4a97b6cb9a2` | Provenance: `recovered_local_resource`

As a data engineer at Cymbal Gaming working on the Galactic Grand Prix, you and your team have been tasked with building a solution to handle the streaming data produced from the video game, including storing it somewhere to be used to create the leaderboard views for the dashboards.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
BigQuery: The analytical engine

At this point, the streaming data pipeline has taken shape. You've leveraged the ingestion layer of Pub/Sub (and learned about Managed Service for Apache Kafka) to capture a massive stream of data from the Galactic Grand Prix. Then you used the powerful processing engine of Dataflow to cleanse, enrich, and transform that data making it usable. But what happens after the data is processed? Where does it go so that it can be analyzed and used to generate insights? And what if you want to leverage real-time stream processing by simply running a SQL statement?

BigQuery is the right tool when you need to answer questions using a large dataset, even if the query pattern is unknown.

This image highlights BigQuery, the focus of this section, as well as where you are within the streaming data pipeline journey.

BigQuery is a serverless, highly scalable, and cost-effective analytical data platform that can query petabytes of prepared streaming data in a matter of seconds. Because BigQuery is a SQL columnar storage system, it's optimized for analytical queries making it perfect for answering business-critical questions, in our case, questions like:

Which drivers have the most consistent lap times across different races?

What is the correlation between gear changes and driver incidents?

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `103c02cce060ffa8` | Provenance: `recovered_local_resource`

How does the weather affect race outcomes?

In this section we'll perform deep analytics in order to bring Cymbal Gaming's Galactic Grand Prix to life as we move through the various ways to leverage BigQuery including:

Click each tab to learn more about what we'll cover.

DATA INGESTION AND STREAMING
CONTINUOUS QUERIES AND ANALYTICS
ETL AND REVERSE ETL

You'll explore various data ingestion methods including how to configure Pub/Sub to BigQuery Streaming. This will allow us to move our real-time race data directly into BigQuery tables. You'll also dive into architecting robust BigQuery streaming pipelines using common design patterns.

Let's dive right in! This first section explores the landscape of BigQuery and 6 different data ingestion methods.

BigQuery's various data ingestion methods

Batch vs. streaming ingestion

First, let's take a look at when to use batch vs. streaming ingestion methods. This decision is determined by your data and whether or not it must be processed on a set schedule in large chunks, or continuously in real-time as it arrives.

Ingestion type

When to use

How it works

Key products

Limitations + cost

Batch ingest

Large, bounded datasets where data freshness is not the primary concern. Think hourly loads of historical data, logs, or data from other systems.

Data is collected and loaded into BigQuery in discrete, large chunks. This is the most cost-effective method for high-volume data that isn't needed in real-time.

BigQuery load jobs, BigQuery data transfer service (DTS), Spark/Hadoop connectors

While highly scalable and cheap for bulk data, it introduces latency. You're operating on data that is hours or even a day old. Load jobs are free, but you pay for storing data and compute for any transformations

Streaming ingest

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `795c1ab609dfbfce` | Provenance: `recovered_local_resource`

Essential for real-time analytics, anomaly detection, and operational dashboards where immediate data availability is critical. Think IoT sensor data, application clickstreams, or financial transactions.

Data is written to BigQuery row-by-row or in small micro batches, making it available for query within seconds.

BigQuery Storage Write API, Pub/Sub (with a BigQuery subscription), Dataflow

Streaming comes at a higher cost per GiB compared to batch loading as you are paying for an always-on, low-latency ingestion mechanism. The legacy tabledata.insertALL API has limitations on row size and throughput, making the Storage Write API the preferred choice for new development.

ETL vs. ELT

Your choice of ingestion tool is directly influenced by when and where you plan to transform your data, which brings us to a crucial refresher on ETL vs. ELT.

•

Traditional ETL: You extract data from a source, transform it in a separate processing engine (like Dataflow, a dedicated Spark cluster, or a traditional ETL tool), and finally load the clean, structured data into the warehouse.

•

Modern ELT with BigQuery: You extract data from a source and immediately load it into a staging table in BigQuery. BigQuery's immense, low-cost compute power is then used to perform the transformations in place using SQL.

BigQuery's architecture and power fundamentally shift the paradigm towards ELT because it:

1

Reduces pipeline complexity by removing the need for a separate transformation engine for many use cases.

2

Leverages BigQuery’s serverless, massively parallel processing engine for transformations.

3

Preserves raw data, allowing you to re-run transformations or perform new types of analysis without having to re-ingest it.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `6ef6900986018f0b` | Provenance: `recovered_local_resource`

So if your goal is to load raw data into BigQuery first, the next logical question is, "How do I do that efficiently for streaming data?" And the answer is the BigQuery Storage Write API.

The BigQuery Storage Write API

Click the play button to learn about the BigQuery Storage Write API including how it works, when to use it, supported client libraries, and best practices.

Play video

BigQuery Data Transfer Service (DTS)

While the Storage Write API is ideal for real-time ingestion, many data integration tasks are based on a schedule. For scenarios where you need to automatically and reliably pull data from other applications or cloud storage, we use the BigQuery Data Transfer Service.

This is a high level BigQuery Data transfer Service architecture.

Scheduled loads: BigQuery Data Transfer Service

Not all data is streaming data. Many systems operate on a batch or scheduled basis. For this, BigQuery provides the BigQuery Data transfer Service.

BigQuery Data transfer Service is not a streaming service.

BigQuery Data transfer Service is a fully managed, automated data loading service for scheduled transfers which is incredibly useful for pull data from other Google applications like Ads and YouTube, or from cloud storage services like Amazon S3 on a recurring schedule.

BigQuery Data transfer Service is a "set it and forget it" way to ingest data from supported third-party sources.

Click to zoom the image.

BigQuery Data transfer Service solves the problem of automated batch loading, however, it operates on schedules and moves large chunks of data. For use cases that demand a near-instant, row-by-row mirror of a production database in BigQuery, we need a different technology altogether.

Change data capture (CDC)

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `cf12312937bbb93f` | Provenance: `recovered_local_resource`

The video below explains BigQuery change data capture (CDC), a design pattern that streams changes from source databases directly into BigQuery. It details how this method, unlike historical manual processes, provides real-time data for analysis by automatically tracking changes like deletions and updates.

Click the play button to watch the video.

Play video

Complex transformations: Dataflow and continuous queries

While BigQuery's built-in CDC capabilities are ideal for keeping your tables current with a source system's changes, handling more complex transformations and stateful processing requires a dedicated processing engine like Dataflow.

Watch the last data ingestion video below to learn how Dataflow can be used to perform complex transformations, aggregations, and enrichment on streaming data before it is loaded into BigQuery for analysis.

Click the play button to watch the video on complex transformations.

Play video

Now that you've learned how to get your streaming data into BigQuery, it's time to learn how to process and act on that data in real-time.

In this next section, you'll explore the concepts of continuous queries and reverse ETL, and how they can be used to power a new generation of event-driven applications.

Understanding BigQuery Continuous Queries

Earlier in this section you read that your choice of ingestion tool is directly influenced by when and where you plan to transform your data, and that traditional ETL has long been used to transform and prepare data before it's loaded into a warehouse.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `09d16a0c9bd414aa` | Provenance: `recovered_local_resource`

BigQuery continuous queries are a modern evolution of the classic ETL process, powerful enough for real-time transformations. They are SQL statements that execute continuously, processing data as it arrives in your BigQuery tables in real-time. This allows you to perform time-sensitive tasks, such as generating real-time insights, applying machine learning models, and replicating data to other platforms. It’s like having an analyst who is always on, constantly monitoring your data streams and triggering actions the moment something noteworthy occurs.

The following terms describe how continuous queries work and what they're used for.

Click each button to learn more about the terms.

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance
Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

Reverse ETL

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `7faaa6e530d2ed9d` | Provenance: `recovered_local_resource`

In addition to ETL, a key benefit to streamlining data is reverse ETL. In this section you'll explore exactly what that means and how you can use continuous queries to send real-time insights from BigQuery back into your operational applications, which include Bigtable as you'll see later on.

Reverse ETL is the process of moving data from a storage system, like BigQuery, back into operational systems. This allows you to activate your data by making it available in the tools your business teams use every day like CRMs, marketing automation platforms, and advertising networks.

Let's take a look how to set up continuous queries for Cymbal Gaming's Galactic Grand Prix:

1

Write a standard SQL query.

2

Enable the job to run continuously.

3

Writes into BigQuery will be continuously pushed to Bigtable as they are received.

This image shows how to enable continuous queries

The image above shows writes continuously pushed to Bigtable, but the following are also supported destinations:

•

Pub/Sub: Publish continuous query output to Pub/Sub topics to trigger downstream applications.

•

Spanner: Export data to Spanner to serve data to application users without exhausting BigQuery quotas.

•

Other BigQuery tables: Write the results of a continuous query into another BigQuery table for further analysis.

Note: Continuous queries require BigQuery reservations, and they're designed to be stateless.

Demo: A new use case

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `b41e999d12623343` | Provenance: `recovered_local_resource`

The following demo highlights how the foundational BigQuery principles you've explored in the context of the Galactic Grand Prix can be applied to a completely different domain: real-time network security analysis. Just as you processed race telemetry data to identify in-game threats, now you'll see how a streaming pipeline can be built to analyze network events and detect potential security threats. You'll follow the same architectural patterns and data flow principles, demonstrating their value beyond the gaming world.

This first part of the demo explains the architecture you see, and the three key things you'll takeaway which include:

•

Seeing an end-to-end streaming pipeline that's orchestrated and built with SQL and LLM prompts.

•

The BigQuery continuous query is triggering an Agent Developer Kit (or ADK) to process the event.

•

This pipeline demonstrates the potential of combining real-time data, stream processing, multi-modal data, as well as agentic AI.

Click the play button to watch the first part of the demo.

Play video

The second half of the demo explores the ADK environment and the three agents involved in the continuous query. It also explores the console for the Security Operations Center (or SOC) analysis team, diving into the events they would see including the threat analyses, how to submit responses for false positives or genuine threats, how those escalations are logged into the BigQuery table, and the value this brings to their workflow.

Click the play button to watch the video.

Play video

Architecting for BigQuery performance: Partitions and schema design

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `380e3211a0d496a9` | Provenance: `recovered_local_resource`

Now that you've seen how BigQuery can be used to analyze real-time data, let's see how to design an effective schema for streaming this data. This next video describes BigQuery's storage and query optimization strategies. It explains how BigQuery's columnar storage is designed for efficient analytical queries, and how partitioning and clustering are used to reduce the amount of data scanned, which lowers cost and improves performance.

Click the play button to watch the video.

Play video

For more information on how the connection between columnar storage and query optimization directly translates to significant savings, check out the official documentation
(opens in a new tab)
 on BigQuery pricing.

Let's review!

The primary purpose of clustering a BigQuery table is to automatically segment the data by a specific date or timestamp column, which can help prune partitions and reduce query costs.

True

False

SUBMIT

Incorrect

This statement describes partitioning, not clustering. Partitioning divides a table into segments based on a date, timestamp, or integer column. Clustering, on the other hand, co-locates related data within partitions based on the values in one or more specified columns, which improves the performance of queries that filter or aggregate on those clustered columns.

TAKE AGAIN

A data engineering team manages a very large, time-series BigQuery table that is partitioned by day on a TIMESTAMP column. To control costs and ensure query performance, they want to programmatically enforce a rule that all queries against this table must include a filter on the partitioning column.

What is the most effective and direct way to enforce this requirement?

Expand the response to the correct answer.

## [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `ada3dbaf6b93fe1f` | Provenance: `recovered_local_resource`

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

Throughout this section you've learned about the foundational strategies that make BigQuery an impressive and dynamic tool for analytics, from its efficient columnar storage to the critical, cost-saving techniques of partitioning, clustering, and query design. Now, you get to apply these concepts in a real-world scenario. In the upcoming hands-on lab, you will build an end-to-end streaming data solution for the global gaming sensation, the Galactic Grand Prix. Your challenge is to architect a pipeline that can ingest a high-velocity stream of player data, design an optimized BigQuery schema to store it, and enable the creation of the fast, cost-effective leaderboard views needed for the player dashboards.

Lab: Stream e-sports data with Pub/Sub and BigQuery

As a data engineer at Cymbal Gaming working on the Galactic Grand Prix, you and your team have been tasked with building a solution to handle the streaming data produced from the video game, including storing it somewhere to be used to create the leaderboard views for the dashboards.

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `0d2a4c0d8e0caade` | Provenance: `visible_rise_state_not_full_coverage`

# BigQuery: The analytical engine

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
Identificador Rise: `QxHADPGud62-BsbTwiajqIx3Mo5E0FX_`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf7a7a3i001m07dndysffgq6`

At this point, the streaming data pipeline has taken shape. You've leveraged the ingestion layer of Pub/Sub (and learned about Managed Service for Apache Kafka) to capture a massive stream of data from the Galactic Grand Prix. Then you used the powerful processing engine of Dataflow to cleanse, enrich, and transform that data making it usable. But what happens after the data is processed? Where does it go so that it can be analyzed and used to generate insights? And what if you want to leverage real-time stream processing by simply running a SQL statement?

BigQuery is the right tool when you need to answer questions using a large dataset, even if the query pattern is unknown.

## Bloque `cmf7a5f2p010x07jg23hj8wdt`

This image highlights BigQuery, the focus of this section, as well as where you are within the streaming data pipeline journey.

## Bloque `cmdz17p96005p07fu385j2kzx`

BigQuery is a serverless, highly scalable, and cost-effective analytical data platform that can query petabytes of prepared streaming data in a matter of seconds. Because BigQuery is a SQL columnar storage system, it's optimized for analytical queries making it perfect for answering business-critical questions, in our case, questions like:

Which drivers have the most consistent lap times across different races?

What is the correlation between gear changes and driver incidents?

How does the weather affect race outcomes?

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `a8b8264dd2d0769f` | Provenance: `visible_rise_state_not_full_coverage`

In this section we'll perform deep analytics in order to bring Cymbal Gaming's Galactic Grand Prix to life as we move through the various ways to leverage BigQuery including:

## Bloque `cmdz1ik0902ue07mp63qd2j7x`

Click each tab to learn more about what we'll cover.

## Bloque `cmdz1ik0902uf07mp29np8fua`

DATA INGESTION AND STREAMING
CONTINUOUS QUERIES AND ANALYTICS
ETL AND REVERSE ETL

You'll explore various data ingestion methods including how to configure Pub/Sub to BigQuery Streaming. This will allow us to move our real-time race data directly into BigQuery tables. You'll also dive into architecting robust BigQuery streaming pipelines using common design patterns.

### Estado visible: CONTINUOUS QUERIES AND ANALYTICS

DATA INGESTION AND STREAMING
CONTINUOUS QUERIES AND ANALYTICS
ETL AND REVERSE ETL

You'll go over how to use BigQuery's continuous queries to perform real-time analysis on incoming data. This enables you to get immediate insights as the data streams in, all from the simplicity of a SQL statement.

### Estado visible: ETL AND REVERSE ETL

DATA INGESTION AND STREAMING
CONTINUOUS QUERIES AND ANALYTICS
ETL AND REVERSE ETL

You'll see how to use BigQuery for both ETL and Reverse ETL processes including transforming our data for final storage, then exporting it to other tools for business intelligence and operational uses.

## Bloque `cme0dudgr000q07cd8zlxc3ge`

Let's dive right in! This first section explores the landscape of BigQuery and 6 different data ingestion methods.

## Bloque `cmen9kr6600kl07dd1z2f0pv4`

BigQuery's various data ingestion methods

## Bloque `cmf4cjkke001m07ay3py69f9x`

Batch vs. streaming ingestion

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `138284af7ca3758b` | Provenance: `visible_rise_state_not_full_coverage`

First, let's take a look at when to use batch vs. streaming ingestion methods. This decision is determined by your data and whether or not it must be processed on a set schedule in large chunks, or continuously in real-time as it arrives.

## Bloque `cme0eyn3g00vx08j199umgw2s`

Ingestion type

When to use

How it works

Key products

Limitations + cost

Batch ingest

Large, bounded datasets where data freshness is not the primary concern. Think hourly loads of historical data, logs, or data from other systems.

Data is collected and loaded into BigQuery in discrete, large chunks. This is the most cost-effective method for high-volume data that isn't needed in real-time.

BigQuery load jobs, BigQuery data transfer service (DTS), Spark/Hadoop connectors

While highly scalable and cheap for bulk data, it introduces latency. You're operating on data that is hours or even a day old. Load jobs are free, but you pay for storing data and compute for any transformations

Streaming ingest

Essential for real-time analytics, anomaly detection, and operational dashboards where immediate data availability is critical. Think IoT sensor data, application clickstreams, or financial transactions.

Data is written to BigQuery row-by-row or in small micro batches, making it available for query within seconds.

BigQuery Storage Write API, Pub/Sub (with a BigQuery subscription), Dataflow

Streaming comes at a higher cost per GiB compared to batch loading as you are paying for an always-on, low-latency ingestion mechanism. The legacy tabledata.insertALL API has limitations on row size and throughput, making the Storage Write API the preferred choice for new development.

## Bloque `cmf4ckhb1001407f7azy05x6y`

ETL vs. ELT

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `dfebbec75d37450e` | Provenance: `visible_rise_state_not_full_coverage`

Your choice of ingestion tool is directly influenced by when and where you plan to transform your data, which brings us to a crucial refresher on ETL vs. ELT.

## Bloque `cme372ywi004407ozg54rffuj`

•

Traditional ETL: You extract data from a source, transform it in a separate processing engine (like Dataflow, a dedicated Spark cluster, or a traditional ETL tool), and finally load the clean, structured data into the warehouse.

•

Modern ELT with BigQuery: You extract data from a source and immediately load it into a staging table in BigQuery. BigQuery's immense, low-cost compute power is then used to perform the transformations in place using SQL.

## Bloque `cme377tya000j07a55lyo692v`

BigQuery's architecture and power fundamentally shift the paradigm towards ELT because it:

## Bloque `cmenr0ybz008t07k15h4bay7k`

1

Reduces pipeline complexity by removing the need for a separate transformation engine for many use cases.

2

Leverages BigQuery’s serverless, massively parallel processing engine for transformations.

3

Preserves raw data, allowing you to re-run transformations or perform new types of analysis without having to re-ingest it.

## Bloque `cme3bh47q003q0781h7af10ho`

So if your goal is to load raw data into BigQuery first, the next logical question is, "How do I do that efficiently for streaming data?" And the answer is the BigQuery Storage Write API.

## Bloque `cmen9vsj300l407gufypshxiw`

The BigQuery Storage Write API

## Bloque `cmekc7du600b707j34d5jek0o`

Click the play button to learn about the BigQuery Storage Write API including how it works, when to use it, supported client libraries, and best practices.

## Bloque `cmekc7du600b807j35274cjmu`

Play video

This video provides an overview of the BigQuery Storage Write API.

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `3e5dd0fb644ae1f0` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmf4clxsa001q07clh2byht8g`

BigQuery Data Transfer Service (DTS)

While the Storage Write API is ideal for real-time ingestion, many data integration tasks are based on a schedule. For scenarios where you need to automatically and reliably pull data from other applications or cloud storage, we use the BigQuery Data Transfer Service.

## Bloque `cmekdu4cr000y07ctczpwbpm3`

This is a high level BigQuery Data transfer Service architecture.

Scheduled loads: BigQuery Data Transfer Service

Not all data is streaming data. Many systems operate on a batch or scheduled basis. For this, BigQuery provides the BigQuery Data transfer Service.

BigQuery Data transfer Service is not a streaming service.

BigQuery Data transfer Service is a fully managed, automated data loading service for scheduled transfers which is incredibly useful for pull data from other Google applications like Ads and YouTube, or from cloud storage services like Amazon S3 on a recurring schedule.

BigQuery Data transfer Service is a "set it and forget it" way to ingest data from supported third-party sources.

Click to zoom the image.

## Bloque `cmen9zxy5010107eu7y6883e1`

BigQuery Data transfer Service solves the problem of automated batch loading, however, it operates on schedules and moves large chunks of data. For use cases that demand a near-instant, row-by-row mirror of a production database in BigQuery, we need a different technology altogether.

## Bloque `cmena0iil00ks07dd1jkf7hcc`

Change data capture (CDC)

## Bloque `cmeuwitx405br07lu5fr9g9zg`

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `ca86c9d1613fcfa4` | Provenance: `visible_rise_state_not_full_coverage`

The video below explains BigQuery change data capture (CDC), a design pattern that streams changes from source databases directly into BigQuery. It details how this method, unlike historical manual processes, provides real-time data for analysis by automatically tracking changes like deletions and updates.

Click the play button to watch the video.

## Bloque `cmeuwitx405bs07lu60gv4tqz`

Play video

This video explains BigQuery change data capture (CDC), a design pattern that streams changes from source databases directly into BigQuery.

## Bloque `cmf4cl9a2001k07c66bum06y0`

Complex transformations: Dataflow and continuous queries

While BigQuery's built-in CDC capabilities are ideal for keeping your tables current with a source system's changes, handling more complex transformations and stateful processing requires a dedicated processing engine like Dataflow.

Watch the last data ingestion video below to learn how Dataflow can be used to perform complex transformations, aggregations, and enrichment on streaming data before it is loaded into BigQuery for analysis.

## Bloque `cmencyy8b08pr07kk8p2rgcua`

Click the play button to watch the video on complex transformations.

## Bloque `cmencyy8b08ps07kk6ywjdkx0`

Play video

This video showcases how Dataflow can be used to perform complex transformations on streaming data before it is loaded into BigQuery.

## Bloque `cmf4eq1se003107fy8ooneiec`

Now that you've learned how to get your streaming data into BigQuery, it's time to learn how to process and act on that data in real-time.

In this next section, you'll explore the concepts of continuous queries and reverse ETL, and how they can be used to power a new generation of event-driven applications.

## Bloque `cmf35bwtg003d07dm3l3ecd45`

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `c29b12dfe99fcdcc` | Provenance: `visible_rise_state_not_full_coverage`

Understanding BigQuery Continuous Queries

Earlier in this section you read that your choice of ingestion tool is directly influenced by when and where you plan to transform your data, and that traditional ETL has long been used to transform and prepare data before it's loaded into a warehouse.

BigQuery continuous queries are a modern evolution of the classic ETL process, powerful enough for real-time transformations. They are SQL statements that execute continuously, processing data as it arrives in your BigQuery tables in real-time. This allows you to perform time-sensitive tasks, such as generating real-time insights, applying machine learning models, and replicating data to other platforms. It’s like having an analyst who is always on, constantly monitoring your data streams and triggering actions the moment something noteworthy occurs.

The following terms describe how continuous queries work and what they're used for.

## Bloque `cmf4fnkli01tl07k05lpi2pfp`

Click each button to learn more about the terms.

## Bloque `cmf4fnkli01tm07k09hj62az3`

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

### Estado visible: Continuous execution

Continuous execution

Queries run indefinitely to process new data.

SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

### Estado visible: SQL-based

Continuous execution
SQL-based

Uses the familiar language of SQL to define real-time data transformations and analysis.

Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

### Estado visible: Event-driven

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `64e8fd5d30b3fb45` | Provenance: `visible_rise_state_not_full_coverage`

Continuous execution
SQL-based
Event-driven

Triggers actions based on incoming data, turning BigQuery into an event-driven processing engine.

Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

### Estado visible: Simplified real-time pipelines

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines

Eliminates the need for additional technologies and specialized programming skills.

Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

### Estado visible: Real-time AI use cases

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases

Integrates with Agent Platform and Gemini to enable real-time AI-powered applications.

Streamlined reverse ETL
Scalability and performance

### Estado visible: Streamlined reverse ETL

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL

Easily sends the results of a continuous query to other systems like Pub/Sub and Bigtable.

Scalability and performance

### Estado visible: Scalability and performance

Continuous execution
SQL-based
Event-driven
Simplified real-time pipelines
Real-time AI use cases
Streamlined reverse ETL
Scalability and performance

Backed by BigQuery's serverless infrastructure to handle massive data volumes with high throughput and low latency.

## Bloque `cmekdleg500bm07ir3t4ob2cg`

Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `d203b88b76cd227b` | Provenance: `visible_rise_state_not_full_coverage`

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

### Estado visible: control 0

Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

### Estado visible: control 1

Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `b276ad62aa426e77` | Provenance: `visible_rise_state_not_full_coverage`

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

### Estado visible: control 2

Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

### Estado visible: control 3

Click to flip

Dataflow

Click to flip

Dataflow, which runs Apache Beam pipelines, acts as a sophisticated intermediary.

It pulls data from a source like Pub/Sub, performs your complex transformations in a highly scalable and resilient manner, and then writes the processed, analysis-ready data into BigQuery.

Gives flexibility to write to multiple BigQuery tables dynamically, or write to other systems.

Click to flip

BigQuery continuous queries

Click to flip

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `1e22d0754722daf5` | Provenance: `visible_rise_state_not_full_coverage`

These allow you to define a long running SQL query that automatically processes new data as it arrives in a source table, with the results written to a destination BigQuery table, Pub/Sub topic, Bigtable table, or Spanner table.

Think of them as a lightweight, SQL-native ETL tool within BigQuery itself.

## Bloque `cmf35c61p003r07ao5o4417r4`

Reverse ETL

In addition to ETL, a key benefit to streamlining data is reverse ETL. In this section you'll explore exactly what that means and how you can use continuous queries to send real-time insights from BigQuery back into your operational applications, which include Bigtable as you'll see later on.

Reverse ETL is the process of moving data from a storage system, like BigQuery, back into operational systems. This allows you to activate your data by making it available in the tools your business teams use every day like CRMs, marketing automation platforms, and advertising networks.

Let's take a look how to set up continuous queries for Cymbal Gaming's Galactic Grand Prix:

## Bloque `cmf4ioytq00b007e8clbzd7p7`

1

Write a standard SQL query.

2

Enable the job to run continuously.

3

Writes into BigQuery will be continuously pushed to Bigtable as they are received.

## Bloque `cmf4imh4q00ek07h98no10ibp`

This image shows how to enable continuous queries

## Bloque `cmf4is63f00110795ho1380cd`

The image above shows writes continuously pushed to Bigtable, but the following are also supported destinations:

## Bloque `cmf4irtfz00bm07e84826ftpg`

•

Pub/Sub: Publish continuous query output to Pub/Sub topics to trigger downstream applications.

•

Spanner: Export data to Spanner to serve data to application users without exhausting BigQuery quotas.

•

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `bff22c509b69afce` | Provenance: `visible_rise_state_not_full_coverage`

Other BigQuery tables: Write the results of a continuous query into another BigQuery table for further analysis.

## Bloque `cmf4ix2x8000s079316mpa2il`

Note: Continuous queries require BigQuery reservations, and they're designed to be stateless.

## Bloque `cmf7ups74006l07d5hj4m1m2o`

Demo: A new use case

The following demo highlights how the foundational BigQuery principles you've explored in the context of the Galactic Grand Prix can be applied to a completely different domain: real-time network security analysis. Just as you processed race telemetry data to identify in-game threats, now you'll see how a streaming pipeline can be built to analyze network events and detect potential security threats. You'll follow the same architectural patterns and data flow principles, demonstrating their value beyond the gaming world.

This first part of the demo explains the architecture you see, and the three key things you'll takeaway which include:

## Bloque `cmfakebkz00y407jl1zhg0ikz`

•

Seeing an end-to-end streaming pipeline that's orchestrated and built with SQL and LLM prompts.

•

The BigQuery continuous query is triggering an Agent Developer Kit (or ADK) to process the event.

•

This pipeline demonstrates the potential of combining real-time data, stream processing, multi-modal data, as well as agentic AI.

## Bloque `cmf7twdkl02d407hng6mj7dfx`

Click the play button to watch the first part of the demo.

## Bloque `cmf7twdkl02d507hn55pw6y6q`

Play video

The first half of the demo is showcased in this video where you'll learn how a streaming data pipeline is orchestrated with SQL and LLM prompts, and you'll learn about the potential of combining real-time data with multi-modal data and agentic AI.

## Bloque `cmfiu74qz04mo07hzcjsugcu0`

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `c0dbf07429bf7e0a` | Provenance: `visible_rise_state_not_full_coverage`

The second half of the demo explores the ADK environment and the three agents involved in the continuous query. It also explores the console for the Security Operations Center (or SOC) analysis team, diving into the events they would see including the threat analyses, how to submit responses for false positives or genuine threats, how those escalations are logged into the BigQuery table, and the value this brings to their workflow.

Click the play button to watch the video.

## Bloque `cmfiu74qz04mp07hza215gdpo`

Play video

This is the second half of the demo exploring the ADK environment, the events the security team would see, how escalations are logged, and the value this brings to their workflow.

## Bloque `cmfcymuwm005h07bzak5m8drw`

Architecting for BigQuery performance: Partitions and schema design

## Bloque `cmfbwk3n700gv07iyck1re63e`

Now that you've seen how BigQuery can be used to analyze real-time data, let's see how to design an effective schema for streaming this data. This next video describes BigQuery's storage and query optimization strategies. It explains how BigQuery's columnar storage is designed for efficient analytical queries, and how partitioning and clustering are used to reduce the amount of data scanned, which lowers cost and improves performance.

Click the play button to watch the video.

## Bloque `cmfbwk3n700gw07iy8j358fxp`

Play video

This video describes BigQuery's storage and query optimization strategies.

## Bloque `cmfvh7097002y07j8ezj05664`

For more information on how the connection between columnar storage and query optimization directly translates to significant savings, check out the official documentation
(opens in a new tab)
 on BigQuery pricing.

## Bloque `cmfvfrjb2002l08c3cm4mgazg`

Let's review!

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `6e351a0abfc4ac3c` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfvfu2d403e5347h1e6gc53r`

The primary purpose of clustering a BigQuery table is to automatically segment the data by a specific date or timestamp column, which can help prune partitions and reduce query costs.

True

False

SUBMIT

Incorrect

This statement describes partitioning, not clustering. Partitioning divides a table into segments based on a date, timestamp, or integer column. Clustering, on the other hand, co-locates related data within partitions based on the values in one or more specified columns, which improves the performance of queries that filter or aggregate on those clustered columns.

TAKE AGAIN

## Bloque `cmfvg88o2017b07mmajragqo6`

A data engineering team manages a very large, time-series BigQuery table that is partitioned by day on a TIMESTAMP column. To control costs and ensure query performance, they want to programmatically enforce a rule that all queries against this table must include a filter on the partitioning column.

What is the most effective and direct way to enforce this requirement?

Expand the response to the correct answer.

## Bloque `cmfvg88o2017c07mm05flhxu9`

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

### Estado visible: View-based filtering

View-based filtering

While creating a view is a good practice for data abstraction and can pre-filter data, it does not enforce the rule on the underlying table. If users have direct access to the base table, they can bypass the view's filtering. It's a soft enforcement, not a programmatic one at the table level.

Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

### Estado visible: Table-level partition filter enforcement

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `d4abe0c668b55d5e` | Provenance: `visible_rise_state_not_full_coverage`

View-based filtering
Table-level partition filter enforcement

Correct! Modifying the table's properties with --require_partition_filter is BigQuery's native and most direct way to enforce partition filtering. It's a table-level setting that causes any query against that specific table to fail if it doesn't include a predicate on the partitioning column, thereby preventing accidental full table scans and ensuring cost/performance control.

IAM policy query enforcement
Slot reservation for query control

### Estado visible: IAM policy query enforcement

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement

IAM policies control who can perform what actions (like run queries, manage datasets), but they do not parse the content of a user's SQL query to determine if a specific clause is present or absent. Therefore, IAM cannot be used to enforce granular query content rules like requiring a partition filter.

Slot reservation for query control

### Estado visible: Slot reservation for query control

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

BigQuery slot reservations are for managing compute capacity and prioritizing workloads. They do not have the functionality to inspect query predicates or reject queries based on the absence of a partition filter. Their purpose is resource allocation, not query validation.

## Bloque `cmfn40oye001o07d69hvke90b`

## [rise_deep_observation] Observación: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `083fab96146d3f5c` | Provenance: `visible_rise_state_not_full_coverage`

Throughout this section you've learned about the foundational strategies that make BigQuery an impressive and dynamic tool for analytics, from its efficient columnar storage to the critical, cost-saving techniques of partitioning, clustering, and query design. Now, you get to apply these concepts in a real-world scenario. In the upcoming hands-on lab, you will build an end-to-end streaming data solution for the global gaming sensation, the Galactic Grand Prix. Your challenge is to architect a pipeline that can ingest a high-velocity stream of player data, design an optimized BigQuery schema to store it, and enable the creation of the fast, cost-effective leaderboard views needed for the player dashboards.

## Bloque `cmf35drkc003707dgcfg95032`

Lab: Stream e-sports data with Pub/Sub and BigQuery

As a data engineer at Cymbal Gaming working on the Galactic Grand Prix, you and your team have been tasked with building a solution to handle the streaming data produced from the video game, including storing it somewhere to be used to create the leaderboard views for the dashboards.

## Bloque `cmfvnamfq007706ina4ak12me`

*(sin texto visible)*

Imagen visible: `images/7764ca26c87a6ae9.jpg`
Descripción:

Imagen visible: `images/a47402ee16f62383.png`
Descripción:

Imagen visible: `images/56414ebc1218f66f.png`
Descripción:

Imagen visible: `images/e0e50f194969fac5.jpg`
Descripción:

Imagen visible: `images/2f11c90424bfeb42.jpg`
Descripción:

Imagen visible: `images/470ee6dac4a76925.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

