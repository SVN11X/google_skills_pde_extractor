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

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

Throughout this section you've learned about the foundational strategies that make BigQuery an impressive and dynamic tool for analytics, from its efficient columnar storage to the critical, cost-saving techniques of partitioning, clustering, and query design. Now, you get to apply these concepts in a real-world scenario. In the upcoming hands-on lab, you will build an end-to-end streaming data solution for the global gaming sensation, the Galactic Grand Prix. Your challenge is to architect a pipeline that can ingest a high-velocity stream of player data, design an optimized BigQuery schema to store it, and enable the creation of the fast, cost-effective leaderboard views needed for the player dashboards.

Lab: Stream e-sports data with Pub/Sub and BigQuery

As a data engineer at Cymbal Gaming working on the Galactic Grand Prix, you and your team have been tasked with building a solution to handle the streaming data produced from the video game, including storing it somewhere to be used to create the leaderboard views for the dashboards.