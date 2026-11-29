# Dataflow: The processing powerhouse

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `html_bundle_592752` (kind: `html_bundle`, order: 7)
- Chunks: 25 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752

## [page] Product deep dives - Dataflow: The processing powerhouse | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `0223d9e0413ec60c` | Provenance: `extracted_page`

# Product deep dives - Dataflow: The processing powerhouse | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `6d067795a014f10b` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `ac3852e5686c5a39` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `448c86aa00d8fe07` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `5f7f3398a60214b6` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `772f5d78e72c11c5` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `e0833d5bb962a6cf` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `feedae4449d012f0` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `f66a0d42c6b5e018` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `ff308b26ff08d01e` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `46b44a8623b5cdcf` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `218d3d18340feb7b` | Provenance: `visible_rise_state_not_full_coverage`

# Dataflow: The processing powerhouse

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
Identificador Rise: `L-EsZgutRUexQO3UWqjAXoDHVc2ows6G`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmd6fgfkl001y07d492ahbkez`

At this point in your streaming data pipeline, you have established an ingestion layer with Pub/Sub that reliably receives every lap completed, gear changed, and collision/incident taken from the Galactic Grand Prix. You have also learned about Managed Service for Apache Kafka and how these two services can work together or independently.

While these tools serve as your high-volume entry point for raw data--complex transformations, aggregations, and sophisticated analytics often require a powerful processing engine to prepare it for the final destination. This is where Dataflow becomes your powerhouse.

## Bloque `cmfhduj5l004f07gofv1h0ldv`

Stream data processing

## Bloque `cmf2muedl04o007l8146vbjdz`

This image highlights that you are within the Dataflow section of building streaming data pipelines.

## Bloque `cmf2mumra003n07gkg7u11tk1`

Dataflow provides a robust and scalable environment for your data pipelines written with the Apache Beam SDK, and manages the entire infrastructure layer so that you can focus on your business logic. Let's take a look at how Dataflow manages your data processing overhead, using the Galactic Grand Prix at times to bring this use case to life.

## Bloque `cmdno64az002x07fh4prsgbs2`

Complex data arrives from Pub/Sub

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `a3aa4fb19d808238` | Provenance: `visible_rise_state_not_full_coverage`

A successful Galactic Grand Prix requires more than tracking who wins each race. It also needs to capture JSON payloads from various in-game sensor data sources, streams of fan engagements, and records of the in-game economy. Each of these data types has a different structure and purpose, presenting a challenge for a single pipeline. Below are three components that work together inside the processing portion of the pipeline.

## Bloque `cmdox5krz02vo08p09tdt1urk`

Click each button to expand the 3 components and how they are processed.

## Bloque `cmdox5krz02vp08p09c6u2q3z`

JSON payloads (in-game sensor data)
User interaction schemas and dataflow processing
Structured transaction events (in-game economy)

### Estado visible: JSON payloads (in-game sensor data)

JSON payloads (in-game sensor data)

What it is: These are raw, often unstructured events from sources like player interactions. For example, every player's console or PC is a sensor that generates data in the form of JSON objects. These get published to a Pub/Sub topic, which carry that raw user interaction data into Dataflow.

Data structure: Each message is a key-value payload, for example { "event_id": "a1-b2", "player_id": "p-789", "event_timestamp": "2024-09-15T14:32:15.123Z", "event_type": "SPELL_CAST", "details": {"spell_id": "s-fireball", "target_id": "p-456"} }.

Dataflow processing: Your first step in Dataflow is a "parallel do" or ParDo transform to parse this JSON string, extract the event_timestamp to use for event-time processing, and transform it into a Beam Row or a custom Python object for type-safe access downstream.

User interaction schemas and dataflow processing
Structured transaction events (in-game economy)

### Estado visible: User interaction schemas and dataflow processing

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `568d474d73d5c406` | Provenance: `visible_rise_state_not_full_coverage`

JSON payloads (in-game sensor data)
User interaction schemas and dataflow processing

What it is: While the JSON payload is the actual data, a user interaction schema is the blueprint for what that data should look like. It provides the structure and data types for the JSON objects, ensuring data quality and consistency.

Dataflow processing: Since Dataflow subscribes to the Pub/Sub topic, it ingests the raw JSON strings. The first step in Dataflow is to deserialize the data. A ParDo transform is used to parse the JSON string, convert it back into a structured object, and extract fields like the event_timestamp for event-time processing. This process converts the raw data into a structured PCollection (like a Beam Row or a custom Python object) that can be efficiently processed downstream.

Other serialization options: For high-volume streaming, a serialization framework like Protobuf or Avro can be used. These frameworks use a pre-defined schema to serialize data into a highly compact, binary format before it's sent to a Pub/Sub or Managed Service for Apache Kafka topic. When the data reaches Dataflow, a custom decoder or a built-in Beam SchemaTransform deserializes the binary records.

Structured transaction events (in-game economy)

### Estado visible: Structured transaction events (in-game economy)

JSON payloads (in-game sensor data)
User interaction schemas and dataflow processing
Structured transaction events (in-game economy)

What it is: These represent "clean" data that often needs to be enriched, rather than parsed. By joining this type of data with other data sources, you can add context and value. This data often comes from a separate source like a game's internal ledger, for instance, in-game purchases from the Galactic Grand Prix's transaction ledger.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `53ab8decf864154e` | Provenance: `visible_rise_state_not_full_coverage`

Data structure: This is highly structured data, often { "transaction_id": "t-abc", "player_id": "p-789", "item_id": "i-sword", "gold_spent": 150 }.

Dataflow processing: The primary task here is enrichment. This involves joining a field like "item_id" with an input from a service like Cloud Storage to add more detailed metadata (like an item category or power level) to the stream. This process enhances the data's value for downstream analysis.

## Bloque `cmf317qe3001h07cx86p5fdet`

To recap:

## Bloque `cmf317i0v00sv06mieeik5whv`

•

JSON payloads are about the format of the data.

•

User interaction schemas are about the rules for the data.

•

Structured transaction events are about the context and purpose of the data.

## Bloque `cmf32kf15001w07eo8olc7d40`

Dataflow processing strategies

Next you'll explore a video that highlights details about the powerful strategies Dataflow uses to transform your data.

## Bloque `cmf32jz8y015407mmf2aj9z7e`

Click the play button to watch the video.

## Bloque `cmf32jz8y015507mm7vnncavk`

Play video

This video explores the strategies that Dataflow uses to transform your data.

## Bloque `cmd6gvbfg01fl07hm78atatmf`

Click each tab to learn more about each Dataflow processing strategy.

## Bloque `cmd6gvbfg01fm07hm14g0bdn7`

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `d5f2f60870330062` | Provenance: `visible_rise_state_not_full_coverage`

What's Happening: This method is used to process high volumes of data. Instead of your @beam.DoFn being invoked once for every single game event, the Dataflow runner internally buffers elements into an in-memory collection called a "bundle." Your function is then applied to the entire bundle. For the data, this means that instead of one (key, value) pair, your code might receive a list or iterator of pairs. This dramatically reduces the per-element invocation overhead and CPU context switching, boosting throughput for tasks like simple data-type conversions or filtering, where the per-element logic is not complex.

### Estado visible: WINDOWS AND TRIGGERS

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: This method is for handling out-of-order data. It is a multi-stage process for a single specific window.

Initial Firing: The trigger fires (for example, based on EVENT TIMESTAMP), and your CombineFn (like a Mean or Sum) processes all data currently held in the window's state. The result is emitted to the output PCollection.

Late Data Arrives: A late event for that same window arrives.

Accumulation mode (discarding): In this mode, once a trigger fires and a result is emitted, the processed data for that window is discarded. The next time the trigger fires, it will only process and emit a result based on any new elements that have arrived since the last firing. This is used for use cases that require independent, periodic snapshots of data, not a continually refined result.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `812d42a64345606e` | Provenance: `visible_rise_state_not_full_coverage`

Accumulation mode (accumulation): Because the trigger is configured for late firings and the accumulation mode is set to ACCUMULATING, the CombineFn is invoked again. Crucially, it merges the existing state (the previous result) with the new late data. It then emits a new, updated result to the output PCollection. Downstream, a sink like BigQuery can be configured to use this new result to UPDATE or INSERT the row, ensuring the final analytics are correct.

### Estado visible: PARALLEL PROCESSING

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: This method is used to process high volumes of data. Instead of your @beam.DoFn being invoked once for every single game event, the Dataflow runner internally buffers elements into an in-memory collection called a "bundle." Your function is then applied to the entire bundle. For the data, this means that instead of one (key, value) pair, your code might receive a list or iterator of pairs. This dramatically reduces the per-element invocation overhead and CPU context switching, boosting throughput for tasks like simple data-type conversions or filtering, where the per-element logic is not complex.

### Estado visible: DATASINKS

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: A sink is the final PTransform that writes your processed PCollection to an external system.

To BigQuery: The WriteToBigQuery transform serializes each element of your PCollection into a protobuf format and uses the high-throughput BigQuery Storage Write API to stream the records into a BigQuery table. This bypasses the slower, quota-limited legacy insertion methods.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `d5e262b3eea436ef` | Provenance: `visible_rise_state_not_full_coverage`

To Bigtable: The WriteToBigtable transform converts each element into a DirectRow mutation object. For each element, you specify the row_key (e.g., the player_id), column family, column qualifier, and value. Dataflow then efficiently batches these mutations and writes them to the correct Bigtable tablet servers, optimized for low-latency writes.

### Estado visible: PARALLEL PROCESSING

PARALLEL PROCESSING
WINDOWS AND TRIGGERS
DATASINKS

What's Happening: This method is used to process high volumes of data. Instead of your @beam.DoFn being invoked once for every single game event, the Dataflow runner internally buffers elements into an in-memory collection called a "bundle." Your function is then applied to the entire bundle. For the data, this means that instead of one (key, value) pair, your code might receive a list or iterator of pairs. This dramatically reduces the per-element invocation overhead and CPU context switching, boosting throughput for tasks like simple data-type conversions or filtering, where the per-element logic is not complex.

## Bloque `cmdozv4c40081078t1b5ueb46`

Understanding these core processes—how Dataflow handles data in bundles, refines results over time, and connects to sinks—is the foundation for appreciating how it solves the most difficult real-world streaming challenges. Now, let's see how these concepts are applied to conquer the specific, high-stakes problems faced during the Galactic Grand Prix.

## Bloque `cmdozxcdx007m06az9jgb1fcm`

Using Dataflow to overcome challenges of the Galactic Grand Prix

## Bloque `cmdp002ej03zd07pc2yzd3oq2`

Click each button to expand the 3 items and learn more.

## Bloque `cmdp002ej03ze07pcaoxk47ka`

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `e4450009e0758f62` | Provenance: `visible_rise_state_not_full_coverage`

Latency and ordering
Scalability
Fault tolerance
Data quality and completeness
Predictive analytics and fair play

### Estado visible: Latency and ordering

Latency and ordering

Challenge: Player events from servers in different continents arrive out of order.

Dataflow's solution: Dataflow processes data in event time, not arrival time. Its watermark system acts as a shared "game clock," allowing it to understand the true sequence of events.

Scalability
Fault tolerance
Data quality and completeness
Predictive analytics and fair play

### Estado visible: Scalability

Latency and ordering
Scalability

Challenge: A surprise comeback in a key match causes viewership and event traffic to surge 10x.

Dataflow's solution: Dataflow is serverless and autoscales automatically, spinning up and down workers as needed based on the throughput and complexity of your pipelines.

Fault tolerance
Data quality and completeness
Predictive analytics and fair play

### Estado visible: Fault tolerance

Latency and ordering
Scalability
Fault tolerance

Challenge: A worker node processing a critical anti-cheat analysis pipeline fails.

Dataflow's solution: Dataflow provides the streaming engine backend, which provides a persistent state to make sure data is not lost or duplicated. It also redirects tasks to replacement workers.

Data quality and completeness
Predictive analytics and fair play

### Estado visible: Data quality and completeness

Latency and ordering
Scalability
Fault tolerance
Data quality and completeness

Challenge: In the final lap, two problems arise: a car's sensor sends a corrupted speed reading, and the winner's "finish line" event is delayed by network lag. You can't let a bad record crash the live dashboard, and you can't declare the wrong winner.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `7e1b6c97857983ee` | Provenance: `visible_rise_state_not_full_coverage`

Dataflow's solution: Dataflow handles both. For quality, a dead-letter pattern in your Beam code instantly isolates the bad sensor data for debugging while the main pipeline continues uninterrupted. For completeness, watermarks, triggers, and allowed lateness act as your photo-finish toolkit. A provisional lap time is shown instantly. Then, withAllowedLateness keeps the time window open just long enough for the delayed data to arrive, allowing a late trigger to fire and push the official, corrected result to the leaderboard ensuring both speed and accuracy.

Predictive analytics and fair play

### Estado visible: Predictive analytics and fair play

Latency and ordering
Scalability
Fault tolerance
Data quality and completeness
Predictive analytics and fair play

Challenge: A new, subtle cheat is giving some players an unfair advantage. It’s impossible to spot manually in the millions of events per second. You need to detect and act on this behavior in real-time.
Dataflow's solution: Dataflow ML can deploy a pre-trained anomaly detection model directly into the pipeline.

Real-time Inference: After parsing the raw event data, you add a RunInference transform. This transform feeds each player's stream of actions (e.g., aiming speed, resource collection rates) into a PyTorch or TensorFlow model trained to distinguish between human and bot-like behavior.

Immediate Action: If the model flags a player's actions as highly anomalous, the pipeline can automatically send that player's data to a separate BigQuery table for moderator review and trigger a real-time alert. This turns your data pipeline into an active defense system.

## Bloque `cmf250tcs09p107ix0jm70ieu`

Now that you understand some of the challenges, we need to address them.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `fc391aaae14f4b8d` | Provenance: `visible_rise_state_not_full_coverage`

Learn how to address these challenges with windowing, mapping, grouping, and turnkey transformations by watching the video below.

Click the play button to watch the video.

## Bloque `cmf250tcs09p207ix8pazaegp`

Play video

This video explains the concepts of windowing, mapping, grouping, and turnkey transformations.

## Bloque `cmdp0umgp009006gi6nss2jpr`

Click each tab to learn more.

## Bloque `cmdp0umgp009106gi3wye2sw5`

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To show "Total Gold Earned per Team" in a simple, updating bar chart on-screen, you'd use a fixed window. It gives a clear, periodic summary.

### Estado visible: SLIDING WINDOWS (HOPPING)

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To show a player's "Actions Per Minute" (APM) as a rolling average over the last 3 minutes, updated every 15 seconds. This gives casters a smooth, up-to-date metric on player intensity.

### Estado visible: FIXED WINDOWS (TUMBLING)

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To show "Total Gold Earned per Team" in a simple, updating bar chart on-screen, you'd use a fixed window. It gives a clear, periodic summary.

### Estado visible: SESSION WINDOWS

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

Use case: To automatically identify when a player has disconnected or gone AFK (Away From Keyboard). A session window groups all of a player's actions until a gap of inactivity (for instance 2 minutes) occurs, which can then trigger an alert.

### Estado visible: FIXED WINDOWS (TUMBLING)

FIXED WINDOWS (TUMBLING)
SLIDING WINDOWS (HOPPING)
SESSION WINDOWS

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `6530495dd7bd254b` | Provenance: `visible_rise_state_not_full_coverage`

Use case: To show "Total Gold Earned per Team" in a simple, updating bar chart on-screen, you'd use a fixed window. It gives a clear, periodic summary.

## Bloque `cmf4ahmb2000707en5pik1k6j`

Pro tip: For the Galactic Grand Prix, think of windowing as asking "Which part of the game are we analyzing (the last 60 seconds)?" and triggering as asking "How often do we push updated stats to the casters' dashboards?"

## Bloque `cmdp1vexx000d07eu9l0860ww`

At this point we've constructed a complete, robust Dataflow processing pipeline. It's no longer just a concept but a tangible asset designed to turn raw race data into consumable, meaningful insights. Below is an architecture of this robust Dataflow processing pipeline, designed to transform raw race telemetry data into actionable insights for both live dashboards and post-race analysis.

## Bloque `cmdp1vcca005507ht53g4biaw`

This image shows a Dataflow processing pipeline.

## Bloque `cmdp0a5yi009o07a6egfia4qo`

At this point, you know how Dataflow handles the challenges of the Galactic Grand Prix, turning a chaotic flood of events into clean, reliable data. But what if you could use that data to predict the future? What if you could identify a player about to churn, or flag a cheater before they ruin a match?

This is where Dataflow ML extends the processing powerhouse. By integrating machine learning models directly into your pipelines, you can evolve from historical analysis to real-time predictive intelligence. The primary tools for this are transforms. These allow you to run pre-trained ML models as seamlessly as any other step in your Dataflow pipeline.

The following video explains the MLTransform, enrichment transform, and the RunInference API.

## Bloque `cmelpfkcq00nu07mj50dp6rq7`

Play video

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `59089dbf10c888d7` | Provenance: `visible_rise_state_not_full_coverage`

This video explains some of the key components you need to know in order to understand before exploring continuous processing with Dataflow.

## Bloque `cmeloyk3s001607d66u670zmh`

Advanced application: Building a real-time intelligent agent with Dataflow ML

So far, you've used Dataflow as a powerful engine for real-time analytics in the Galactic Grand Prix use case. You calculated lap times, aggregated stats, and ensured data accuracy. But what happens when you move beyond analytics and into the realm of real-time AI and ML? Dataflow isn't just for transforming data, it's also designed to be the backbone of Streaming AI/ML applications. To showcase this, let's pivot from the Grand Prix example to a new use case: a real-time "Intelligent Sales Agent" for a retail business.

## Bloque `cmflk0bgi005r078y8vutc6no`

This demo highlights how to use Dataflow's turnkey ML transforms to build a sophisticated pipeline that enriches data and makes live predictions with an LLM.

## Bloque `cmf34gawe01ig06mi0yc543y5`

Play video

This demo explores a Dataflow pipeline that generates predictions based on real-time sales data.

## Bloque `cmfx0pwpt001u07dt1iz67tze`

Now that you've got an understanding of Dataflow, you're going to do a quick review and then apply these concepts in a hands-on lab where you'll gain practical experience with the core components of a building streaming data pipeline on Google Cloud.

## Bloque `cmfvfmv1n002o07era8ao8qbn`

Let's review!

## Bloque `cmfvfn2h102pn347h8pnx4sd0`

Which of the following statements accurately describe the features and characteristics of Dataflow? (Select three)

Dataflow requires users to manually provision and manage a cluster of virtual machines to run their data processing jobs.

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `e5e526c73b5aa9d9` | Provenance: `visible_rise_state_not_full_coverage`

It provides a unified programming model, based on the Apache Beam SDK, for processing both batch and streaming data sources with the same code.

It is a serverless, fully managed service that automatically scales worker resources up or down based on the needs of the pipeline.

Dataflow pipelines must be written in the Java programming language.

It offers strong consistency and exactly-once processing semantics to ensure data is neither lost nor duplicated during stream processing.

SUBMIT

Incorrect
TAKE AGAIN

## Bloque `cmf3j36r600b007etdjjh4lwt`

Now, you understand how Dataflow addresses the most difficult challenges in building real-time pipelines. With this in mind, you'll put these concepts into practice in the lab below. There, you will use Apache Beam to build a streaming pipeline that enriches raw sports data with information from Bigtable--a process that is essential for giving you the most accurate and up-to-date data for your applications.

## Bloque `cmf353z0p003r08fa89vte53c`

Lab: Use Apache Beam and Bigtable to enrich e-sports downloadable content (DLC) data

In this lab you are a data engineer for Cymbal Gaming, building a new e-sports game called the Galactic Grand Prix which produces real-time data. Here, you are tasked with creating recommendations for downloadable content (or DLC) purchase data using Pub/Sub, Dataflow and Apache Beam, and Bigtable.

## Bloque `cmfvn9w55007308c354rc4w8y`

*(sin texto visible)*

Imagen visible: `images/82f87cb7bd44c45e.jpg`
Descripción:

Imagen visible: `images/710749f1104933e7.jpg`
Descripción:

Imagen visible: `images/a1f5542aca958b0b.jpg`
Descripción:

Imagen visible: `images/32d262bff14879c9.jpg`
Descripción:

Imagen visible: `images/e111845b173348a8.jpg`
Descripción:

## [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `94eea47bb37b4774` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/de38146c439b879e.jpg`
Descripción:

Imagen visible: `images/2c79873dd35c032e.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

