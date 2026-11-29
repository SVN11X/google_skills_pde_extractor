## Bigtable: The solution for operational data

Bigtable: The solution for operational data

Throughout this course you've followed high-speed telemetry data from the Galactic Grand Prix. You built a pipeline that ingested that data with Pub/Sub, transformed it in real-time with Dataflow, and performed powerful, large-scale analytics with BigQuery. You just saw how to run complex, ad-hoc queries to analyze historical race performance, but what if you want to serve that data back to the game in real-time? How do you power the live leaderboards that fans are watching?

For these operational workloads that demand millions of lookups with single-digit millisecond latency we turn to the final main component of our streaming architecture: Bigtable, Google Cloud's fully managed, petabyte-scale NoSQL database service. This is where your data will land so that it's ready to be served instantly and at scale, driving the real-time applications that make the Galactic Grand Prix possible.

This image highlights Bigtable, the focus of this section, as well as where you are within the streaming data pipeline journey.

When working with streaming data on Google Cloud, a common question often arises: BigQuery or Bigtable. While both services can handle immense volumes of data, they are designed for different use cases and data access patterns. This section will help you understand when and how to use Bigtable, especially for application serving and real-time operations. This video provides a high-level overview of what each service is designed for, their core differences, and when to use them, specifically within the context of a fictional e-sports game.

Click the play button to watch the video.

Play video

Bigtable features

The table below provides a clear comparison of both products and their features, further clarifying their distinct roles inside a streaming data pipeline.

Feature

	

Bigtable

	

BigQuery




Data structure

	

Unstructured. Optimized for NoSQL queries but supports GoogleSQL. It is a key-value and wide-column database designed for high throughput, low-latency workloads. It offers a flexible schema that adapts to evolving data needs.

	

Structured. Optimized for SQL queries but supports flexible, semi-structured data formats. It is a serverless data platform designed for petabyte-scale analytics. It supports a flexible schema using nested and repeated fields.




Deployment scope

	

Global. Ready for application serving. It supports topologies from a single zone up to eight regions. Multi-region, multi-primary deployments bring data closer to customers for best latencies.

	

Regional. Ready for analytics. Streaming performance in US, EU multi-regions is 500k rows per second per table (or 1M per second if deduplication is disabled in the US region).




Latency and throughput

	

Milliseconds for NoSQL queries over large datasets. It is a low-latency NoSQL database, ideal for latency-sensitive workloads like personalization, clickstream, IoT, and ML model training. It supports millions of reads per second (RPS) and predictable single-digit millisecond latency.

	

Seconds for interactive SQL queries over large datasets (petabytes). Offers near-real-time insights. Streaming insert performance is 500k rows per second per table in US/EU multi-regions (or 1M/sec with no dedupe in US region).




Primary use cases

	

Real-time application serving

IoT and time series data

Machine learning workloads (online - serving prediction)

Data integration

	

Real-time analytics

Data warehousing + business intelligence

Machine learning workloads (offline - training models and pre-processing)

Geospatial analysis




Scalability

	

Infinitely scalable with no limits on horizontal scalability. Decouples compute from storage. Automatically scales resources to adapt to server traffic and is optimized for high-throughput, low-latency application workloads. Its throughput scales linearly with the number of nodes, which can be adjusted to control Queries Per Second (QPS).

	

Serverless and designed for petabyte-scale analytics. Decouples compute from storage. Automatically manages and scales compute resources to meet query demands, allowing you to pay only for the storage you use and the queries you run, not for idle resources.

Bigtable: The big picture

This image shows a real-time architecture on Google Cloud, with interactions between Pub/Sub, Dataflow, Bigtable, BigQuery, and Data Studio.

Beyond the comparison, let's consider the Galactic Grand Prix pipeline where Pub/Sub handles data movement, Dataflow provides real-time processing, and BigQuery manages massive amounts of analytics.

In this ecosystem, Bigtable provides the real-time serving layer for the analytics that BigQuery is storing. Bigtable acts as the low-latency analytics database, BigQuery serves as the enterprise data platform, and Data Studio visualizes insights by creating dashboards that query BigQuery - combining real-time streaming data from Bigtable with other business data.

Click to zoom the image.

Big table: Data schema

The reference architecture above establishes a complete data pipeline from raw event capture to interactive dashboards, enabling a deep dive into how a core component like Bigtable handles the data it receives. To ensure Bigtable handles that data efficiently, it is crucial to understand the principles of schema design.

This next video provides an introduction to Bigtable's data schema.

Take a look at how it achieves speed through  simplicity, GoogleSQL, and continuous materialized views.

Play video

Schema design: Speed through simplicity

Bigtable's low-latency, high-throughput linear scalability is a direct result of its architecture. It prioritizes massive scale over strict ACID semantics, using a simple data model to optimize performance. Throughput, measured in Queries Per Second (QPS), scales proportionally with the number of nodes, making it ideal for internet-scale workloads with unpredictable traffic spikes.

The image on the left highlights how Bigtable is consistently in the 99th percentile for read and write latency.

The image on the right shows some of the numbers that are possible, and how Bigtable provides massive throughput with performance scaling linearly into the thousands of nodes. For example, a 100-node cluster can handle 1 million queries per second (or QPS). As we just heard, this linear scalability makes Bigtable cost-effective for spiky workloads, as you can add or remove nodes in seconds and they become fully balanced within minutes.

For more information on Bigtable schema design, check out the official documentation
(opens in a new tab)
 for best practices.

Moving data between BigQuery and Bigtable

A central challenge in moving your data between BigQuery and Bigtable is converting the structured data into Bigtable's wide column format. This quick demo highlights an effective row key design that combines columns from your BigQuery table that are most frequently used for lookups in WHERE clauses. This approach ensures that the row key, which serves as one of Bigtable's main indexes, is optimized to support your most common queries and access patterns.

Click the play button to watch the video.

Play video

Common use cases

Having this overall data schema and flow in mind, and with a clear understanding of Bigtable features, let's take a look at some common Bigtable use cases.  

Click each tab to learn more about the use cases.

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

In this use case, Bigtable acts as the operational application database. Insights from real-time data, processed by BigQuery continuous queries, are sent to Bigtable to be used for real-time application serving. This flow of data from the analytics platform back to the operational database showcases the reverse ETL pattern you learned about earlier.

Moving data to and from Bigtable with Dataflow

So you know why Bigtable is the ideal database for these demanding, real-time applications. The next logical question is, "How do I build the pipelines to get my data there?"

While you can always write a pipeline from scratch, Dataflow provides a much more streamlined and powerful approach using templates. These templates are designed to simplify data ingestion, making it easy to feed your Bigtable instances at scale. Dataflow has two templates for Bigtable that process data continuously: Bigtable change streams to BigQuery, and Bigtable change streams to Pub/Sub.

The following video introduces you to using templates in order to package Dataflow pipelines for deployment, making it easier to perform common data processing tasks between Bigtable and other services without needing to write or manage code.

Click the play button to watch the video.

Play video

Monitoring and performance

While templates streamline common tasks, ensuring your pipelines perform optimally requires dedicated monitoring. Next, you'll learn about some key strategies for monitoring Bigtable and diagnosing performance issues.

Click the play button to watch the video.

Play video

Troubleshooting

If you think that Bigtable is acting as a performance bottleneck for your application, there are a variety of troubleshooting steps to try.

Flip each flashcard over to learn more. Use the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Comment out the code that performs Bigtable reads and writes.

Click to flip

If this resolves your performance issues, then you should examine how you are using Bigtable (schema design, connections to Bigtable, etc.). It's likely that your setup is less than optimal. If, on the other hand, the performance issue persists, the issue is probably not related to Bigtable.

From reactive troubleshooting to proactive workload isolation

While the previous sections focused on optimizing performance and troubleshooting existing workloads, a more strategic approach to prevent performance contention is to isolate analytical jobs from your primary application traffic, which can be done using Bigtable Data Boost.

This image illustrates the separation between application traffic and analytical jobs using Bigtable Data Boost.

With Bigtable Data Boost you:

Can run analytics and batch jobs on your production data without impacting the performance of your main cluster.

Use isolated, serverless compute resources that access your data directly from the underlying storage.

Eliminate the need for separate analytical databases and complex ETL pipelines, which simplifies your architecture and reduces costs.

Only pay for the compute resources you use.

Click to zoom the image.

Let's review!

An organization is building a real-time fraud detection system. A machine learning model, trained and deployed on Agent Platform, needs to make a prediction for every incoming financial transaction. To do this, the model must look up historical user behavior patterns and recent transaction characteristics with single-digit millisecond latency. The system must also ingest millions of new transaction events per second.

Which of the following statements accurately describe why Bigtable is an excellent choice to support this Agent Platform-powered system? (Select all that apply)

Bigtable can be used as a low-latency online feature store, serving feature data to the Agent Platform model for real-time predictions.

Bigtable's high write throughput is ideal for ingesting the massive-scale streaming transaction data as it happens.

Bigtable is primarily used for running the complex SQL queries needed to train the fraud detection model in Agent Platform.

Bigtable's horizontal scalability ensures that as the number of users and transactions grows, the system can maintain its low-latency performance for feature lookups.

Agent Platform includes a built-in Bigtable instance, so no separate database setup is required.

SUBMIT


Incorrect
TAKE AGAIN

In this section you learned that Bigtable architecture is designed to handle big workloads efficiently by separating compute and storage, which allows for independent and automatic scaling. This makes Bigtable an ideal solution for applications that require fast, real-time data access and can grow with your business needs. Now, let's explore these complex concepts in a hands-on environment!

Lab: Monitor e-sports chat with Streamlit

The new e-sports game the Galactic Grand Prix supports in-game chats where players can communicate with teammates. Occasionally, there is unsportsmanlike conduct within these chats and you have been tasked with creating a solution for moderators to monitor and take action according to the terms of the end user license agreement.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
Bigtable: The solution for operational data

Throughout this course you've followed high-speed telemetry data from the Galactic Grand Prix. You built a pipeline that ingested that data with Pub/Sub, transformed it in real-time with Dataflow, and performed powerful, large-scale analytics with BigQuery. You just saw how to run complex, ad-hoc queries to analyze historical race performance, but what if you want to serve that data back to the game in real-time? How do you power the live leaderboards that fans are watching?

For these operational workloads that demand millions of lookups with single-digit millisecond latency we turn to the final main component of our streaming architecture: Bigtable, Google Cloud's fully managed, petabyte-scale NoSQL database service. This is where your data will land so that it's ready to be served instantly and at scale, driving the real-time applications that make the Galactic Grand Prix possible.

This image highlights Bigtable, the focus of this section, as well as where you are within the streaming data pipeline journey.

When working with streaming data on Google Cloud, a common question often arises: BigQuery or Bigtable. While both services can handle immense volumes of data, they are designed for different use cases and data access patterns. This section will help you understand when and how to use Bigtable, especially for application serving and real-time operations. This video provides a high-level overview of what each service is designed for, their core differences, and when to use them, specifically within the context of a fictional e-sports game.

Click the play button to watch the video.

Play video

Bigtable features

The table below provides a clear comparison of both products and their features, further clarifying their distinct roles inside a streaming data pipeline.

Feature

	

Bigtable

	

BigQuery




Data structure

	

Unstructured. Optimized for NoSQL queries but supports GoogleSQL. It is a key-value and wide-column database designed for high throughput, low-latency workloads. It offers a flexible schema that adapts to evolving data needs.

	

Structured. Optimized for SQL queries but supports flexible, semi-structured data formats. It is a serverless data platform designed for petabyte-scale analytics. It supports a flexible schema using nested and repeated fields.




Deployment scope

	

Global. Ready for application serving. It supports topologies from a single zone up to eight regions. Multi-region, multi-primary deployments bring data closer to customers for best latencies.

	

Regional. Ready for analytics. Streaming performance in US, EU multi-regions is 500k rows per second per table (or 1M per second if deduplication is disabled in the US region).




Latency and throughput

	

Milliseconds for NoSQL queries over large datasets. It is a low-latency NoSQL database, ideal for latency-sensitive workloads like personalization, clickstream, IoT, and ML model training. It supports millions of reads per second (RPS) and predictable single-digit millisecond latency.

	

Seconds for interactive SQL queries over large datasets (petabytes). Offers near-real-time insights. Streaming insert performance is 500k rows per second per table in US/EU multi-regions (or 1M/sec with no dedupe in US region).




Primary use cases

	

Real-time application serving

IoT and time series data

Machine learning workloads (online - serving prediction)

Data integration

	

Real-time analytics

Data warehousing + business intelligence

Machine learning workloads (offline - training models and pre-processing)

Geospatial analysis




Scalability

	

Infinitely scalable with no limits on horizontal scalability. Decouples compute from storage. Automatically scales resources to adapt to server traffic and is optimized for high-throughput, low-latency application workloads. Its throughput scales linearly with the number of nodes, which can be adjusted to control Queries Per Second (QPS).

	

Serverless and designed for petabyte-scale analytics. Decouples compute from storage. Automatically manages and scales compute resources to meet query demands, allowing you to pay only for the storage you use and the queries you run, not for idle resources.

Bigtable: The big picture

This image shows a real-time architecture on Google Cloud, with interactions between Pub/Sub, Dataflow, Bigtable, BigQuery, and Data Studio.

Beyond the comparison, let's consider the Galactic Grand Prix pipeline where Pub/Sub handles data movement, Dataflow provides real-time processing, and BigQuery manages massive amounts of analytics.

In this ecosystem, Bigtable provides the real-time serving layer for the analytics that BigQuery is storing. Bigtable acts as the low-latency analytics database, BigQuery serves as the enterprise data platform, and Data Studio visualizes insights by creating dashboards that query BigQuery - combining real-time streaming data from Bigtable with other business data.

Click to zoom the image.

Big table: Data schema

The reference architecture above establishes a complete data pipeline from raw event capture to interactive dashboards, enabling a deep dive into how a core component like Bigtable handles the data it receives. To ensure Bigtable handles that data efficiently, it is crucial to understand the principles of schema design.

This next video provides an introduction to Bigtable's data schema.

Take a look at how it achieves speed through  simplicity, GoogleSQL, and continuous materialized views.

Play video

Schema design: Speed through simplicity

Bigtable's low-latency, high-throughput linear scalability is a direct result of its architecture. It prioritizes massive scale over strict ACID semantics, using a simple data model to optimize performance. Throughput, measured in Queries Per Second (QPS), scales proportionally with the number of nodes, making it ideal for internet-scale workloads with unpredictable traffic spikes.

The image on the left highlights how Bigtable is consistently in the 99th percentile for read and write latency.

The image on the right shows some of the numbers that are possible, and how Bigtable provides massive throughput with performance scaling linearly into the thousands of nodes. For example, a 100-node cluster can handle 1 million queries per second (or QPS). As we just heard, this linear scalability makes Bigtable cost-effective for spiky workloads, as you can add or remove nodes in seconds and they become fully balanced within minutes.

For more information on Bigtable schema design, check out the official documentation
(opens in a new tab)
 for best practices.

Moving data between BigQuery and Bigtable

A central challenge in moving your data between BigQuery and Bigtable is converting the structured data into Bigtable's wide column format. This quick demo highlights an effective row key design that combines columns from your BigQuery table that are most frequently used for lookups in WHERE clauses. This approach ensures that the row key, which serves as one of Bigtable's main indexes, is optimized to support your most common queries and access patterns.

Click the play button to watch the video.

Play video

Common use cases

Having this overall data schema and flow in mind, and with a clear understanding of Bigtable features, let's take a look at some common Bigtable use cases.  

Click each tab to learn more about the use cases.

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

In this use case, Bigtable acts as the operational application database. Insights from real-time data, processed by BigQuery continuous queries, are sent to Bigtable to be used for real-time application serving. This flow of data from the analytics platform back to the operational database showcases the reverse ETL pattern you learned about earlier.

Moving data to and from Bigtable with Dataflow

So you know why Bigtable is the ideal database for these demanding, real-time applications. The next logical question is, "How do I build the pipelines to get my data there?"

While you can always write a pipeline from scratch, Dataflow provides a much more streamlined and powerful approach using templates. These templates are designed to simplify data ingestion, making it easy to feed your Bigtable instances at scale. Dataflow has two templates for Bigtable that process data continuously: Bigtable change streams to BigQuery, and Bigtable change streams to Pub/Sub.

The following video introduces you to using templates in order to package Dataflow pipelines for deployment, making it easier to perform common data processing tasks between Bigtable and other services without needing to write or manage code.

Click the play button to watch the video.

Play video

Monitoring and performance

While templates streamline common tasks, ensuring your pipelines perform optimally requires dedicated monitoring. Next, you'll learn about some key strategies for monitoring Bigtable and diagnosing performance issues.

Click the play button to watch the video.

Play video

Troubleshooting

If you think that Bigtable is acting as a performance bottleneck for your application, there are a variety of troubleshooting steps to try.

Flip each flashcard over to learn more. Use the arrows to navigate to the next or previous card.

1 of 4
1 of 4
Click to flip

Comment out the code that performs Bigtable reads and writes.

Click to flip

If this resolves your performance issues, then you should examine how you are using Bigtable (schema design, connections to Bigtable, etc.). It's likely that your setup is less than optimal. If, on the other hand, the performance issue persists, the issue is probably not related to Bigtable.

From reactive troubleshooting to proactive workload isolation

While the previous sections focused on optimizing performance and troubleshooting existing workloads, a more strategic approach to prevent performance contention is to isolate analytical jobs from your primary application traffic, which can be done using Bigtable Data Boost.

This image illustrates the separation between application traffic and analytical jobs using Bigtable Data Boost.

With Bigtable Data Boost you:

Can run analytics and batch jobs on your production data without impacting the performance of your main cluster.

Use isolated, serverless compute resources that access your data directly from the underlying storage.

Eliminate the need for separate analytical databases and complex ETL pipelines, which simplifies your architecture and reduces costs.

Only pay for the compute resources you use.

Click to zoom the image.

Let's review!

An organization is building a real-time fraud detection system. A machine learning model, trained and deployed on Agent Platform, needs to make a prediction for every incoming financial transaction. To do this, the model must look up historical user behavior patterns and recent transaction characteristics with single-digit millisecond latency. The system must also ingest millions of new transaction events per second.

Which of the following statements accurately describe why Bigtable is an excellent choice to support this Agent Platform-powered system? (Select all that apply)

Bigtable can be used as a low-latency online feature store, serving feature data to the Agent Platform model for real-time predictions.

Bigtable's high write throughput is ideal for ingesting the massive-scale streaming transaction data as it happens.

Bigtable is primarily used for running the complex SQL queries needed to train the fraud detection model in Agent Platform.

Bigtable's horizontal scalability ensures that as the number of users and transactions grows, the system can maintain its low-latency performance for feature lookups.

Agent Platform includes a built-in Bigtable instance, so no separate database setup is required.

SUBMIT


Incorrect
TAKE AGAIN

In this section you learned that Bigtable architecture is designed to handle big workloads efficiently by separating compute and storage, which allows for independent and automatic scaling. This makes Bigtable an ideal solution for applications that require fast, real-time data access and can grow with your business needs. Now, let's explore these complex concepts in a hands-on environment!

Lab: Monitor e-sports chat with Streamlit

The new e-sports game the Galactic Grand Prix supports in-game chats where players can communicate with teammates. Occasionally, there is unsportsmanlike conduct within these chats and you have been tasked with creating a solution for moderators to monitor and take action according to the terms of the end user license agreement.