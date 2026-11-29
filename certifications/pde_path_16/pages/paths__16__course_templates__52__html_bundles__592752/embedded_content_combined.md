## Dataflow: The processing powerhouse

Dataflow: The processing powerhouse

At this point in your streaming data pipeline, you have established an ingestion layer with Pub/Sub that reliably receives every lap completed, gear changed, and collision/incident taken from the Galactic Grand Prix. You have also learned about Managed Service for Apache Kafka and how these two services can work together or independently.

While these tools serve as your high-volume entry point for raw data--complex transformations, aggregations, and sophisticated analytics often require a powerful processing engine to prepare it for the final destination. This is where Dataflow becomes your powerhouse.

Stream data processing

This image highlights that you are within the Dataflow section of building streaming data pipelines.

Dataflow provides a robust and scalable environment for your data pipelines written with the Apache Beam SDK, and manages the entire infrastructure layer so that you can focus on your business logic. Let's take a look at how Dataflow manages your data processing overhead, using the Galactic Grand Prix at times to bring this use case to life.

Complex data arrives from Pub/Sub

A successful Galactic Grand Prix requires more than tracking who wins each race. It also needs to capture JSON payloads from various in-game sensor data sources, streams of fan engagements, and records of the in-game economy. Each of these data types has a different structure and purpose, presenting a challenge for a single pipeline. Below are three components that work together inside the processing portion of the pipeline.

Click each button to expand the 3 components and how they are processed.

JSON payloads (in-game sensor data)
User interaction schemas and dataflow processing
Structured transaction events (in-game economy)

To recap:

•

JSON payloads are about the format of the data.

•

User interaction schemas are about the rules for the data.

•

Structured transaction events are about the context and purpose of the data.

Dataflow processing strategies

Next you'll explore a video that highlights details about the powerful strategies Dataflow uses to transform your data.

Click the play button to watch the video.

Play video

Click each tab to learn more about each Dataflow processing strategy.

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: This method is used to process high volumes of data. Instead of your @beam.DoFn being invoked once for every single game event, the Dataflow runner internally buffers elements into an in-memory collection called a "bundle." Your function is then applied to the entire bundle. For the data, this means that instead of one (key, value) pair, your code might receive a list or iterator of pairs. This dramatically reduces the per-element invocation overhead and CPU context switching, boosting throughput for tasks like simple data-type conversions or filtering, where the per-element logic is not complex.

Understanding these core processes—how Dataflow handles data in bundles, refines results over time, and connects to sinks—is the foundation for appreciating how it solves the most difficult real-world streaming challenges. Now, let's see how these concepts are applied to conquer the specific, high-stakes problems faced during the Galactic Grand Prix.

Using Dataflow to overcome challenges of the Galactic Grand Prix

Click each button to expand the 3 items and learn more.

Latency and ordering
Scalability
Fault tolerance
Data quality and completeness
Predictive analytics and fair play

Now that you understand some of the challenges, we need to address them.

Learn how to address these challenges with windowing, mapping, grouping, and turnkey transformations by watching the video below.

Click the play button to watch the video.

Play video

Click each tab to learn more.

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To show "Total Gold Earned per Team" in a simple, updating bar chart on-screen, you'd use a fixed window. It gives a clear, periodic summary.

Pro tip: For the Galactic Grand Prix, think of windowing as asking "Which part of the game are we analyzing (the last 60 seconds)?" and triggering as asking "How often do we push updated stats to the casters' dashboards?"

At this point we've constructed a complete, robust Dataflow processing pipeline. It's no longer just a concept but a tangible asset designed to turn raw race data into consumable, meaningful insights. Below is an architecture of this robust Dataflow processing pipeline, designed to transform raw race telemetry data into actionable insights for both live dashboards and post-race analysis.

This image shows a Dataflow processing pipeline.

At this point, you know how Dataflow handles the challenges of the Galactic Grand Prix, turning a chaotic flood of events into clean, reliable data. But what if you could use that data to predict the future? What if you could identify a player about to churn, or flag a cheater before they ruin a match?

This is where Dataflow ML extends the processing powerhouse. By integrating machine learning models directly into your pipelines, you can evolve from historical analysis to real-time predictive intelligence. The primary tools for this are transforms. These allow you to run pre-trained ML models as seamlessly as any other step in your Dataflow pipeline.

The following video explains the MLTransform, enrichment transform, and the RunInference API.

Play video

Advanced application: Building a real-time intelligent agent with Dataflow ML

So far, you've used Dataflow as a powerful engine for real-time analytics in the Galactic Grand Prix use case. You calculated lap times, aggregated stats, and ensured data accuracy. But what happens when you move beyond analytics and into the realm of real-time AI and ML? Dataflow isn't just for transforming data, it's also designed to be the backbone of Streaming AI/ML applications. To showcase this, let's pivot from the Grand Prix example to a new use case: a real-time "Intelligent Sales Agent" for a retail business.

This demo highlights how to use Dataflow's turnkey ML transforms to build a sophisticated pipeline that enriches data and makes live predictions with an LLM.

Play video

Now that you've got an understanding of Dataflow, you're going to do a quick review and then apply these concepts in a hands-on lab where you'll gain practical experience with the core components of a building streaming data pipeline on Google Cloud.

Let's review!

Which of the following statements accurately describe the features and characteristics of Dataflow? (Select three)

Dataflow requires users to manually provision and manage a cluster of virtual machines to run their data processing jobs.

It provides a unified programming model, based on the Apache Beam SDK, for processing both batch and streaming data sources with the same code.

It is a serverless, fully managed service that automatically scales worker resources up or down based on the needs of the pipeline.

Dataflow pipelines must be written in the Java programming language.

It offers strong consistency and exactly-once processing semantics to ensure data is neither lost nor duplicated during stream processing.

SUBMIT


Incorrect
TAKE AGAIN

Now, you understand how Dataflow addresses the most difficult challenges in building real-time pipelines. With this in mind, you'll put these concepts into practice in the lab below. There, you will use Apache Beam to build a streaming pipeline that enriches raw sports data with information from Bigtable--a process that is essential for giving you the most accurate and up-to-date data for your applications.

Lab: Use Apache Beam and Bigtable to enrich e-sports downloadable content (DLC) data

In this lab you are a data engineer for Cymbal Gaming, building a new e-sports game called the Galactic Grand Prix which produces real-time data. Here, you are tasked with creating recommendations for downloadable content (or DLC) purchase data using Pub/Sub, Dataflow and Apache Beam, and Bigtable.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
Dataflow: The processing powerhouse

At this point in your streaming data pipeline, you have established an ingestion layer with Pub/Sub that reliably receives every lap completed, gear changed, and collision/incident taken from the Galactic Grand Prix. You have also learned about Managed Service for Apache Kafka and how these two services can work together or independently.

While these tools serve as your high-volume entry point for raw data--complex transformations, aggregations, and sophisticated analytics often require a powerful processing engine to prepare it for the final destination. This is where Dataflow becomes your powerhouse.

Stream data processing

This image highlights that you are within the Dataflow section of building streaming data pipelines.

Dataflow provides a robust and scalable environment for your data pipelines written with the Apache Beam SDK, and manages the entire infrastructure layer so that you can focus on your business logic. Let's take a look at how Dataflow manages your data processing overhead, using the Galactic Grand Prix at times to bring this use case to life.

Complex data arrives from Pub/Sub

A successful Galactic Grand Prix requires more than tracking who wins each race. It also needs to capture JSON payloads from various in-game sensor data sources, streams of fan engagements, and records of the in-game economy. Each of these data types has a different structure and purpose, presenting a challenge for a single pipeline. Below are three components that work together inside the processing portion of the pipeline.

Click each button to expand the 3 components and how they are processed.

JSON payloads (in-game sensor data)
User interaction schemas and dataflow processing
Structured transaction events (in-game economy)

To recap:

•

JSON payloads are about the format of the data.

•

User interaction schemas are about the rules for the data.

•

Structured transaction events are about the context and purpose of the data.

Dataflow processing strategies

Next you'll explore a video that highlights details about the powerful strategies Dataflow uses to transform your data.

Click the play button to watch the video.

Play video

Click each tab to learn more about each Dataflow processing strategy.

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: This method is used to process high volumes of data. Instead of your @beam.DoFn being invoked once for every single game event, the Dataflow runner internally buffers elements into an in-memory collection called a "bundle." Your function is then applied to the entire bundle. For the data, this means that instead of one (key, value) pair, your code might receive a list or iterator of pairs. This dramatically reduces the per-element invocation overhead and CPU context switching, boosting throughput for tasks like simple data-type conversions or filtering, where the per-element logic is not complex.

Understanding these core processes—how Dataflow handles data in bundles, refines results over time, and connects to sinks—is the foundation for appreciating how it solves the most difficult real-world streaming challenges. Now, let's see how these concepts are applied to conquer the specific, high-stakes problems faced during the Galactic Grand Prix.

Using Dataflow to overcome challenges of the Galactic Grand Prix

Click each button to expand the 3 items and learn more.

Latency and ordering
Scalability
Fault tolerance
Data quality and completeness
Predictive analytics and fair play

Now that you understand some of the challenges, we need to address them.

Learn how to address these challenges with windowing, mapping, grouping, and turnkey transformations by watching the video below.

Click the play button to watch the video.

Play video

Click each tab to learn more.

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To show "Total Gold Earned per Team" in a simple, updating bar chart on-screen, you'd use a fixed window. It gives a clear, periodic summary.

Pro tip: For the Galactic Grand Prix, think of windowing as asking "Which part of the game are we analyzing (the last 60 seconds)?" and triggering as asking "How often do we push updated stats to the casters' dashboards?"

At this point we've constructed a complete, robust Dataflow processing pipeline. It's no longer just a concept but a tangible asset designed to turn raw race data into consumable, meaningful insights. Below is an architecture of this robust Dataflow processing pipeline, designed to transform raw race telemetry data into actionable insights for both live dashboards and post-race analysis.

This image shows a Dataflow processing pipeline.

At this point, you know how Dataflow handles the challenges of the Galactic Grand Prix, turning a chaotic flood of events into clean, reliable data. But what if you could use that data to predict the future? What if you could identify a player about to churn, or flag a cheater before they ruin a match?

This is where Dataflow ML extends the processing powerhouse. By integrating machine learning models directly into your pipelines, you can evolve from historical analysis to real-time predictive intelligence. The primary tools for this are transforms. These allow you to run pre-trained ML models as seamlessly as any other step in your Dataflow pipeline.

The following video explains the MLTransform, enrichment transform, and the RunInference API.

Play video

Advanced application: Building a real-time intelligent agent with Dataflow ML

So far, you've used Dataflow as a powerful engine for real-time analytics in the Galactic Grand Prix use case. You calculated lap times, aggregated stats, and ensured data accuracy. But what happens when you move beyond analytics and into the realm of real-time AI and ML? Dataflow isn't just for transforming data, it's also designed to be the backbone of Streaming AI/ML applications. To showcase this, let's pivot from the Grand Prix example to a new use case: a real-time "Intelligent Sales Agent" for a retail business.

This demo highlights how to use Dataflow's turnkey ML transforms to build a sophisticated pipeline that enriches data and makes live predictions with an LLM.

Play video

Now that you've got an understanding of Dataflow, you're going to do a quick review and then apply these concepts in a hands-on lab where you'll gain practical experience with the core components of a building streaming data pipeline on Google Cloud.

Let's review!

Which of the following statements accurately describe the features and characteristics of Dataflow? (Select three)

Dataflow requires users to manually provision and manage a cluster of virtual machines to run their data processing jobs.

It provides a unified programming model, based on the Apache Beam SDK, for processing both batch and streaming data sources with the same code.

It is a serverless, fully managed service that automatically scales worker resources up or down based on the needs of the pipeline.

Dataflow pipelines must be written in the Java programming language.

It offers strong consistency and exactly-once processing semantics to ensure data is neither lost nor duplicated during stream processing.

SUBMIT


Incorrect
TAKE AGAIN

Now, you understand how Dataflow addresses the most difficult challenges in building real-time pipelines. With this in mind, you'll put these concepts into practice in the lab below. There, you will use Apache Beam to build a streaming pipeline that enriches raw sports data with information from Bigtable--a process that is essential for giving you the most accurate and up-to-date data for your applications.

Lab: Use Apache Beam and Bigtable to enrich e-sports downloadable content (DLC) data

In this lab you are a data engineer for Cymbal Gaming, building a new e-sports game called the Galactic Grand Prix which produces real-time data. Here, you are tasked with creating recommendations for downloadable content (or DLC) purchase data using Pub/Sub, Dataflow and Apache Beam, and Bigtable.