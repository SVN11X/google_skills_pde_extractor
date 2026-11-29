# 06. Build Streaming Data Pipelines on Google Cloud

- Path: `16` | Module ID: `course_templates_52`
- Submodules: 18 | Total chunks: 238

## Tabla de contenidos

- 00. Build Streaming Data Pipelines on Google Cloud (`overview`, 1 chunks)
- 01. What's in it for me? (`html_bundle`, 11 chunks)
- 02. The power of streaming data pipelines with Google Cloud products (`html_bundle`, 18 chunks)
- 03. Understanding the products (`html_bundle`, 3 chunks)
- 04. Architectural considerations for Pub/Sub and Managed Service for Apache Kafka (`html_bundle`, 34 chunks)
- 05. Stream data with pipelines - Esports Use case (`lab`, 18 chunks)
- 06. Quiz 1: Pub/Sub and Managed Service for Apache Kafka (`quiz`, 1 chunks)
- 07. Dataflow: The processing powerhouse (`html_bundle`, 25 chunks)
- 08. Use Apache Beam and Bigtable to Enrich esports DLC Data (`lab`, 9 chunks)
- 09. Quiz 2: Dataflow (`quiz`, 1 chunks)
- 10. BigQuery: The analytical engine (`html_bundle`, 36 chunks)
- 11. Stream E-sports Data with Pub/Sub and BigQuery (`lab`, 14 chunks)
- 12. Quiz 3: BigQuery (`quiz`, 1 chunks)
- 13. Bigtable: The solution for operational data (`html_bundle`, 30 chunks)
- 14. Monitor E-sports Chat with Streamlit (`lab`, 22 chunks)
- 15. Quiz 4: Bigtable (`quiz`, 1 chunks)
- 16. What did I walk away with? (`html_bundle`, 12 chunks)
- 99. Progress (`badge`, 1 chunks)

## 00. Build Streaming Data Pipelines on Google Cloud (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/52

### [page] Build Streaming Data Pipelines on Google Cloud
Source: https://www.skills.google/paths/16/course_templates/52
ID: `610ab004204aed35` | Provenance: `extracted_page`

# Build Streaming Data Pipelines on Google Cloud

Origen: https://www.skills.google/paths/16/course_templates/52

Course

# Build Streaming Data Pipelines on Google Cloud

4 hours 15 minutes

Intermediate

Updated 12 months ago

Start

141

In this course you will get hands-on in order to work through real-world challenges faced when building streaming data pipelines. The primary focus is on managing continuous, unbounded data with Google Cloud products.

Earn a badge today!

## 01. What's in it for me? (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746

### [page] Course introduction - What's in it for me? | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `f737bdf0841d0172` | Provenance: `extracted_page`

# Course introduction - What's in it for me? | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `ce770805b96247a9` | Provenance: `recovered_local_resource`

## What's in it for me?

What's in it for me?

In this course you will explore how to successfully build streaming data pipelines in order to solve a real business problem using Google Cloud products. You will learn about various different pipeline architectures and the building blocks that enable them from expert presentations and demonstrations, and then apply that knowledge to a real-world use case.

Click the play button to watch the video.

Play video

By the end of this course, you will be able to:

✓   Ingest and manage streaming data using powerful messaging services like Pub/Sub and Managed Service for Apache Kafka.

✓   Build and deploy scalable streaming data pipelines with Dataflow and it's underlying Apache Beam framework.

✓   Implement effective streaming data solutions for both real-time analytics and application serving with BigQuery and Bigtable.

The use case

About the company

Cymbal Gaming is a pioneering force in real-time data orchestration for the high-stakes world of competitive gaming. Unlike traditional data platforms, Cymbal Gaming specializes in developing and deploying ultra-low-latency streaming data pipelines specifically designed to capture, process, and analyze the immense torrent of data generated during live e-sports events and fast-paced player-vs-player gaming. Their platform is engineered to handle billions of real-time events per second from player actions, player-to-player interactions, and in-game statistics, to audience engagement metrics and broadcast telemetry.

Your role

### [recovered_html_bundle] html_bundle: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `2b5471b0d470ae8f` | Provenance: `recovered_local_resource`

At Cymbal Gaming you aren't just a streaming data engineer, you're the visionary architect responsible for crafting real-time insights that directly fuel the high-stakes world of e-sports live races and heads-up game play. Your team's mission is to support the globally beloved sensation, the "Galactic Grand Prix". To do this, you need to design robust pipelines that must be capable of ingesting terabytes of live simulator data, scale secure, low-latency infrastructure across continents, and transform raw output into actionable intelligence—all in real time.

Cymbal Gaming's Galactic Grand Prix

This video introduces the core use case for this course: Cymbal Gaming, the fictional data engineering company that designs and implements streaming data pipelines. You'll explore their partnership with the Galactic Grand Prix, a global gaming sensation. Through this collaboration, you'll learn how to build real-time data solutions that power both large-scale live tournaments and individual heads-up game play, ensuring a seamless and responsive experience for competitors and spectators alike.

Click the play button to watch the video.

Play video

The challenge

This image represents an abstraction of fast-paced real-time data.

In the fast-paced world of e-sports, data needs to be acted upon instantly. Traditional batch processing where data is collected and processed in large chunks at set intervals isn't ideal. Every millisecond counts as the platform needs to handle billions of live events per second, from player-to-player actions and live in-game statistics to audience engagement metrics and broadcast telemetry.

Click each button to learn more about the challenges common to real-world streaming pipelines.

### [recovered_html_bundle] html_bundle: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `728c6f0fde1990d5` | Provenance: `recovered_local_resource`

High velocity and volume
Low latency requirements
Data quality and order
Scalability and elasticity
Fault tolerance and durability

The mission

To successfully navigate these challenges and support the Galactic Grand Prix you understand that victory isn't just about skill, it's about data. You believe Google Cloud products like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable have proven capabilities in building robust data streams so your next steps are to:

•

Learn about the various use cases and their applications.

•

Identify and describe common architectures.

•

Conduct relevant Google Cloud Product deep dives.

•

Select the right tools to build the pipelines for the Galactic Grand Prix.

Let's get started!

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
What's in it for me?

In this course you will explore how to successfully build streaming data pipelines in order to solve a real business problem using Google Cloud products. You will learn about various different pipeline architectures and the building blocks that enable them from expert presentations and demonstrations, and then apply that knowledge to a real-world use case.

Click the play button to watch the video.

Play video

By the end of this course, you will be able to:

✓   Ingest and manage streaming data using powerful messaging services like Pub/Sub and Managed Service for Apache Kafka.

✓   Build and deploy scalable streaming data pipelines with Dataflow and it's underlying Apache Beam framework.

✓   Implement effective streaming data solutions for both real-time analytics and application serving with BigQuery and Bigtable.

The use case

About the company

### [recovered_html_bundle] html_bundle: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `fc5c62ccf482364d` | Provenance: `recovered_local_resource`

Cymbal Gaming is a pioneering force in real-time data orchestration for the high-stakes world of competitive gaming. Unlike traditional data platforms, Cymbal Gaming specializes in developing and deploying ultra-low-latency streaming data pipelines specifically designed to capture, process, and analyze the immense torrent of data generated during live e-sports events and fast-paced player-vs-player gaming. Their platform is engineered to handle billions of real-time events per second from player actions, player-to-player interactions, and in-game statistics, to audience engagement metrics and broadcast telemetry.

Your role

At Cymbal Gaming you aren't just a streaming data engineer, you're the visionary architect responsible for crafting real-time insights that directly fuel the high-stakes world of e-sports live races and heads-up game play. Your team's mission is to support the globally beloved sensation, the "Galactic Grand Prix". To do this, you need to design robust pipelines that must be capable of ingesting terabytes of live simulator data, scale secure, low-latency infrastructure across continents, and transform raw output into actionable intelligence—all in real time.

Cymbal Gaming's Galactic Grand Prix

This video introduces the core use case for this course: Cymbal Gaming, the fictional data engineering company that designs and implements streaming data pipelines. You'll explore their partnership with the Galactic Grand Prix, a global gaming sensation. Through this collaboration, you'll learn how to build real-time data solutions that power both large-scale live tournaments and individual heads-up game play, ensuring a seamless and responsive experience for competitors and spectators alike.

Click the play button to watch the video.

Play video

### [recovered_html_bundle] html_bundle: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `de09e73e8b131e9f` | Provenance: `recovered_local_resource`

The challenge

This image represents an abstraction of fast-paced real-time data.

In the fast-paced world of e-sports, data needs to be acted upon instantly. Traditional batch processing where data is collected and processed in large chunks at set intervals isn't ideal. Every millisecond counts as the platform needs to handle billions of live events per second, from player-to-player actions and live in-game statistics to audience engagement metrics and broadcast telemetry.

Click each button to learn more about the challenges common to real-world streaming pipelines.

High velocity and volume
Low latency requirements
Data quality and order
Scalability and elasticity
Fault tolerance and durability

The mission

To successfully navigate these challenges and support the Galactic Grand Prix you understand that victory isn't just about skill, it's about data. You believe Google Cloud products like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable have proven capabilities in building robust data streams so your next steps are to:

•

Learn about the various use cases and their applications.

•

Identify and describe common architectures.

•

Conduct relevant Google Cloud Product deep dives.

•

Select the right tools to build the pipelines for the Galactic Grand Prix.

Let's get started!

### [rise_deep_observation] Observación: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `5a2c27e2929134f6` | Provenance: `visible_rise_state_not_full_coverage`

# What's in it for me?

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
Identificador Rise: `Lrz7-fyK5nYDZubm2TA2ba-YjsNGcJJN`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf2skkhh04d807ho0c1l6zdj`

In this course you will explore how to successfully build streaming data pipelines in order to solve a real business problem using Google Cloud products. You will learn about various different pipeline architectures and the building blocks that enable them from expert presentations and demonstrations, and then apply that knowledge to a real-world use case.

Click the play button to watch the video.

## Bloque `cmf2skkhh04d907hohba633gu`

Play video

This video introduces the Build Streaming Data Pipelines on Google Cloud, and the products you'll learn about in the course.

## Bloque `clqzfg8bw04nu3b72zmqzi073`

By the end of this course, you will be able to:

## Bloque `clquvh0bg008x3b730f9ovlq3`

✓   Ingest and manage streaming data using powerful messaging services like Pub/Sub and Managed Service for Apache Kafka.

✓   Build and deploy scalable streaming data pipelines with Dataflow and it's underlying Apache Beam framework.

✓   Implement effective streaming data solutions for both real-time analytics and application serving with BigQuery and Bigtable.

## Bloque `cmfgawsuo00bw07d1halmhve2`

The use case

## Bloque `cmfgawi1e03ri07ktg5072j0j`

About the company

### [rise_deep_observation] Observación: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `719d10f587f70dd3` | Provenance: `visible_rise_state_not_full_coverage`

Cymbal Gaming is a pioneering force in real-time data orchestration for the high-stakes world of competitive gaming. Unlike traditional data platforms, Cymbal Gaming specializes in developing and deploying ultra-low-latency streaming data pipelines specifically designed to capture, process, and analyze the immense torrent of data generated during live e-sports events and fast-paced player-vs-player gaming. Their platform is engineered to handle billions of real-time events per second from player actions, player-to-player interactions, and in-game statistics, to audience engagement metrics and broadcast telemetry.

## Bloque `cmfgawi1e03rj07kt5uyj86lg`

Your role

At Cymbal Gaming you aren't just a streaming data engineer, you're the visionary architect responsible for crafting real-time insights that directly fuel the high-stakes world of e-sports live races and heads-up game play. Your team's mission is to support the globally beloved sensation, the "Galactic Grand Prix". To do this, you need to design robust pipelines that must be capable of ingesting terabytes of live simulator data, scale secure, low-latency infrastructure across continents, and transform raw output into actionable intelligence—all in real time.

## Bloque `cmfgawi1e03rk07ktcxds9t8g`

Cymbal Gaming's Galactic Grand Prix

## Bloque `cmfgawi1e03rl07kt3xgidj64`

### [rise_deep_observation] Observación: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `6a6deaefbc6ed2d7` | Provenance: `visible_rise_state_not_full_coverage`

This video introduces the core use case for this course: Cymbal Gaming, the fictional data engineering company that designs and implements streaming data pipelines. You'll explore their partnership with the Galactic Grand Prix, a global gaming sensation. Through this collaboration, you'll learn how to build real-time data solutions that power both large-scale live tournaments and individual heads-up game play, ensuring a seamless and responsive experience for competitors and spectators alike.

Click the play button to watch the video.

## Bloque `cmfgawhqu003907hvd62u1cft`

Play video

This video introduces Cymbal Gaming, the fictional data engineering company used throughout this course, as well as the global gaming sensation they support, the Galactic Grand Prix.

## Bloque `cmfgayn9g00b807clc31f5h5c`

The challenge

## Bloque `cmfgaz10q03s107kt7tvxbbyi`

This image represents an abstraction of fast-paced real-time data.

In the fast-paced world of e-sports, data needs to be acted upon instantly. Traditional batch processing where data is collected and processed in large chunks at set intervals isn't ideal. Every millisecond counts as the platform needs to handle billions of live events per second, from player-to-player actions and live in-game statistics to audience engagement metrics and broadcast telemetry.

## Bloque `cmfgaz10q03s207ktgyx4au26`

Click each button to learn more about the challenges common to real-world streaming pipelines.

## Bloque `cmfgaz0te00ax07f6gxnyejo1`

High velocity and volume
Low latency requirements
Data quality and order
Scalability and elasticity
Fault tolerance and durability

### Estado visible: High velocity and volume

High velocity and volume

### [rise_deep_observation] Observación: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `dee9ee4a1b381b98` | Provenance: `visible_rise_state_not_full_coverage`

Billions of events generated per second, requiring systems that can keep up without falling behind.

Low latency requirements
Data quality and order
Scalability and elasticity
Fault tolerance and durability

### Estado visible: Low latency requirements

High velocity and volume
Low latency requirements

Insights and actions must be derived within milliseconds or seconds, not minutes or hours.

Data quality and order
Scalability and elasticity
Fault tolerance and durability

### Estado visible: Data quality and order

High velocity and volume
Low latency requirements
Data quality and order

Ensuring data integrity, completeness, and correct ordering in a continuous stream can be complex.

Scalability and elasticity
Fault tolerance and durability

### Estado visible: Scalability and elasticity

High velocity and volume
Low latency requirements
Data quality and order
Scalability and elasticity

Pipelines must automatically scale up or down to handle fluctuating data loads, especially in dynamic events like a global tournament.

Fault tolerance and durability

### Estado visible: Fault tolerance and durability

High velocity and volume
Low latency requirements
Data quality and order
Scalability and elasticity
Fault tolerance and durability

Systems must be resilient to failures and ensure no data is lost during processing.

## Bloque `cmfgb0drs00bb07clh6mpgz1k`

The mission

## Bloque `cmfgb0mcw03s407kt9u4jeyro`

To successfully navigate these challenges and support the Galactic Grand Prix you understand that victory isn't just about skill, it's about data. You believe Google Cloud products like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable have proven capabilities in building robust data streams so your next steps are to:

### [rise_deep_observation] Observación: 592746
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592746
ID: `bae72c2f25fa88cd` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfgb0mcw03s507kt16dkd08b`

•

Learn about the various use cases and their applications.

•

Identify and describe common architectures.

•

Conduct relevant Google Cloud Product deep dives.

•

Select the right tools to build the pipelines for the Galactic Grand Prix.

## Bloque `cmfgb0mcw03s607kt7mlzdsr1`

Let's get started!

## Bloque `cmfgb0m6u003507g19q3o0bdm`

*(sin texto visible)*

Imagen visible: `images/939c9cd68f25f1b9.jpg`
Descripción:

Imagen visible: `images/e704c6e9d2c748ce.png`
Descripción:

Imagen visible: `images/20e94420371f0d09.jpg`
Descripción:

Imagen visible: `images/a495b08ed283f83f.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 02. The power of streaming data pipelines with Google Cloud products (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747

### [page] Streaming use cases and reference architectures - The power of streaming data pipelines with Google Cloud products | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `475474091697fe35` | Provenance: `extracted_page`

# Streaming use cases and reference architectures - The power of streaming data pipelines with Google Cloud products | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `7483bf041ed896f0` | Provenance: `recovered_local_resource`

## The power of streaming data pipelines with Google Cloud products

The power of streaming data pipelines with Google Cloud products

In dynamic scenarios like the Galactic Grand Prix, streaming data pipelines are not just an advantage; they are essential for capturing immediate value and therefore must be built for resilience and a seamless user experience. This is accomplished by a design that ensures:

Click each button to expand the 4 critical streaming pipeline design elements.

Near instantaneous insights
Freshness and relevance
High-velocity
Event-driven responsiveness

Building effective streaming data pipelines requires a clear understanding of why you're processing data in real-time.

Different business needs require different architectural patterns. Here, you'll explore the most common streaming use cases and some simple reference architectures before we dive into the Google Cloud products that bring them to life. Let's dive in!

Simple and complex ETL

Streaming Extract, Transform, Load (ETL) is a foundational use case for processing continuous data streams. It allows you to ingest, transform, and load data in real-time or near real-time, making it immediately available for analysis or further processing. Streaming ETL can be categorized into two main types based on the complexity of transformations.

This architecture shows how data moves from a source, through processing, to its final destination for analysis and storage.

Simple Streaming ETL

Use for: Real-time analytics and dashboarding for events that are already in a structured or semi-structured format. This data primarily needs to be loaded into BigQuery for immediate querying, often with minimal transformation required.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `d2378387a829eecf` | Provenance: `recovered_local_resource`

How it happens: Raw data is collected with Pub/Sub (or Managed Service for Apache Kafka), minimal transformations are applied with Dataflow, and then queried using SQL in BigQuery.

Examples: Website clickstream data, IoT sensor readings, or application logs that are relatively clean and consistent in their format.

Galactic Grand Prix application: Cymbal Gaming can track every click on the Galactic Grand Prix's tournament website in real-time to see which pages are most popular at any given moment.

Click to zoom the image.

This diagram depicts a multi-path data processing architecture that handles both streaming and batch data, and integrates with an external data source like Managed Service for Apache Kafka.

Complex Streaming ETL

Use for: Scenarios where incoming data needs significant cleaning, joining with other datasets, aggregation, or schema restructuring before it's suitable for analytical queries. This requires more robust processing capabilities.

How it happens: Transformations occur before the data is loaded into BigQuery.

Examples: Calculating real-time Key Performance Indicators (KPIs), or preparing raw game event data for detailed reporting that requires a specific, transformed schema.

Galactic Grand Prix application: Taking raw game events (like player movements or damage dealt) and transforming them into a unified structure (using Apache Beam), enriching them with player metadata (instead of knowing "player A moved", you know "a level 300 driver from Europe moved"), and aggregating them into real-time session statistics (like total distance driven per player per session, lap times, or number of collisions) before loading them for analysis.

Click to zoom the image.

Streaming AI/ML

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `51502c2604ad62fb` | Provenance: `recovered_local_resource`

The next use case you'll learn about is streaming AI/ML. This is about applying machine learning models directly to incoming data streams to generate immediate insights or actions. You can achieve this by performing common preprocessing methods (like embedding generation or creating n-grams) on incoming data, then applying an ML model for real-time inference.

This architecture illustrates the tools used in a machine learning data pipeline.

Key aspects of streaming AI/ML

Use for: Applying ML models to data as it arrives to make instant decisions.

How it happens: Perform preprocessing tasks like generating embeddings and bucketizing data, enrich events with a feature store, then call a model for inference.

Examples: Real-time fraud detection, personalized recommendations, anomaly detection in operational data, and real-time risk assessment

Galactic Grand Prix application: Cymbal Gaming can introduce a machine learning model to detect patterns indicative of cheating in real-time, flagging a player for review moments after a suspicious action.

Click to zoom the image.

Streaming applications

The use case of streaming applications leverages continuously updated data to build real-time, low-latency applications that require immediate access to information. These applications react instantly to streaming events, providing dynamic user experiences or backend services.

This simple diagram shows the tools used during streaming ingestion and data storage.

Key aspects of streaming applications

Use for: Data with low latency requirements that must be processed and made available for applications with minimal delay.

How it happens: Applications are powered by constantly refreshing data streams.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `63eafd6457ad5bb2` | Provenance: `recovered_local_resource`

Examples: Updating a user's real-time spending limit based on new transactions, tracking game scores in real-time for live leaderboards during an e-sports tournament, or powering a personalized news feed that updates as relevant articles are published.

Galactic Grand Prix application: Cymbal Gaming can provide live, updated dashboards for tournament commentators showing player health, scores, and key game metrics as they unfold.

Click to zoom the image.

Reverse ETL

The final streaming use you'll learn about here is reverse ETL. Reverse ETL is a growing use case that involves activating data from your data warehouse or analytical system by sending processed insights back to operational systems or external applications. This closes the loop, putting analytical findings directly into the hands of operational teams or automated systems.

This diagram shows a reverse ETL architecture where data moves from a data warehouse back into operational business applications.

Key aspects of reverse ETL

Use for: Leveraging valuable insights generated in BigQuery for operational uses.

How it happens: Refined data is distributed to platforms like marketing automation tools, CRM (Customer Relationship Management) systems, or other operational databases.

Examples: Sending customer segments defined in BigQuery to a marketing automation platform via Pub/Sub, updating user profiles in an operational database like Spanner or Bigtable based on analytical findings, or pushing transformed and aggregated data back into BigQuery for further analysis.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `25a0574cfd2fefc5` | Provenance: `recovered_local_resource`

Galactic Grand Prix application: After analyzing game data in BigQuery and identifying player segments (like "high-value viewers" or "players at risk of churn"), Cymbal Gaming engineers could use reverse ETL to push this segmentation data into a marketing platform to trigger targeted email campaigns or personalized in-game offers.

Click to zoom the image.

Let's review!

Match each use case on the left with the Google Cloud reference architecture that best implements it.

Real-time AI feature engineering
Selectable item
Serving layer for streaming applications
Selectable item
Simplified real-time analytics dashboard
Selectable item
Real-time AI-powered data enrichment
Selectable item
Pub/Sub → BigQuery → Looker / Streaming Applications
Selectable item
Pub/Sub → Dataflow → Feature Store → Gemini Enterprise Agent Platform (Agent Platform)
Selectable item
BigQuery → Pub/Sub / Bigtable / Spanner → Streaming Applications
Selectable item
(Agent Platform / Bigtable / Feature Store) → Dataflow → Streaming Applications
Selectable item
SUBMIT

Correct

Now that you know more about the different use cases and reference architectures for streaming data on Google Cloud, the next step is to explore some of the key products that bring these architectures to life: Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
The power of streaming data pipelines with Google Cloud products

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `3a855d2b2e120e27` | Provenance: `recovered_local_resource`

In dynamic scenarios like the Galactic Grand Prix, streaming data pipelines are not just an advantage; they are essential for capturing immediate value and therefore must be built for resilience and a seamless user experience. This is accomplished by a design that ensures:

Click each button to expand the 4 critical streaming pipeline design elements.

Near instantaneous insights
Freshness and relevance
High-velocity
Event-driven responsiveness

Building effective streaming data pipelines requires a clear understanding of why you're processing data in real-time.

Different business needs require different architectural patterns. Here, you'll explore the most common streaming use cases and some simple reference architectures before we dive into the Google Cloud products that bring them to life. Let's dive in!

Simple and complex ETL

Streaming Extract, Transform, Load (ETL) is a foundational use case for processing continuous data streams. It allows you to ingest, transform, and load data in real-time or near real-time, making it immediately available for analysis or further processing. Streaming ETL can be categorized into two main types based on the complexity of transformations.

This architecture shows how data moves from a source, through processing, to its final destination for analysis and storage.

Simple Streaming ETL

Use for: Real-time analytics and dashboarding for events that are already in a structured or semi-structured format. This data primarily needs to be loaded into BigQuery for immediate querying, often with minimal transformation required.

How it happens: Raw data is collected with Pub/Sub (or Managed Service for Apache Kafka), minimal transformations are applied with Dataflow, and then queried using SQL in BigQuery.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `2ca3e384275ca776` | Provenance: `recovered_local_resource`

Examples: Website clickstream data, IoT sensor readings, or application logs that are relatively clean and consistent in their format.

Galactic Grand Prix application: Cymbal Gaming can track every click on the Galactic Grand Prix's tournament website in real-time to see which pages are most popular at any given moment.

Click to zoom the image.

This diagram depicts a multi-path data processing architecture that handles both streaming and batch data, and integrates with an external data source like Managed Service for Apache Kafka.

Complex Streaming ETL

Use for: Scenarios where incoming data needs significant cleaning, joining with other datasets, aggregation, or schema restructuring before it's suitable for analytical queries. This requires more robust processing capabilities.

How it happens: Transformations occur before the data is loaded into BigQuery.

Examples: Calculating real-time Key Performance Indicators (KPIs), or preparing raw game event data for detailed reporting that requires a specific, transformed schema.

Galactic Grand Prix application: Taking raw game events (like player movements or damage dealt) and transforming them into a unified structure (using Apache Beam), enriching them with player metadata (instead of knowing "player A moved", you know "a level 300 driver from Europe moved"), and aggregating them into real-time session statistics (like total distance driven per player per session, lap times, or number of collisions) before loading them for analysis.

Click to zoom the image.

Streaming AI/ML

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `a568b620ac5d2e15` | Provenance: `recovered_local_resource`

The next use case you'll learn about is streaming AI/ML. This is about applying machine learning models directly to incoming data streams to generate immediate insights or actions. You can achieve this by performing common preprocessing methods (like embedding generation or creating n-grams) on incoming data, then applying an ML model for real-time inference.

This architecture illustrates the tools used in a machine learning data pipeline.

Key aspects of streaming AI/ML

Use for: Applying ML models to data as it arrives to make instant decisions.

How it happens: Perform preprocessing tasks like generating embeddings and bucketizing data, enrich events with a feature store, then call a model for inference.

Examples: Real-time fraud detection, personalized recommendations, anomaly detection in operational data, and real-time risk assessment

Galactic Grand Prix application: Cymbal Gaming can introduce a machine learning model to detect patterns indicative of cheating in real-time, flagging a player for review moments after a suspicious action.

Click to zoom the image.

Streaming applications

The use case of streaming applications leverages continuously updated data to build real-time, low-latency applications that require immediate access to information. These applications react instantly to streaming events, providing dynamic user experiences or backend services.

This simple diagram shows the tools used during streaming ingestion and data storage.

Key aspects of streaming applications

Use for: Data with low latency requirements that must be processed and made available for applications with minimal delay.

How it happens: Applications are powered by constantly refreshing data streams.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `e22f6929451bff18` | Provenance: `recovered_local_resource`

Examples: Updating a user's real-time spending limit based on new transactions, tracking game scores in real-time for live leaderboards during an e-sports tournament, or powering a personalized news feed that updates as relevant articles are published.

Galactic Grand Prix application: Cymbal Gaming can provide live, updated dashboards for tournament commentators showing player health, scores, and key game metrics as they unfold.

Click to zoom the image.

Reverse ETL

The final streaming use you'll learn about here is reverse ETL. Reverse ETL is a growing use case that involves activating data from your data warehouse or analytical system by sending processed insights back to operational systems or external applications. This closes the loop, putting analytical findings directly into the hands of operational teams or automated systems.

This diagram shows a reverse ETL architecture where data moves from a data warehouse back into operational business applications.

Key aspects of reverse ETL

Use for: Leveraging valuable insights generated in BigQuery for operational uses.

How it happens: Refined data is distributed to platforms like marketing automation tools, CRM (Customer Relationship Management) systems, or other operational databases.

Examples: Sending customer segments defined in BigQuery to a marketing automation platform via Pub/Sub, updating user profiles in an operational database like Spanner or Bigtable based on analytical findings, or pushing transformed and aggregated data back into BigQuery for further analysis.

### [recovered_html_bundle] html_bundle: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `c060087d3442dcce` | Provenance: `recovered_local_resource`

Galactic Grand Prix application: After analyzing game data in BigQuery and identifying player segments (like "high-value viewers" or "players at risk of churn"), Cymbal Gaming engineers could use reverse ETL to push this segmentation data into a marketing platform to trigger targeted email campaigns or personalized in-game offers.

Click to zoom the image.

Let's review!

Match each use case on the left with the Google Cloud reference architecture that best implements it.

Real-time AI feature engineering
Selectable item
Serving layer for streaming applications
Selectable item
Simplified real-time analytics dashboard
Selectable item
Real-time AI-powered data enrichment
Selectable item
Pub/Sub → BigQuery → Looker / Streaming Applications
Selectable item
Pub/Sub → Dataflow → Feature Store → Gemini Enterprise Agent Platform (Agent Platform)
Selectable item
BigQuery → Pub/Sub / Bigtable / Spanner → Streaming Applications
Selectable item
(Agent Platform / Bigtable / Feature Store) → Dataflow → Streaming Applications
Selectable item
SUBMIT

Correct

Now that you know more about the different use cases and reference architectures for streaming data on Google Cloud, the next step is to explore some of the key products that bring these architectures to life: Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable.

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `bd428e244871cea5` | Provenance: `visible_rise_state_not_full_coverage`

# The power of streaming data pipelines with Google Cloud products

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
Identificador Rise: `1fCyH_V5ov85l2ecp4RyVXW4ehPCALm6`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmctivhpe002y07bm5k0xe7vx`

In dynamic scenarios like the Galactic Grand Prix, streaming data pipelines are not just an advantage; they are essential for capturing immediate value and therefore must be built for resilience and a seamless user experience. This is accomplished by a design that ensures:

Click each button to expand the 4 critical streaming pipeline design elements.

## Bloque `cmctj8r5y01ny07fz2r965py4`

Near instantaneous insights
Freshness and relevance
High-velocity
Event-driven responsiveness

### Estado visible: Near instantaneous insights

Near instantaneous insights

Streaming pipelines process information as it arrives, providing insights with sub-second latency. This means you get a real-time pulse on events, enabling immediate decision-making and rapid responses which are crucial for competitive environments where every second counts.

Freshness and relevance
High-velocity
Event-driven responsiveness

### Estado visible: Freshness and relevance

Near instantaneous insights
Freshness and relevance

With streaming, your data is continuously updated ensuring that the information you're working with is always current. This leads to highly accurate, actionable information for live dashboards, anti-cheat detection, and optimizing the user experience without delay.

High-velocity
Event-driven responsiveness

### Estado visible: High-velocity

Near instantaneous insights
Freshness and relevance
High-velocity

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `5a102138d3dc9370` | Provenance: `visible_rise_state_not_full_coverage`

These pipelines are inherently built to ingest and process data at unprecedented rates. They efficiently handle massive, continuous flows of information, preventing backlogs and ensuring that all valuable data is captured and processed as it occurs.

Event-driven responsiveness

### Estado visible: Event-driven responsiveness

Near instantaneous insights
Freshness and relevance
High-velocity
Event-driven responsiveness

Many critical business moments are instantaneous—a financial transaction, an IoT sensor alert, or a customer's click. Streaming pipelines allow your systems to react immediately to these events, powering real-time applications and unlocking new opportunities for instant interactions and personalized experiences.

## Bloque `cmehf2dvu000407fjca5pencz`

Building effective streaming data pipelines requires a clear understanding of why you're processing data in real-time.

## Bloque `cmctjquko003d07ck11e8enag`

Different business needs require different architectural patterns. Here, you'll explore the most common streaming use cases and some simple reference architectures before we dive into the Google Cloud products that bring them to life. Let's dive in!

## Bloque `cmfvexeh9001v07fe9gd397rc`

Simple and complex ETL

## Bloque `cmfvewlz800s207m7f9n6g9mw`

Streaming Extract, Transform, Load (ETL) is a foundational use case for processing continuous data streams. It allows you to ingest, transform, and load data in real-time or near real-time, making it immediately available for analysis or further processing. Streaming ETL can be categorized into two main types based on the complexity of transformations.

## Bloque `cmfvewlz800s307m76ejb1epp`

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `42d17b463e148843` | Provenance: `visible_rise_state_not_full_coverage`

This architecture shows how data moves from a source, through processing, to its final destination for analysis and storage.

Simple Streaming ETL

Use for: Real-time analytics and dashboarding for events that are already in a structured or semi-structured format. This data primarily needs to be loaded into BigQuery for immediate querying, often with minimal transformation required.

How it happens: Raw data is collected with Pub/Sub (or Managed Service for Apache Kafka), minimal transformations are applied with Dataflow, and then queried using SQL in BigQuery.

Examples: Website clickstream data, IoT sensor readings, or application logs that are relatively clean and consistent in their format.

Galactic Grand Prix application: Cymbal Gaming can track every click on the Galactic Grand Prix's tournament website in real-time to see which pages are most popular at any given moment.

Click to zoom the image.

## Bloque `cmfvewllh001s07fe4kwte01e`

This diagram depicts a multi-path data processing architecture that handles both streaming and batch data, and integrates with an external data source like Managed Service for Apache Kafka.

Complex Streaming ETL

Use for: Scenarios where incoming data needs significant cleaning, joining with other datasets, aggregation, or schema restructuring before it's suitable for analytical queries. This requires more robust processing capabilities.

How it happens: Transformations occur before the data is loaded into BigQuery.

Examples: Calculating real-time Key Performance Indicators (KPIs), or preparing raw game event data for detailed reporting that requires a specific, transformed schema.

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `c39cdf8809faec23` | Provenance: `visible_rise_state_not_full_coverage`

Galactic Grand Prix application: Taking raw game events (like player movements or damage dealt) and transforming them into a unified structure (using Apache Beam), enriching them with player metadata (instead of knowing "player A moved", you know "a level 300 driver from Europe moved"), and aggregating them into real-time session statistics (like total distance driven per player per session, lap times, or number of collisions) before loading them for analysis.

Click to zoom the image.

## Bloque `cmfvezidh001d07ihd3adgmnx`

Streaming AI/ML

## Bloque `cmfvez84f00sv07m7hvomcy60`

The next use case you'll learn about is streaming AI/ML. This is about applying machine learning models directly to incoming data streams to generate immediate insights or actions. You can achieve this by performing common preprocessing methods (like embedding generation or creating n-grams) on incoming data, then applying an ML model for real-time inference.

## Bloque `cmfvez7ta002207ie59d86zoa`

This architecture illustrates the tools used in a machine learning data pipeline.

Key aspects of streaming AI/ML

Use for: Applying ML models to data as it arrives to make instant decisions.

How it happens: Perform preprocessing tasks like generating embeddings and bucketizing data, enrich events with a feature store, then call a model for inference.

Examples: Real-time fraud detection, personalized recommendations, anomaly detection in operational data, and real-time risk assessment

Galactic Grand Prix application: Cymbal Gaming can introduce a machine learning model to detect patterns indicative of cheating in real-time, flagging a player for review moments after a suspicious action.

Click to zoom the image.

## Bloque `cmfvf0nfg002607ie96hnax4y`

Streaming applications

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `20dbc4cf17248d7e` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfvf10at00qo07mmdel1awi8`

The use case of streaming applications leverages continuously updated data to build real-time, low-latency applications that require immediate access to information. These applications react instantly to streaming events, providing dynamic user experiences or backend services.

## Bloque `cmfvf0zyz002707ie9am1fmmo`

This simple diagram shows the tools used during streaming ingestion and data storage.

Key aspects of streaming applications

Use for: Data with low latency requirements that must be processed and made available for applications with minimal delay.

How it happens: Applications are powered by constantly refreshing data streams.

Examples: Updating a user's real-time spending limit based on new transactions, tracking game scores in real-time for live leaderboards during an e-sports tournament, or powering a personalized news feed that updates as relevant articles are published.

Galactic Grand Prix application: Cymbal Gaming can provide live, updated dashboards for tournament commentators showing player health, scores, and key game metrics as they unfold.

Click to zoom the image.

## Bloque `cmfvf2alo001k07ij8s9l1hzo`

Reverse ETL

## Bloque `cmfvf234i00se07jdh592glvl`

The final streaming use you'll learn about here is reverse ETL. Reverse ETL is a growing use case that involves activating data from your data warehouse or analytical system by sending processed insights back to operational systems or external applications. This closes the loop, putting analytical findings directly into the hands of operational teams or automated systems.

## Bloque `cmfvf234i00sf07jd57vg7q5n`

This diagram shows a reverse ETL architecture where data moves from a data warehouse back into operational business applications.

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `1b6038010d986596` | Provenance: `visible_rise_state_not_full_coverage`

Key aspects of reverse ETL

Use for: Leveraging valuable insights generated in BigQuery for operational uses.

How it happens: Refined data is distributed to platforms like marketing automation tools, CRM (Customer Relationship Management) systems, or other operational databases.

Examples: Sending customer segments defined in BigQuery to a marketing automation platform via Pub/Sub, updating user profiles in an operational database like Spanner or Bigtable based on analytical findings, or pushing transformed and aggregated data back into BigQuery for further analysis.

Galactic Grand Prix application: After analyzing game data in BigQuery and identifying player segments (like "high-value viewers" or "players at risk of churn"), Cymbal Gaming engineers could use reverse ETL to push this segmentation data into a marketing platform to trigger targeted email campaigns or personalized in-game offers.

Click to zoom the image.

## Bloque `cmfvfjjrp002107ijcm8yc0q6`

Let's review!

## Bloque `cmfvfg2c301pc347h34frovei`

Match each use case on the left with the Google Cloud reference architecture that best implements it.

Simplified real-time analytics dashboard
Selectable item
Serving layer for streaming applications
Selectable item
Real-time AI-powered data enrichment
Selectable item
Real-time AI feature engineering
Selectable item
Pub/Sub → BigQuery → Looker / Streaming Applications
Selectable item
Pub/Sub → Dataflow → Feature Store → Gemini Enterprise Agent Platform (Agent Platform)
Selectable item
BigQuery → Pub/Sub / Bigtable / Spanner → Streaming Applications
Selectable item
(Agent Platform / Bigtable / Feature Store) → Dataflow → Streaming Applications
Selectable item
SUBMIT

Correct

## Bloque `cmfvf22v7001v06inboowa0xy`

### [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `756652d460e67fbe` | Provenance: `visible_rise_state_not_full_coverage`

Now that you know more about the different use cases and reference architectures for streaming data on Google Cloud, the next step is to explore some of the key products that bring these architectures to life: Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable.

## Bloque `cmfvmuftx006w08c39mx3dp2y`

*(sin texto visible)*

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 03. Understanding the products (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748

### [page] Product deep dives - Understanding the products | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748
ID: `3582694c8ab92ae9` | Provenance: `extracted_page`

# Product deep dives - Understanding the products | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592748
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748
ID: `9df158c1e8f894b8` | Provenance: `recovered_local_resource`

## Understanding the products

Understanding the products

No matter your use case, you must ensure that your pipelines achieve optimal performance, reliability, and scalability within the complex world of data streaming. This makes choosing and integrating the best tools for each specific step a critical part of the process.

In this section you'll explore the capabilities and strengths of industry-leading tools like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable. Understanding these products is paramount for designing effective and robust real-time data architectures.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
Understanding the products

No matter your use case, you must ensure that your pipelines achieve optimal performance, reliability, and scalability within the complex world of data streaming. This makes choosing and integrating the best tools for each specific step a critical part of the process.

In this section you'll explore the capabilities and strengths of industry-leading tools like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable. Understanding these products is paramount for designing effective and robust real-time data architectures.

### [rise_deep_observation] Observación: 592748
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748
ID: `f79c2a3c42920b0b` | Provenance: `visible_rise_state_not_full_coverage`

# Understanding the products

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592748
Identificador Rise: `AzF0TAcAG0lsfMfC1tiizu3Y9VNE2udp`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmd6bat2o005a07eodwdh88ui`

No matter your use case, you must ensure that your pipelines achieve optimal performance, reliability, and scalability within the complex world of data streaming. This makes choosing and integrating the best tools for each specific step a critical part of the process.

In this section you'll explore the capabilities and strengths of industry-leading tools like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable. Understanding these products is paramount for designing effective and robust real-time data architectures.

## Bloque `cmflqhpiy000t07eyantkaeyo`

*(sin texto visible)*

## Bloque `cmfvn93bp007707g23qku7gm2`

*(sin texto visible)*

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 04. Architectural considerations for Pub/Sub and Managed Service for Apache Kafka (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749

### [page] Product deep dives - Architectural considerations for Pub/Sub and Managed Service for Apache Kafka | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `7c4bef98f11d2199` | Provenance: `extracted_page`

# Product deep dives - Architectural considerations for Pub/Sub and Managed Service for Apache Kafka | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `146e01aea395cdf2` | Provenance: `recovered_local_resource`

## Architectural considerations for Pub/Sub and Managed Service for Apache Kafka

Architectural considerations for Pub/Sub and Managed Service for Apache Kafka

To begin building your pipeline, the focus is on the ingestion and message broker components. These will lay the foundation for all downstream processing, analytics, storage, and machine learning so it's important the tool you choose is resilient and robust. This is where ingestion services like Pub/Sub and Managed Service for Apache Kafka come into play.

In a streaming data pipeline, data is in motion and constantly generated by sources like web clicks, financial transactions, and IoT devices. For Cymbal Gaming's Galactic Grand Prix use case, the data streaming in is in-game telemetry data, live broadcast and audience data, match outcomes, and tournament/market data.

The video below introduces Pub/Sub and Managed Service for Apache Kafka, and ways to begin thinking through which managed service best fits the architecture your use case needs.

Click the play button to watch the video.

Play video

Choose your streaming champion

One of the main reasons engineers choose Pub/Sub is because it's a fully managed, serverless messaging service where Google handles all of your underlying infrastructure, scaling, and maintenance, and it works seamlessly with other Google Cloud products. They choose Managed Service for Apache Kafka, on the other hand, because it is compatible with their existing systems, skills, or requirements (like Spark or KRaft).

Here are the important distinctions in more detail:

Key Points

Pub/Sub

Managed Service for Apache Kafka

Managed vs. serverless

Pub/Sub is a serverless, "no-ops" service.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `f209fbd9ebf05d1e` | Provenance: `recovered_local_resource`

You still configure cluster resources like vCPUs and memory, but Google handles the difficult parts like automatic broker sizing, cluster creation, storage management, and rebalancing to save time and reduce costs.

Scalability

Scales automatically without limits or manual intervention.

You adjust the vCPU count and memory, and the service automatically provisions or scales brokers to meet demand.

Message retention

Primarily a message buffer with a default retention of 7 days (extendable to 31 days) and a 'seek' feature is used to replay messages.

Designed as a persistent log and can retain messages for long periods of time (even forever) allowing consumers to replay data from any offset.

Ordering and deduplication

Provides at-least-once delivery by default but offers exactly-once delivery which you can enable on a subscription. It offers ordering keys to maintain the order of messages with the same key.

Guarantees message order within a partition and can be configured for exactly-once processing.

Ecosystem integration

Offers seamless, native integration with other Google Cloud services like Dataflow, Cloud Storage, Cloud Run functions, and BigQuery.

Provides portability with the open-source Kafka API and a vast ecosystem of connectors, making it ideal for multi-cloud or hybrid strategies. It includes managed Kafka Connect for easier integration with services like BigQuery and Cloud Storage.

High-level architectural comparison of Pub/Sub and Managed Service for Apache Kafka

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `d54763bae9ea7c0d` | Provenance: `recovered_local_resource`

The left side of the image shows the Pub/Sub architecture. Data from various sources (such as mobile devices or databases) is sent to a central Pub/Sub Topic. From there, the messages are delivered to different types of subscribers, including Cloud Run functions, BigQuery, a Dataflow Job, or a Managed Kafka Instance. This shows Pub/Sub's role as a simple, global messaging service that decouples data producers from consumers.

The right side of the image shows the architecture for Managed Service for Apache Kafka. Data from various sources is sent to a Managed Service for Apache Kafka Cluster. The cluster consists of multiple Broker VMs running within a Google-managed Kafka cluster. The data can then be consumed by other services, such as a Managed Kafka Connect Cluster which is shown feeding data to a BigQuery Data Warehouse. This diagram highlights Kafka's cluster-based architecture and its integration with other Google Cloud services.

Understanding integration points and use cases

While Pub/Sub and Kafka both handle real-time data streaming, they excel in different scenarios.

•

Pub/Sub as the ingestion layer: For new cloud-native applications on Google Cloud, Pub/Sub is the recommended choice for ingesting real-time data because it is fully managed and tightly integrated with Google Cloud products.

In the Galactic Grand Prix, Pub/Sub is perfect for the initial, rapid ingestion of raw gameplay events for real-time dashboards.

•

Managed service for Apache Kafka for portability and existing workloads: This service is the ideal choice if you need to migrate existing Kafka applications to Google Cloud with minimal code changes, require the specific features of the Kafka ecosystem, or want to maintain a consistent API across hybrid or multi-cloud environments.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `8689dc4b0814d1cb` | Provenance: `recovered_local_resource`

For the Galactic Grand Prix, if existing internal scripts were built on the Kafka API they could be pointed to the managed service, preserving years of investment while offloading infrastructure management to Google.

•

Hybrid architectures with Kafka Connect: You can integrate Pub/Sub and Managed Service for Apache Kafka using the managed Kafka Connect feature. There are two types of connectors:

Source Connector: Pull messages from Pub/Sub topics and publish them to Kafka topics.

For example during the Galactic Grand Prix a Pub/Sub source Connector could pull real-time player chat messages from a Pub/Sub topic where they are initially ingested for broader analysis. These messages are then pushed to a Kafka topic, allowing a legacy, on-premises sentiment analysis engine (built years ago on Kafka Streams) to process them for immediate toxicity detection and moderation.

Sink Connector: Consume messages from Kafka topics and publish them to Pub/Sub topics for consumption by other Google Cloud services.

For example, a Pub/Sub Sink Connector could consume aggregated, low-latency match statistics (like lap times or percentage of track completions) from a Kafka topic. This data might be generated by specialized Kafka-based stream processing applications on a hybrid cloud setup. The connector then publishes these statistics to a Pub/Sub topic, enabling various Google Cloud services like BigQuery (for historical analysis) or Dataflow (for further transformation before display on real-time dashboards) to easily consume them.

Pub/Sub core concepts

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `174286e9ef274349` | Provenance: `recovered_local_resource`

A Pub/Sub system allows a Publisher (like the game servers in the Galactic Grand Prix) to send messages (game events) to a designated Topic ("game events"). Users (such as our Dataflow jobs for ETL or streaming AI/ML) first create a Subscription (ie- real_time_etl_sub) that is a unique queue linked to that topic, to receive these messages. Pub/Sub handles the message delivery based on the subscription type:

•

For Pull or Push subscriptions, subscriber applications must actively consume the data.

•

For BigQuery or Cloud Storage subscriptions, Pub/Sub automatically exports the messages to the specified destination. This process doesn't require an active subscriber application to handle the data transfer.

Click each button to expand the four subscription methods that subscribers can use to receive messages:

Pull subscription
Push subscription
BigQuery subscription
Cloud Storage subscription

The following video describes how Pub/Sub messages are published and pulled with the Google Cloud CLI as well as with the Python client library.

Click the play button to watch the video.

Play video

Beyond it's ability to handle a wide range of use cases within a single, unified messaging service making it highly optimized for architectures ranging from real-time applications to large-scale data warehousing, Pub/Sub has another unique and special feature.

One of the most valuable benefits of Pub/Sub is its ability to decouple services.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `40cc435cfc891ded` | Provenance: `recovered_local_resource`

Pub/Sub supports flexible message distribution patterns which are directly and fundamentally connected to its ability to decouple services. The core of this relationship lies in how Pub/Sub acts like an intermediary, allowing components to communicate without needing to know anything about each other which is crucial for various architectural needs.

Below you'll explore three examples of flexible messaging patterns within Pub/Sub.

STRAIGHT THROUGH
FAN OUT
FAN IN

The simplest pattern. Imagine a pizza shop with one phone line. When a customer calls, one person can take the order.

Publisher: The customer calling in the order.

Topic: The single phone line.

Subscriber: The single employee who takes the order.

This image illustrates three common messaging patterns in a Pub/Sub system: straight-through, where a single publisher sends messages to a single subscriber; fan-in, where multiple publishers send messages to a single topic; and fan-out, where one publisher sends messages to multiple subscribers.

Choosing between the push and pull delivery models provides the fundamental mechanism for how your subscribers receive data. But in any real-world data pipeline, receiving a message is only half the battle. This next section covers the features that elevate Pub/Sub from a simple message queue to a managed, production-grade messaging backbone.

As a data engineer, you know that things go wrong. Messages can arrive malformed, downstream systems can fail, or specific events may need to be processed in strict order. These advanced capabilities for things like direct BigQuery integration, complex ETL, import topics, and single message transforms are the built-in tools that solve these problems, saving you from having to build complex workarounds in your own applications.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `78fb21c9f7f2de7d` | Provenance: `recovered_local_resource`

Pub/Sub integrations and advanced features: Data integration

Click each button to learn more about how Pub/Sub solves problems.

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

Pub/Sub integrations and advanced features: Delivery and reliability

Push vs. pull
Exactly-once delivery
Message filtering
Message ordering
Dead-letter topics (DLTs)

While Pub/Sub is an ideal starting point for new cloud-native applications, many organizations migrate to Google Cloud with existing workloads in an open-source ecosystem.

This brings us to Managed Service for Apache Kafka, the leading choice for teams prioritizing API consistency and workload portability.

Managed Service for Apache Kafka core concepts

In Kafka, a Producer ("like some of our legacy game systems) publishes records (game events) to a designated Topic ("legacy_game_data"). These topics are divided into partitions, which are ordered, immutable sequences of records. Consumers (such as our Dataflow ML pipelines) then subscribe to one or more topics and read messages from them. Consumers typically belong to a Consumer Group, where each message from a topic's partitions is delivered to only one consumer within that group, enabling parallel processing and fault tolerance. Consumers manage their own offset (their position in the log for each partition), allowing them to control which messages they read and to re-read past messages if needed.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `96c43591a29b0efe` | Provenance: `recovered_local_resource`

Consumers can receive messages via one main delivery method: the pull-based method. This means that a consumer client actively requests or "pulls" messages from a Kafka broker, rather than the broker "pushing" messages to the consumer. Here, the consumer is in control of when and how many messages it consumes, which allows for flexible and efficient consumption rates.

Click through the numbers below to learn more about each core concept of Managed Service for Apache Kafka.

A clearer visual of how these services relate to one another can be seen below.

This image shows how Managed Service for Apache Kafka and Pub/Sub relate to one another.

AI and ML integration

Both Pub/Sub and Managed Service for Apache Kafka are crucial for building modern, event-driven ML systems by decoupling data ingestion from model processing. Watch the videos below to explore how these messaging systems integrate with Agent Platform to build intelligent, event-driven applications.

Click the play button to see how Pub/Sub and Agent Platform can be used together for a real-time online ad bidding use case in the Galactic Grand Prix.

Play video

Click the play button to watch this next video highlighting a real-time anti cheat use case in the Galactic Grand Prix using Managed Service for Apache Kafka and Agent Platform.

Play video

Let's review!

Match each of the four items on the left with the single description that most accurately defines it.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `1b2cdcbae4e34ae2` | Provenance: `recovered_local_resource`

Pub/Sub topic
Selectable item
Kafka partition
Selectable item
Pub/Sub
Selectable item
Managed Service for Apache Kafka
Selectable item
A globally distributed, serverless messaging service that provides at-least-once message delivery (with the option to configure exactly-once delivery) and automatic scaling, ideal for new cloud-native applications.
Selectable item
A fully managed service that preserves open-source API compatibility, making it ideal for migrating existing Kafka-dependent applications to the cloud with minimal code changes.
Selectable item
A named resource to which publishers send messages. This service automatically manages the sharding and scaling needed to handle the volume of messages.
Selectable item
An ordered, immutable log of records. It is the fundamental unit of parallelism, and data is distributed across these to scale a topic.
Selectable item
SUBMIT

Correct

You now have the foundation to select the right "front door" for your data. However, ingesting events is only the beginning. Once your data is flowing, the real challenge is to process, transform, and enrich it in real-time to unlock its value.

Lab: Stream Data with Pipelines - Esports Use Case

While this lab is not required for completion of the course, you will gain valuable experience and it's recommended to give it a try! In this lab, game data is streamed to Pub/Sub (from a simulator used later in the course), and then Dataflow processes that Data and places it in BigQuery.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `6d85f5938249f9f9` | Provenance: `recovered_local_resource`

In the next section, you will dive into Dataflow, the fully managed processing engine that serves as the heart of your streaming pipeline. You will learn how Dataflow consumes data from sources like Pub/Sub and Managed Service for Apache Kafka to perform everything from simple transformations to complex, stateful aggregations, turning your raw data streams into actionable intelligence.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
Architectural considerations for Pub/Sub and Managed Service for Apache Kafka

To begin building your pipeline, the focus is on the ingestion and message broker components. These will lay the foundation for all downstream processing, analytics, storage, and machine learning so it's important the tool you choose is resilient and robust. This is where ingestion services like Pub/Sub and Managed Service for Apache Kafka come into play.

In a streaming data pipeline, data is in motion and constantly generated by sources like web clicks, financial transactions, and IoT devices. For Cymbal Gaming's Galactic Grand Prix use case, the data streaming in is in-game telemetry data, live broadcast and audience data, match outcomes, and tournament/market data.

The video below introduces Pub/Sub and Managed Service for Apache Kafka, and ways to begin thinking through which managed service best fits the architecture your use case needs.

Click the play button to watch the video.

Play video

Choose your streaming champion

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `cf413dd679a9b0d6` | Provenance: `recovered_local_resource`

One of the main reasons engineers choose Pub/Sub is because it's a fully managed, serverless messaging service where Google handles all of your underlying infrastructure, scaling, and maintenance, and it works seamlessly with other Google Cloud products. They choose Managed Service for Apache Kafka, on the other hand, because it is compatible with their existing systems, skills, or requirements (like Spark or KRaft).

Here are the important distinctions in more detail:

Key Points

Pub/Sub

Managed Service for Apache Kafka

Managed vs. serverless

Pub/Sub is a serverless, "no-ops" service.

You still configure cluster resources like vCPUs and memory, but Google handles the difficult parts like automatic broker sizing, cluster creation, storage management, and rebalancing to save time and reduce costs.

Scalability

Scales automatically without limits or manual intervention.

You adjust the vCPU count and memory, and the service automatically provisions or scales brokers to meet demand.

Message retention

Primarily a message buffer with a default retention of 7 days (extendable to 31 days) and a 'seek' feature is used to replay messages.

Designed as a persistent log and can retain messages for long periods of time (even forever) allowing consumers to replay data from any offset.

Ordering and deduplication

Provides at-least-once delivery by default but offers exactly-once delivery which you can enable on a subscription. It offers ordering keys to maintain the order of messages with the same key.

Guarantees message order within a partition and can be configured for exactly-once processing.

Ecosystem integration

Offers seamless, native integration with other Google Cloud services like Dataflow, Cloud Storage, Cloud Run functions, and BigQuery.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `64fdd6938df3d781` | Provenance: `recovered_local_resource`

Provides portability with the open-source Kafka API and a vast ecosystem of connectors, making it ideal for multi-cloud or hybrid strategies. It includes managed Kafka Connect for easier integration with services like BigQuery and Cloud Storage.

High-level architectural comparison of Pub/Sub and Managed Service for Apache Kafka

The left side of the image shows the Pub/Sub architecture. Data from various sources (such as mobile devices or databases) is sent to a central Pub/Sub Topic. From there, the messages are delivered to different types of subscribers, including Cloud Run functions, BigQuery, a Dataflow Job, or a Managed Kafka Instance. This shows Pub/Sub's role as a simple, global messaging service that decouples data producers from consumers.

The right side of the image shows the architecture for Managed Service for Apache Kafka. Data from various sources is sent to a Managed Service for Apache Kafka Cluster. The cluster consists of multiple Broker VMs running within a Google-managed Kafka cluster. The data can then be consumed by other services, such as a Managed Kafka Connect Cluster which is shown feeding data to a BigQuery Data Warehouse. This diagram highlights Kafka's cluster-based architecture and its integration with other Google Cloud services.

Understanding integration points and use cases

While Pub/Sub and Kafka both handle real-time data streaming, they excel in different scenarios.

•

Pub/Sub as the ingestion layer: For new cloud-native applications on Google Cloud, Pub/Sub is the recommended choice for ingesting real-time data because it is fully managed and tightly integrated with Google Cloud products.

In the Galactic Grand Prix, Pub/Sub is perfect for the initial, rapid ingestion of raw gameplay events for real-time dashboards.

•

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `0e6638cde4ec6af7` | Provenance: `recovered_local_resource`

Managed service for Apache Kafka for portability and existing workloads: This service is the ideal choice if you need to migrate existing Kafka applications to Google Cloud with minimal code changes, require the specific features of the Kafka ecosystem, or want to maintain a consistent API across hybrid or multi-cloud environments.

For the Galactic Grand Prix, if existing internal scripts were built on the Kafka API they could be pointed to the managed service, preserving years of investment while offloading infrastructure management to Google.

•

Hybrid architectures with Kafka Connect: You can integrate Pub/Sub and Managed Service for Apache Kafka using the managed Kafka Connect feature. There are two types of connectors:

Source Connector: Pull messages from Pub/Sub topics and publish them to Kafka topics.

For example during the Galactic Grand Prix a Pub/Sub source Connector could pull real-time player chat messages from a Pub/Sub topic where they are initially ingested for broader analysis. These messages are then pushed to a Kafka topic, allowing a legacy, on-premises sentiment analysis engine (built years ago on Kafka Streams) to process them for immediate toxicity detection and moderation.

Sink Connector: Consume messages from Kafka topics and publish them to Pub/Sub topics for consumption by other Google Cloud services.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `7e7362b701936128` | Provenance: `recovered_local_resource`

For example, a Pub/Sub Sink Connector could consume aggregated, low-latency match statistics (like lap times or percentage of track completions) from a Kafka topic. This data might be generated by specialized Kafka-based stream processing applications on a hybrid cloud setup. The connector then publishes these statistics to a Pub/Sub topic, enabling various Google Cloud services like BigQuery (for historical analysis) or Dataflow (for further transformation before display on real-time dashboards) to easily consume them.

Pub/Sub core concepts

A Pub/Sub system allows a Publisher (like the game servers in the Galactic Grand Prix) to send messages (game events) to a designated Topic ("game events"). Users (such as our Dataflow jobs for ETL or streaming AI/ML) first create a Subscription (ie- real_time_etl_sub) that is a unique queue linked to that topic, to receive these messages. Pub/Sub handles the message delivery based on the subscription type:

•

For Pull or Push subscriptions, subscriber applications must actively consume the data.

•

For BigQuery or Cloud Storage subscriptions, Pub/Sub automatically exports the messages to the specified destination. This process doesn't require an active subscriber application to handle the data transfer.

Click each button to expand the four subscription methods that subscribers can use to receive messages:

Pull subscription
Push subscription
BigQuery subscription
Cloud Storage subscription

The following video describes how Pub/Sub messages are published and pulled with the Google Cloud CLI as well as with the Python client library.

Click the play button to watch the video.

Play video

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `15a2e793bde41c04` | Provenance: `recovered_local_resource`

Beyond it's ability to handle a wide range of use cases within a single, unified messaging service making it highly optimized for architectures ranging from real-time applications to large-scale data warehousing, Pub/Sub has another unique and special feature.

One of the most valuable benefits of Pub/Sub is its ability to decouple services.

Pub/Sub supports flexible message distribution patterns which are directly and fundamentally connected to its ability to decouple services. The core of this relationship lies in how Pub/Sub acts like an intermediary, allowing components to communicate without needing to know anything about each other which is crucial for various architectural needs.

Below you'll explore three examples of flexible messaging patterns within Pub/Sub.

STRAIGHT THROUGH
FAN OUT
FAN IN

The simplest pattern. Imagine a pizza shop with one phone line. When a customer calls, one person can take the order.

Publisher: The customer calling in the order.

Topic: The single phone line.

Subscriber: The single employee who takes the order.

This image illustrates three common messaging patterns in a Pub/Sub system: straight-through, where a single publisher sends messages to a single subscriber; fan-in, where multiple publishers send messages to a single topic; and fan-out, where one publisher sends messages to multiple subscribers.

Choosing between the push and pull delivery models provides the fundamental mechanism for how your subscribers receive data. But in any real-world data pipeline, receiving a message is only half the battle. This next section covers the features that elevate Pub/Sub from a simple message queue to a managed, production-grade messaging backbone.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `30cf0007083b1a55` | Provenance: `recovered_local_resource`

As a data engineer, you know that things go wrong. Messages can arrive malformed, downstream systems can fail, or specific events may need to be processed in strict order. These advanced capabilities for things like direct BigQuery integration, complex ETL, import topics, and single message transforms are the built-in tools that solve these problems, saving you from having to build complex workarounds in your own applications.

Pub/Sub integrations and advanced features: Data integration

Click each button to learn more about how Pub/Sub solves problems.

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

Pub/Sub integrations and advanced features: Delivery and reliability

Push vs. pull
Exactly-once delivery
Message filtering
Message ordering
Dead-letter topics (DLTs)

While Pub/Sub is an ideal starting point for new cloud-native applications, many organizations migrate to Google Cloud with existing workloads in an open-source ecosystem.

This brings us to Managed Service for Apache Kafka, the leading choice for teams prioritizing API consistency and workload portability.

Managed Service for Apache Kafka core concepts

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `f190691dcc37796a` | Provenance: `recovered_local_resource`

In Kafka, a Producer ("like some of our legacy game systems) publishes records (game events) to a designated Topic ("legacy_game_data"). These topics are divided into partitions, which are ordered, immutable sequences of records. Consumers (such as our Dataflow ML pipelines) then subscribe to one or more topics and read messages from them. Consumers typically belong to a Consumer Group, where each message from a topic's partitions is delivered to only one consumer within that group, enabling parallel processing and fault tolerance. Consumers manage their own offset (their position in the log for each partition), allowing them to control which messages they read and to re-read past messages if needed.

Consumers can receive messages via one main delivery method: the pull-based method. This means that a consumer client actively requests or "pulls" messages from a Kafka broker, rather than the broker "pushing" messages to the consumer. Here, the consumer is in control of when and how many messages it consumes, which allows for flexible and efficient consumption rates.

Click through the numbers below to learn more about each core concept of Managed Service for Apache Kafka.

A clearer visual of how these services relate to one another can be seen below.

This image shows how Managed Service for Apache Kafka and Pub/Sub relate to one another.

AI and ML integration

Both Pub/Sub and Managed Service for Apache Kafka are crucial for building modern, event-driven ML systems by decoupling data ingestion from model processing. Watch the videos below to explore how these messaging systems integrate with Agent Platform to build intelligent, event-driven applications.

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `acaefa7b2f1c7c75` | Provenance: `recovered_local_resource`

Click the play button to see how Pub/Sub and Agent Platform can be used together for a real-time online ad bidding use case in the Galactic Grand Prix.

Play video

Click the play button to watch this next video highlighting a real-time anti cheat use case in the Galactic Grand Prix using Managed Service for Apache Kafka and Agent Platform.

Play video

Let's review!

Match each of the four items on the left with the single description that most accurately defines it.

Pub/Sub topic
Selectable item
Pub/Sub
Selectable item
Kafka partition
Selectable item
Managed Service for Apache Kafka
Selectable item
A globally distributed, serverless messaging service that provides at-least-once message delivery (with the option to configure exactly-once delivery) and automatic scaling, ideal for new cloud-native applications.
Selectable item
A fully managed service that preserves open-source API compatibility, making it ideal for migrating existing Kafka-dependent applications to the cloud with minimal code changes.
Selectable item
A named resource to which publishers send messages. This service automatically manages the sharding and scaling needed to handle the volume of messages.
Selectable item
An ordered, immutable log of records. It is the fundamental unit of parallelism, and data is distributed across these to scale a topic.
Selectable item
SUBMIT

Correct

You now have the foundation to select the right "front door" for your data. However, ingesting events is only the beginning. Once your data is flowing, the real challenge is to process, transform, and enrich it in real-time to unlock its value.

Lab: Stream Data with Pipelines - Esports Use Case

### [recovered_html_bundle] html_bundle: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `db40766eac368071` | Provenance: `recovered_local_resource`

While this lab is not required for completion of the course, you will gain valuable experience and it's recommended to give it a try! In this lab, game data is streamed to Pub/Sub (from a simulator used later in the course), and then Dataflow processes that Data and places it in BigQuery.

In the next section, you will dive into Dataflow, the fully managed processing engine that serves as the heart of your streaming pipeline. You will learn how Dataflow consumes data from sources like Pub/Sub and Managed Service for Apache Kafka to perform everything from simple transformations to complex, stateful aggregations, turning your raw data streams into actionable intelligence.

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `14d6ca7d67412885` | Provenance: `visible_rise_state_not_full_coverage`

# Architectural considerations for Pub/Sub and Managed Service for Apache Kafka

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
Identificador Rise: `E_tXc9xTIioeCuejYZqDH6j96cFFSx0q`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmehxcxzp001207ewehxc8cjf`

To begin building your pipeline, the focus is on the ingestion and message broker components. These will lay the foundation for all downstream processing, analytics, storage, and machine learning so it's important the tool you choose is resilient and robust. This is where ingestion services like Pub/Sub and Managed Service for Apache Kafka come into play.

In a streaming data pipeline, data is in motion and constantly generated by sources like web clicks, financial transactions, and IoT devices. For Cymbal Gaming's Galactic Grand Prix use case, the data streaming in is in-game telemetry data, live broadcast and audience data, match outcomes, and tournament/market data.

## Bloque `cmeixub1703s807l6ezxa8qkl`

The video below introduces Pub/Sub and Managed Service for Apache Kafka, and ways to begin thinking through which managed service best fits the architecture your use case needs.

Click the play button to watch the video.

## Bloque `cmeixub1703s907l62agae1f4`

Play video

This videos highlights two of the main ingestion tools used on Google Cloud and they are, Pub/Sub and Managed Service for Apache Kafka

## Bloque `cmd3g4p4m003c07cl6u3p2tyn`

Choose your streaming champion

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `a81cc1d5c1c4c105` | Provenance: `visible_rise_state_not_full_coverage`

One of the main reasons engineers choose Pub/Sub is because it's a fully managed, serverless messaging service where Google handles all of your underlying infrastructure, scaling, and maintenance, and it works seamlessly with other Google Cloud products. They choose Managed Service for Apache Kafka, on the other hand, because it is compatible with their existing systems, skills, or requirements (like Spark or KRaft).

Here are the important distinctions in more detail:

## Bloque `cmez849qs005j07m92zuh2m0q`

Key Points

Pub/Sub

Managed Service for Apache Kafka

Managed vs. serverless

Pub/Sub is a serverless, "no-ops" service.

You still configure cluster resources like vCPUs and memory, but Google handles the difficult parts like automatic broker sizing, cluster creation, storage management, and rebalancing to save time and reduce costs.

Scalability

Scales automatically without limits or manual intervention.

You adjust the vCPU count and memory, and the service automatically provisions or scales brokers to meet demand.

Message retention

Primarily a message buffer with a default retention of 7 days (extendable to 31 days) and a 'seek' feature is used to replay messages.

Designed as a persistent log and can retain messages for long periods of time (even forever) allowing consumers to replay data from any offset.

Ordering and deduplication

Provides at-least-once delivery by default but offers exactly-once delivery which you can enable on a subscription. It offers ordering keys to maintain the order of messages with the same key.

Guarantees message order within a partition and can be configured for exactly-once processing.

Ecosystem integration

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `134f93f38704e288` | Provenance: `visible_rise_state_not_full_coverage`

Offers seamless, native integration with other Google Cloud services like Dataflow, Cloud Storage, Cloud Run functions, and BigQuery.

Provides portability with the open-source Kafka API and a vast ecosystem of connectors, making it ideal for multi-cloud or hybrid strategies. It includes managed Kafka Connect for easier integration with services like BigQuery and Cloud Storage.

## Bloque `cmezadth6001007ehcy76ae33`

High-level architectural comparison of Pub/Sub and Managed Service for Apache Kafka

## Bloque `cmef5o4ds01ya07kog67j007u`

The left side of the image shows the Pub/Sub architecture. Data from various sources (such as mobile devices or databases) is sent to a central Pub/Sub Topic. From there, the messages are delivered to different types of subscribers, including Cloud Run functions, BigQuery, a Dataflow Job, or a Managed Kafka Instance. This shows Pub/Sub's role as a simple, global messaging service that decouples data producers from consumers.

The right side of the image shows the architecture for Managed Service for Apache Kafka. Data from various sources is sent to a Managed Service for Apache Kafka Cluster. The cluster consists of multiple Broker VMs running within a Google-managed Kafka cluster. The data can then be consumed by other services, such as a Managed Kafka Connect Cluster which is shown feeding data to a BigQuery Data Warehouse. This diagram highlights Kafka's cluster-based architecture and its integration with other Google Cloud services.

## Bloque `cmd4trmx0001907lsfah23t5t`

Understanding integration points and use cases

While Pub/Sub and Kafka both handle real-time data streaming, they excel in different scenarios.

## Bloque `cmd4v3k4d014907h06yo6gc2x`

•

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `fcda8bc86b3a194d` | Provenance: `visible_rise_state_not_full_coverage`

Pub/Sub as the ingestion layer: For new cloud-native applications on Google Cloud, Pub/Sub is the recommended choice for ingesting real-time data because it is fully managed and tightly integrated with Google Cloud products.

In the Galactic Grand Prix, Pub/Sub is perfect for the initial, rapid ingestion of raw gameplay events for real-time dashboards.

•

Managed service for Apache Kafka for portability and existing workloads: This service is the ideal choice if you need to migrate existing Kafka applications to Google Cloud with minimal code changes, require the specific features of the Kafka ecosystem, or want to maintain a consistent API across hybrid or multi-cloud environments.

For the Galactic Grand Prix, if existing internal scripts were built on the Kafka API they could be pointed to the managed service, preserving years of investment while offloading infrastructure management to Google.

•

Hybrid architectures with Kafka Connect: You can integrate Pub/Sub and Managed Service for Apache Kafka using the managed Kafka Connect feature. There are two types of connectors:

Source Connector: Pull messages from Pub/Sub topics and publish them to Kafka topics.

For example during the Galactic Grand Prix a Pub/Sub source Connector could pull real-time player chat messages from a Pub/Sub topic where they are initially ingested for broader analysis. These messages are then pushed to a Kafka topic, allowing a legacy, on-premises sentiment analysis engine (built years ago on Kafka Streams) to process them for immediate toxicity detection and moderation.

Sink Connector: Consume messages from Kafka topics and publish them to Pub/Sub topics for consumption by other Google Cloud services.

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `570716822706837c` | Provenance: `visible_rise_state_not_full_coverage`

For example, a Pub/Sub Sink Connector could consume aggregated, low-latency match statistics (like lap times or percentage of track completions) from a Kafka topic. This data might be generated by specialized Kafka-based stream processing applications on a hybrid cloud setup. The connector then publishes these statistics to a Pub/Sub topic, enabling various Google Cloud services like BigQuery (for historical analysis) or Dataflow (for further transformation before display on real-time dashboards) to easily consume them.

## Bloque `cmd3jmxjz006i07ds6836b0s2`

Pub/Sub core concepts

A Pub/Sub system allows a Publisher (like the game servers in the Galactic Grand Prix) to send messages (game events) to a designated Topic ("game events"). Users (such as our Dataflow jobs for ETL or streaming AI/ML) first create a Subscription (ie- real_time_etl_sub) that is a unique queue linked to that topic, to receive these messages. Pub/Sub handles the message delivery based on the subscription type:

## Bloque `cmfmtdmze07xc06f8ek331zxw`

•

For Pull or Push subscriptions, subscriber applications must actively consume the data.

•

For BigQuery or Cloud Storage subscriptions, Pub/Sub automatically exports the messages to the specified destination. This process doesn't require an active subscriber application to handle the data transfer.

## Bloque `cmflfybce01mz07jld8v3d9te`

Click each button to expand the four subscription methods that subscribers can use to receive messages:

## Bloque `cmflfybce01n007jlcoo25s9y`

Pull subscription
Push subscription
BigQuery subscription
Cloud Storage subscription

### Estado visible: Pull subscription

Pull subscription

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `8a6a6f5686650d49` | Provenance: `visible_rise_state_not_full_coverage`

This is where the subscriber application actively requests (pulls) messages from the Pub/Sub service when it is ready to process them. This model provides the subscriber with more control over the message consumption rate.

Push subscription
BigQuery subscription
Cloud Storage subscription

### Estado visible: Push subscription

Pull subscription
Push subscription

This service automatically sends (pushes) messages to a publicly accessible HTTP endpoint (a webhook) you specify. This is ideal for real-time applications and serverless architectures like Cloud Functions, where the subscriber is triggered by the arrival of a new message.

BigQuery subscription
Cloud Storage subscription

### Estado visible: BigQuery subscription

Pull subscription
Push subscription
BigQuery subscription

A specialized subscription that automatically writes messages from a topic directly into a BigQuery table. This is a simple and efficient way to ingest streaming data for analytics without needing to run a separate processing job.

Cloud Storage subscription

### Estado visible: Cloud Storage subscription

Pull subscription
Push subscription
BigQuery subscription
Cloud Storage subscription

This is a specialized subscription that automatically writes messages from a topic into a Cloud Storage bucket as files.

## Bloque `cmez9p67q007207lp0a1m59iy`

The following video describes how Pub/Sub messages are published and pulled with the Google Cloud CLI as well as with the Python client library.

Click the play button to watch the video.

## Bloque `cmez9p67q007307lp2viq2726`

Play video

This video describes how Pub/Sub messages are published and pulled.

## Bloque `cmf79kfaa001d07d5acmb31m8`

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `ff13feb3c988f45b` | Provenance: `visible_rise_state_not_full_coverage`

Beyond it's ability to handle a wide range of use cases within a single, unified messaging service making it highly optimized for architectures ranging from real-time applications to large-scale data warehousing, Pub/Sub has another unique and special feature.

## Bloque `cmf75paw8001m07j75yvx6hxr`

One of the most valuable benefits of Pub/Sub is its ability to decouple services.

## Bloque `cmehuyvuj001307f31ufka9m0`

Pub/Sub supports flexible message distribution patterns which are directly and fundamentally connected to its ability to decouple services. The core of this relationship lies in how Pub/Sub acts like an intermediary, allowing components to communicate without needing to know anything about each other which is crucial for various architectural needs.

Below you'll explore three examples of flexible messaging patterns within Pub/Sub.

## Bloque `cmd3l62cf003a07icd1v165qy`

STRAIGHT THROUGH
FAN OUT
FAN IN

The simplest pattern. Imagine a pizza shop with one phone line. When a customer calls, one person can take the order.

Publisher: The customer calling in the order.

Topic: The single phone line.

Subscriber: The single employee who takes the order.

### Estado visible: FAN OUT

STRAIGHT THROUGH
FAN OUT
FAN IN

Now, imagine the pizza shop has a big screen in the kitchen. When an order comes in, the same order is displayed to everyone on the kitchen staff.

Publisher: A single employee who enters a new order into the system.

Topic: The order entry system.

Subscribers: The pizza chef, the drink station attendant, and the delivery driver all see the same order on their respective screens.

### Estado visible: FAN IN

STRAIGHT THROUGH
FAN OUT
FAN IN

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `fbadee6ff6ddfd02` | Provenance: `visible_rise_state_not_full_coverage`

Imagine that pizza shop now has orders that come from many places: a phone app, a website, and a kiosk inside the store. No matter where the order comes from, they all get sent to a single computer screen for the kitchen staff to see and fulfill.

Publishers: The app, the website, and the kiosk, all sending new orders.

Topic: The order system that receives incoming orders.

Subscriber: The single computer screen in the kitchen.

## Bloque `cmd3ly83f00ag07me3p8d2ps0`

This image illustrates three common messaging patterns in a Pub/Sub system: straight-through, where a single publisher sends messages to a single subscriber; fan-in, where multiple publishers send messages to a single topic; and fan-out, where one publisher sends messages to multiple subscribers.

## Bloque `cmehvbqoy00a208fybnaqcr17`

Choosing between the push and pull delivery models provides the fundamental mechanism for how your subscribers receive data. But in any real-world data pipeline, receiving a message is only half the battle. This next section covers the features that elevate Pub/Sub from a simple message queue to a managed, production-grade messaging backbone.

As a data engineer, you know that things go wrong. Messages can arrive malformed, downstream systems can fail, or specific events may need to be processed in strict order. These advanced capabilities for things like direct BigQuery integration, complex ETL, import topics, and single message transforms are the built-in tools that solve these problems, saving you from having to build complex workarounds in your own applications.

## Bloque `cmehvemb0001c07f37xp8geyg`

Pub/Sub integrations and advanced features: Data integration

## Bloque `cmd3m2ueo00ct07icdo6y5pse`

Click each button to learn more about how Pub/Sub solves problems.

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `42d44c606c488142` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmd3m2ueo00cu07icgcifh5uc`

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

### Estado visible: Direct BigQuery integration

Direct BigQuery integration

Stream Pub/Sub messages directly into BigQuery tables using BigQuery subscriptions, including into Lakehouse for Apache Iceberg tables.

Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

### Estado visible: Dataflow for complex ETL

Direct BigQuery integration
Dataflow for complex ETL

Dataflow is essential as an intermediary for complex transformations, validation, enrichment, or exactly-once processing between Pub/Sub and BigQuery.

Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

### Estado visible: Cloud functions

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions

Implement workflow automation.

BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

### Estado visible: BigQuery Sharing (Analytics Hub)

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)

Pub/Sub topics can be shared via BigQuery sharing.

Single message transforms (SMT)
Import topics

### Estado visible: Single message transforms (SMT)

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)

SMTs enable lightweight modifications to message data and attributes directly within Pub/Sub. One example is a JavaScript user-defined function (UDFs) for lightweight, in-stream transformations.

Import topics

### Estado visible: Import topics

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `cdc9afe57c8e6545` | Provenance: `visible_rise_state_not_full_coverage`

Direct BigQuery integration
Dataflow for complex ETL
Cloud functions
BigQuery Sharing (Analytics Hub)
Single message transforms (SMT)
Import topics

This capability makes ingesting data in a managed way seamless from cross-cloud sources like Cloud Storage, AWS MSK, AWS Kinesis, Confluent Cloud, and Azure Event Hub.

## Bloque `cmehvewxd001h07d81vpwfork`

Pub/Sub integrations and advanced features: Delivery and reliability

## Bloque `cmd4uojk800zi07h05zdkbncy`

Push vs. pull
Exactly-once delivery
Message filtering
Message ordering
Dead-letter topics (DLTs)

### Estado visible: Push vs. pull

Push vs. pull

Subscribers can either actively pull messages or receive them via push to an HTTP/S endpoint.

Exactly-once delivery
Message filtering
Message ordering
Dead-letter topics (DLTs)

### Estado visible: Exactly-once delivery

Push vs. pull
Exactly-once delivery

Pub/Sub provides exactly-once delivery for pull subscriptions within a single region by using a persistent deduplication layer to ensure messages are not redelivered after a successful acknowledgment.

Message filtering
Message ordering
Dead-letter topics (DLTs)

### Estado visible: Message filtering

Push vs. pull
Exactly-once delivery
Message filtering

Subscriptions can be configured to deliver only messages matching specific attributes.

Message ordering
Dead-letter topics (DLTs)

### Estado visible: Message ordering

Push vs. pull
Exactly-once delivery
Message filtering
Message ordering

Offers ordering within keys, though it may slightly increase latency.

Dead-letter topics (DLTs)

### Estado visible: Dead-letter topics (DLTs)

Push vs. pull
Exactly-once delivery
Message filtering
Message ordering
Dead-letter topics (DLTs)

Reroutes messages that fail processing, preventing pipeline blockage.

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `74add987822a4cfb` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmehvj1f6001g07f356whgydh`

While Pub/Sub is an ideal starting point for new cloud-native applications, many organizations migrate to Google Cloud with existing workloads in an open-source ecosystem.

## Bloque `cmehvllce001j07f37qzch1ki`

This brings us to Managed Service for Apache Kafka, the leading choice for teams prioritizing API consistency and workload portability.

## Bloque `cmd4y5gg9002h07en29o4etm1`

Managed Service for Apache Kafka core concepts

In Kafka, a Producer ("like some of our legacy game systems) publishes records (game events) to a designated Topic ("legacy_game_data"). These topics are divided into partitions, which are ordered, immutable sequences of records. Consumers (such as our Dataflow ML pipelines) then subscribe to one or more topics and read messages from them. Consumers typically belong to a Consumer Group, where each message from a topic's partitions is delivered to only one consumer within that group, enabling parallel processing and fault tolerance. Consumers manage their own offset (their position in the log for each partition), allowing them to control which messages they read and to re-read past messages if needed.

Consumers can receive messages via one main delivery method: the pull-based method. This means that a consumer client actively requests or "pulls" messages from a Kafka broker, rather than the broker "pushing" messages to the consumer. Here, the consumer is in control of when and how many messages it consumes, which allows for flexible and efficient consumption rates.

Click through the numbers below to learn more about each core concept of Managed Service for Apache Kafka.

## Bloque `cmd4ycilh01e407le5q9c38uf`

*(sin texto visible)*

## Bloque `cmereci9g002s07db6x1c1cki`

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `6ed8e297dc6d58b4` | Provenance: `visible_rise_state_not_full_coverage`

A clearer visual of how these services relate to one another can be seen below.

## Bloque `cmehm1lcq02ah07p75uwq03bo`

This image shows how Managed Service for Apache Kafka and Pub/Sub relate to one another.

## Bloque `cmehonnz2006a07er7h8mdp28`

AI and ML integration

Both Pub/Sub and Managed Service for Apache Kafka are crucial for building modern, event-driven ML systems by decoupling data ingestion from model processing. Watch the videos below to explore how these messaging systems integrate with Agent Platform to build intelligent, event-driven applications.

## Bloque `cmejign6u008c07kmgwb963zg`

Click the play button to see how Pub/Sub and Agent Platform can be used together for a real-time online ad bidding use case in the Galactic Grand Prix.

## Bloque `cmejign6u008d07km69ejcne9`

Play video

This video showcases how Pub/Sub and Agent Platform can be used together for a real-time online ad bidding use case.

## Bloque `cmf1irhtl077o07ix6x6pb7j2`

Click the play button to watch this next video highlighting a real-time anti cheat use case in the Galactic Grand Prix using Managed Service for Apache Kafka and Agent Platform.

## Bloque `cmf1irhtm077p07ix6bnwb3r6`

Play video

This video highlights a real-time anti-cheat use case in the Galactic Grand Prix using Managed Service for Apache Kafka.

## Bloque `cmfvesunt001q07fegyb7hajo`

Let's review!

## Bloque `cmfvekxmw00hz347hwg5f569k`

Match each of the four items on the left with the single description that most accurately defines it.

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `66f4e0dac09e38e4` | Provenance: `visible_rise_state_not_full_coverage`

Managed Service for Apache Kafka
Selectable item
Kafka partition
Selectable item
Pub/Sub
Selectable item
Pub/Sub topic
Selectable item
A globally distributed, serverless messaging service that provides at-least-once message delivery (with the option to configure exactly-once delivery) and automatic scaling, ideal for new cloud-native applications.
Selectable item
A fully managed service that preserves open-source API compatibility, making it ideal for migrating existing Kafka-dependent applications to the cloud with minimal code changes.
Selectable item
A named resource to which publishers send messages. This service automatically manages the sharding and scaling needed to handle the volume of messages.
Selectable item
An ordered, immutable log of records. It is the fundamental unit of parallelism, and data is distributed across these to scale a topic.
Selectable item
SUBMIT

Correct

## Bloque `cmfm27hsd005c07ctdpb1h0ec`

You now have the foundation to select the right "front door" for your data. However, ingesting events is only the beginning. Once your data is flowing, the real challenge is to process, transform, and enrich it in real-time to unlock its value.

## Bloque `cmfx14rs8000007edf444fgfo`

Lab: Stream Data with Pipelines - Esports Use Case

While this lab is not required for completion of the course, you will gain valuable experience and it's recommended to give it a try! In this lab, game data is streamed to Pub/Sub (from a simulator used later in the course), and then Dataflow processes that Data and places it in BigQuery.

## Bloque `cmfx13w2k000107bjhnm5akog`

### [rise_deep_observation] Observación: 592749
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592749
ID: `d37d5b8e0a436d7c` | Provenance: `visible_rise_state_not_full_coverage`

In the next section, you will dive into Dataflow, the fully managed processing engine that serves as the heart of your streaming pipeline. You will learn how Dataflow consumes data from sources like Pub/Sub and Managed Service for Apache Kafka to perform everything from simple transformations to complex, stateful aggregations, turning your raw data streams into actionable intelligence.

## Bloque `cmfvn9hpu008207htdat1dh7g`

*(sin texto visible)*

Imagen visible: `images/ee79cebda70a54ea.png`
Descripción:

Imagen visible: `images/54c923f8615f550e.jpg`
Descripción:

Imagen visible: `images/3069f6ef1728b5ab.png`
Descripción:

Imagen visible: `images/8219c214bbab356c.png`
Descripción:

Imagen visible: `images/6a4b9bb94d6c5bcf.png`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 05. Stream data with pipelines - Esports Use case (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/52/labs/592750

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `b51b32cc13fe4bfe` | Provenance: `extracted_page`

# GSP1298

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592750

#### Checkpoints

Create the cloud resources

Check my progress

/ 30

Retrieve the Python files and configure them

Check my progress

/ 20

Generate synthetic data and run the pipeline

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 20

Create the cloud resources

Check my progress

/ 30

Retrieve the Python files and configure them

Check my progress

/ 20

Generate synthetic data and run the pipeline

Check my progress

/ 30

Verify the results in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1298

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data based on heads-up games between two players from different teams. For example, two players will compete in one event. A winner is determined, and then points are awarded to the winning player and team. You are tasked with building a solution to handle this streamed data, leveraging a Dataflow pipeline to ingest data from Pub/Sub, transform it using Python code, and store the results in BigQuery tables. These tables will then be used to visualize the results as player and team dashboards.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `6732968534aaacef` | Provenance: `extracted_page`

You have read that Pub/Sub, Dataflow, and BigQuery can be combined to build scalable, low-latency streaming data pipelines. In this lab, you ingest data from Pub/Sub, transform and aggregate streaming metrics using Python and Apache Beam running on Dataflow, and write results into BigQuery to power real-time player and team leaderboards.

When you start the lab, the environment will contain the resources shown in the following diagram.

By the end of the lab, you will have used the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `9bf1942c69f8cf3c` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the cloud resources:**   You will use Cloud Shell commands to create the Pub/Sub topic and subscription, and the BigQuery dataset. |
| 3. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python files from the repo and configure them for your project. |
| 4. | **Generate synthetic data and run the pipeline:**   With the Python files configured for your project, you will then run the files to generate synthetic data and initiate the pipeline. The esports-simulation.py file uses Python to generate continuous Pub/Sub messages for game events. You can then run the esports-pipeline.py file. Running this file launches a Dataflow pipeline that ingests the messages, transform them, and record the results to the raw\_events, player score updates and team score updates tables in BigQuery. |
| 5. | **Verify the results in BigQuery:**   Now that you have consumed and transformed the data, and written the records to the tables in BigQuery, it is time to verify the results. You will run queries on each table to analyze and view the results. |

## Objectives

In this lab, you learn how to:

- Configure environment variables.
- Create the cloud resources.
- Retrieve Python files from the repo and modify them for your project.
- Generate synthetic data and run the pipeline.
- Verify the results in BigQuery.

Finally, you will have time to reflect on what you have learned in this lab and consider how you could address your own use cases with streaming data, and answer questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1298/gsp1298_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `00d439844df3ad1b` | Provenance: `extracted_page`

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `a470bf486557fdbd` | Provenance: `extracted_page`

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Open Cloud Shell.
2. You need to authorize use, as this is the first time you use Cloud Shell in this lab. To do this, click **Authorize** on the pop-up window.
3. Run the following commands.

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export REGION="{{{project\_0.default\_region|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
4. Run the commands below to confirm the variables are stored.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `583a8fa580d66405` | Provenance: `extracted_page`

echo ${PROJECT\_ID}
   echo ${REGION}
   echo ${BUCKET\_NAME}

## Task 2. Create the cloud resources

In this task, you will create the cloud resources including the Pub/Sub topic and subscription, and the BigQuery dataset using Cloud Shell.

### Create the cloud resources

While remaining in Cloud Shell:

1. Run the following command to create the Pub/Sub topic.

gcloud pubsub topics create esports\_events\_topic
2. Run the following command to create the Pub/Sub subscription.

gcloud pubsub subscriptions create esports\_events\_topic-sub --topic=esports\_events\_topic
3. Run the following command to create the BigQuery dataset.

bq --location=US mk --dataset esports\_analytics

### Confirm creation of resources

1. At the top of the console, there is a search function. Enter **Pub/Sub** here, and click **Pub/Sub** from the options listed. You see Pub/Sub topics listed, including the `esports_events_topic`.
2. Click on **esports\_events\_topic**, which is the topic ID. You see the Subscriptions tab appear for the topic, and the `esports_events_topic-sub` subscription is listed. This confirms you successfully created the topic and the subscription.
3. Return to the search function at the top of the console. Enter **BigQuery** here, and click **BigQuery** from the options listed. You see the Welcome to BigQuery Studio page appears with a pop-up for `Welcome to BigQuery in the Cloud Console`.
4. Click **Done**.
5. Within the Explorer pane, expand your project.
6. Notice at the bottom of the list, you see the `esports_analytics` dataset. This confirms you successfully created the BigQuery dataset.

Click **Check my progress** to verify the objective.
Create the cloud resources

## Task 3. Retrieve the Python files and configure them

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `e9592766eae3bf58` | Provenance: `extracted_page`

In this task, you retrieve the Python pipeline files from Cloud Storage, review their structure and logic, configure the scripts with your lab project and bucket settings, and save a copy to your Cloud Storage bucket.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory:

cd ~
3. Create the `esports` directory and navigate to it:

mkdir -p esports
   cd esports
4. Retrieve the Python files using the `wget` commands below:

wget https://storage.googleapis.com/spls/gsp1298/esports-simulation.py
   wget https://storage.googleapis.com/spls/gsp1298/esports-pipeline.py

You see confirmation in the terminal that both files have been downloaded.

### Review the Python script architecture

Before executing the pipeline, review how each script functions:

1. **`esports-simulation.py`**:

- Simulates continuous real-time esports match events between competing teams (`team_alpha`, `team_bravo`, `team_charli`, `team_delta`).
   - Generates standard JSON event payloads including `match_start`, `player_elimination`, and `match_end`.
   - Uses the Google Cloud Pub/Sub Publisher Client (`google.cloud.pubsub_v1.PublisherClient`) to publish serialized JSON events to the `esports_events_topic` topic.
2. **`esports-pipeline.py`**:

- Implements an Apache Beam streaming pipeline run by Google Cloud Dataflow.
   - Consumes live JSON messages from the Pub/Sub subscription `esports_events_topic-sub`.
   - Deserializes each event, extracts match telemetry, computes sliding window aggregations for player and team score leaderboards, and streams the output directly into the BigQuery `esports_analytics` dataset.

### Configure the files for your project and bucket

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `d46575e9340c49b3` | Provenance: `extracted_page`

You must configure the scripts with your project ID, region, and Cloud Storage bucket. You can do this by running the configuration commands below in Cloud Shell, or by editing the files directly in Cloud Shell Editor.

#### Method 1: Automated Configuration via Terminal (Recommended)

Run the following commands in Cloud Shell to update the project ID, bucket name, and region across both scripts:

sed -i "s/PROJECT\_ID = .\*/PROJECT\_ID = \"${PROJECT\_ID}\"/g" ~/esports/esports-simulation.py
sed -i "s/PROJECT\_ID = .\*/PROJECT\_ID = \"${PROJECT\_ID}\"/g" ~/esports/esports-pipeline.py
sed -i "s|GCS\_TEMP\_LOCATION = .\*|GCS\_TEMP\_LOCATION = \"gs://${BUCKET\_NAME}/temp\"|g" ~/esports/esports-pipeline.py
sed -i "s/REGION = .\*/REGION = \"${REGION}\"/g" ~/esports/esports-pipeline.py

#### Method 2: Manual Configuration via Cloud Shell Editor

If you prefer to edit the files manually:

1. Click **Open Editor** in the Cloud Shell toolbar.
2. In the Explorer pane, expand the `esports` folder.
3. Open `esports-pipeline.py`:
   - Set `PROJECT_ID` (around line 11) to `<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>`.
   - Set `GCS_TEMP_LOCATION` (around line 18) to `gs://<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>-bucket/temp`.
   - Set `REGION` (around line 19) to `<ql-variable key="project_0.default_region" placeHolder="Region"></ql-variable>`.
   - Save the file (**File > Save**).
4. Open `esports-simulation.py`:
   - Set `PROJECT_ID` (around line 10) to `<ql-variable key="project_0.project_id" placeHolder="Project ID"></ql-variable>`.
   - Save the file (**File > Save**).

### Save configured files to Cloud Storage

Copy your configured scripts to your lab's Cloud Storage bucket to verify your setup:

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `d38aeaf8011b624e` | Provenance: `extracted_page`

gcloud storage cp ~/esports/esports-simulation.py gs://${BUCKET\_NAME}/esports/
gcloud storage cp ~/esports/esports-pipeline.py gs://${BUCKET\_NAME}/esports/

Click **Check my progress** to verify the objective.
Retrieve the Python files and configure them

## Task 4. Generate synthetic data and run the pipeline

In this task, you will run the Python files to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Use pip to install the dependencies, specifically the Python library for Pub/Sub.

pip install google-cloud-pubsub
5. Run the simulator. This script will run continuously, sending events to your Pub/Sub topic.

python3 esports-simulation.py

You will see output indicating that events are being published in the terminal. Keep this terminal open and running.

### Confirm messages are published to the topic in the Pub/Sub console

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `c90f2cb277ac62a5` | Provenance: `extracted_page`

1. Use the search function at the top of the console. This time, search for Pub/Sub, and click **Pub/Sub** in the list.
2. Click on **esports\_events\_topic**, which is the topic ID. You see the Subscriptions tab appear for the topic, and the `esports_events_topic-sub` subscription is listed.
3. Click on **esports\_events\_topic-sub**, which is the Subscription ID.
4. On the `esports_events_topic-sub` subscription detail page, click on the **MESSAGES** tab. You see a message indicating, "Click Pull to view messages and temporarily delay message delivery to other subscribers."
5. Click **PULL**. If you see messages listed here, this confirms that messages generated by the `esports-simulation.py` file are being received by Pub/Sub. Feel free to explore one of the messages, using the **view contents** button.

### Attempt to Run the Dataflow pipeline

1. Open a new Cloud Shell tab. Click the + icon on the Cloud Shell terminal bar to open a second terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Install the Python Dependencies for Dataflow (apache-beam). In the new terminal, set up a virtual environment and install the required libraries.

python3 -m venv df-env
   source df-env/bin/activate
   pip install apache-beam[gcp]
5. Attempt to launch the Dataflow pipeline. Run the pipeline script using the command below. Make sure you've set your PROJECT\_ID and BUCKET\_NAME environment variables in this new terminal as well.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `f73d28b3e534874b` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
   python3 esports-pipeline.py \
   --project=$PROJECT\_ID \
   --region={{{project\_0.default\_region | Region}}} \
   --runner=DataflowRunner \
   --streaming \
   --temp\_location=gs://$BUCKET\_NAME/temp \
   --job\_name=esports-leaderboard-pipeline \
   --worker\_machine\_type=e2-standard-2

This command submits the job to the Dataflow service. It will take a few minutes for the job to start up and begin processing data.

However, at this point you will see a warning and an errors like these below:

**WARNING:**apache\_beam.options.pipeline\_options:Bucket specified in staging\_location has soft-delete policy enabled. To avoid being billed for unnecessary storage costs, turn off the soft delete feature on buckets that your Dataflow jobs use for temporary and staging storage. For more information, see https://cloud.google.com/storage/docs/use-soft-delete#remove-soft-delete-policy.
**ERROR:**apache\_beam.runners.dataflow.dataflow\_runner:2025-07-11T14:50:27.572Z: JOB\_MESSAGE\_ERROR: The Dataflow service agent cannot access the worker service account. Ensure that the Dataflow API is enabled for your project. In addition, verify that for the worker service account, the Dataflow service agent principal has the 'Cloud Dataflow Service Agent' role. To grant the role, see <https://cloud.google.com/iam/docs/manage-access-service-accounts#view-access>. On the Service Accounts page, select the worker service account, open the Permissions tab, and select 'Include Google-provided role grants' to verify roles. To learn more about service accounts, see <https://cloud.google.com/dataflow/docs/concepts/security-and-permissions#permissions>

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `bfdf2c00cc2ad99a` | Provenance: `extracted_page`

What do these mean? First, let's start with the WARNING.

The warning indicates that the bucket used in this lab, -bucket, must have the Soft Delete protection feature disabled. We recommend you disable it, and we will provide instuctions below to disable it.

Regarding the ERROR... Now, let's address the ERROR... What does it mean?

There are two possible causes for this error:

1. The Dataflow API is not enabled. However, at the launch of your lab, we enabled this for you. You can confirm this by going to APIs & Services.
2. The actual cause of the error is that the Dataflow Service Agent principal needs permission to access the worker service account. Specifically, the Dataflow Service Agent requires the **Cloud Dataflow Service Agent** role on the Compute Engine default service account. Below, we will include instructions to complete this task.

### Disabling Soft Delete feature on the Cloud Storage bucket

1. Use the search function at the top of the console. Search for Cloud Storage, and click the **Cloud Storage** option in the list. You see the `Overview` page appears.
2. Click **Buckets**. You see the Buckets page appears and your bucket, -bucket is displayed in the list.
3. Click on **-bucket**. You see the details page appears for the bucket.
4. Click on **Protection**. You see a list of options appears, with `Soft delete policy (for data recovery)` included.
5. Click **Disable**. You see a pop-up appears for `Disable soft delete policy`.
6. Click **Confirm**. Soft delete policy is now disabled.

### Adding the required Dataflow permissions

To grant the Dataflow Service Agent and worker service account all necessary permissions to launch and manage the pipeline:

1. In Cloud Shell (or in your terminal tab), run the following commands:

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `5336e2ad201286cb` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export PROJECT\_NUMBER=$(gcloud projects describe {{{project\_0.project\_id|set at lab start}}} --format="value(projectNumber)")
   # 1. Ensure Dataflow Service Agent identity exists and has project-level role
   gcloud beta services identity create --service=dataflow.googleapis.com --project=$PROJECT\_ID
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/dataflow.serviceAgent"
   # 2. Allow Dataflow Service Agent to act on the Compute Engine worker service account
   gcloud iam service-accounts add-iam-policy-binding \
   ${PROJECT\_NUMBER}-compute@developer.gserviceaccount.com \
   --member="serviceAccount:service-${PROJECT\_NUMBER}@dataflow-service-producer-prod.iam.gserviceaccount.com" \
   --role="roles/dataflow.serviceAgent"
   # 3. Ensure Compute Engine worker service account has Dataflow Worker role
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:${PROJECT\_NUMBER}-compute@developer.gserviceaccount.com" \
   --role="roles/dataflow.worker"

### Run the Dataflow pipeline

1. Return to Cloud Shell.
2. Confirm you are on the second terminal tab, the one for running the Dataflow pipeline (esports-pipeline.py).
3. Run the following command, once again.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `f9c4b84d0d1b08f2` | Provenance: `extracted_page`

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
   python3 esports-pipeline.py \
   --project=$PROJECT\_ID \
   --region={{{project\_0.default\_region | Region}}} \
   --runner=DataflowRunner \
   --streaming \
   --temp\_location=gs://$BUCKET\_NAME/temp \
   --job\_name=esports-leaderboard-pipeline \
   --worker\_machine\_type=e2-standard-2

This time you should see a message indicating, "Autoscaling is enabled for Dataflow Streaming Engine. Workers will scale between 1 and 100 unless maxNumWorkers is specified."

This means that you have overcome the soft delete warning, and the Cloud Dataflow Service Agent error.

### Access the Dataflow Service and observe the Pipeline

1. Use the search function at the top of the console to search for and select the Dataflow service. You see the Jobs page appears, with two Jobs of the same name. One is running and the other failed.
2. Click on the running job. You see the job graph appears. At the bottom of the page, you see the Logs pane.
3. Expand the Logs pane. You see tabs for JOB LOGS and WORKER LOGS.
4. Click **WORKER LOGS**.
5. Review the logs provided here. If you see logs for indicating the raw\_events, player\_score\_updates and/or team\_score\_updates tables created, you can move on to the next task.

**Note:** It may take 5 to 7 minutes to see these logs for the tables being created.

Click **Check my progress** to verify the objective.
Generate synthetic data and run the pipeline

## Task 5. Verify the results in BigQuery

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `53979761c7fa3e8b` | Provenance: `extracted_page`

In this task, you will run SQL queries to verify the results of the processed messages. To accomplish this, you will create two views, and then query the views to display the player and team leaderboards. You will also take time to reflect on how Looker could be used to enhance the leaderboard visualizations.

### Create the views in BigQuery

1. Return to BigQuery.
2. In the explorer, expand your project and select the `esports_analytics` dataset.
3. Click the **+** (plus) to create a new query.
4. In the query tab provided, enter the following query.

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `18c78b2d0593d1c1` | Provenance: `extracted_page`

-- Query 1: Create the Player Leaderboard View
   -- This view finds the most recent score for each player and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.player\_leaderboard\_live` AS
   SELECT
   -- Use the RANK() window function to calculate the rank in real-time
   RANK() OVER (ORDER BY total\_score DESC) as rank,
   player\_id,
   total\_score,
   last\_updated
   FROM (
   -- This subquery gets only the single most recent score for each player
   SELECT
   player\_id,
   total\_score,
   last\_updated,
   ROW\_NUMBER() OVER (PARTITION BY player\_id ORDER BY last\_updated DESC) as rn
   FROM
   `esports\_analytics.player\_score\_updates`
   )
   WHERE rn = 1;
   -- Query 2: Create the Team Leaderboard View
   -- This view finds the most recent score for each team and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.team\_leaderboard\_live` AS
   SELECT
   -- Use the RANK() window function to calculate the rank in real-time
   RANK() OVER (ORDER BY total\_wins DESC) as rank,
   team\_id,
   total\_wins,
   last\_updated
   FROM (
   -- This subquery gets only the single most recent score for each team
   SELECT
   team\_id,
   total\_wins,
   last\_updated,
   ROW\_NUMBER() OVER (PARTITION BY team\_id ORDER BY last\_updated DESC) as rn
   FROM
   `esports\_analytics.team\_score\_updates`
   )
   WHERE rn = 1;

This query creates two views: one for the player leaderboard and the other for the team leaderboard. It will find the most recent scores for the player and the team, and rank them accordingly.

### Run a query to display the player leaderboard

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

SELECT \* FROM `esports\_analytics.player\_leaderboard\_live` ORDER BY rank;

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `c86a9e9342695e7e` | Provenance: `extracted_page`

### Run a query to display the team leadeboard

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

SELECT \* FROM `esports\_analytics.team\_leaderboard\_live` ORDER BY rank;

### Time to reflect

Using your journal, answer the following questions:

1. Which player is currently in the lead?
2. Which team is currently in the lead?

Click **Check my progress** to verify the objective.
Verify the results in BigQuery

## Congratulations!

You have generated Google Cloud resources to support your esports Dataflow pipeline, including a Pub/Sub topic and subscription, a BigQuery dataset, tables, and views, and the pipeline itself using simulated streaming data generated from Python scripts. You are becoming more confident with Google Cloud each day and can use Pub/Sub, Dataflow, and BigQuery to build and operate scalable streaming data pipelines.

### Next steps / learn more

- [Overview of Dataflow](https://cloud.google.com/dataflow/docs/overview)
- [BigQuery streaming ingestion](https://cloud.google.com/bigquery/docs/streaming-data-into-bigquery)
- [Google Cloud Pub/Sub documentation](https://cloud.google.com/pubsub/docs)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual last updated on October 15, 2026**

**Lab last tested on October 15, 2026**

### [page] GSP1298
Source: https://www.skills.google/paths/16/course_templates/52/labs/592750
ID: `ccf28c8f362e2c44` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 06. Quiz 1: Pub/Sub and Managed Service for Apache Kafka (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/52/quizzes/592751

### [page] Product deep dives - Quiz 1: Pub/Sub and Managed Service for Apache Kafka | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/quizzes/592751
ID: `dfc8310c5a0ed400` | Provenance: `extracted_page`

# Product deep dives - Quiz 1: Pub/Sub and Managed Service for Apache Kafka | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/quizzes/592751

### Quiz 1: Pub/Sub and Managed Service for Apache Kafka

Previous

Next

## 07. Dataflow: The processing powerhouse (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752

### [page] Product deep dives - Dataflow: The processing powerhouse | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `0223d9e0413ec60c` | Provenance: `extracted_page`

# Product deep dives - Dataflow: The processing powerhouse | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [recovered_html_bundle] html_bundle: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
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

### [rise_deep_observation] Observación: 592752
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592752
ID: `94eea47bb37b4774` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/de38146c439b879e.jpg`
Descripción:

Imagen visible: `images/2c79873dd35c032e.jpg`
Descripción:

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 08. Use Apache Beam and Bigtable to Enrich esports DLC Data (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/52/labs/592753

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `20b9f72e1b1220b9` | Provenance: `extracted_page`

# GSP1345

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592753

#### Checkpoints

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1345

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development
team are building a new esports game, "Galactic Grand Prix." The game produces
real-time data based on heads-up games between two players from different
teams. For example, two players compete in an event, a winner is determined, and
points are awarded to the winning player and team. You are tasked with creating
recommendations for DLC purchase data. If a player purchases DLC for their
character in Galactic Grand Prix, you offer them other items based on what other
competitors purchase.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `b43011ad6edab397` | Provenance: `extracted_page`

You have read about Pub/Sub and know how to use it with streaming data in Google
Cloud. You have also read about Dataflow (Google Cloud's managed Apache Beam
service) and Bigtable, a NoSQL database on Google Cloud. You suspect that you
can use these services with a Jupyter notebook to build a solution to offer
other DLC items to customers based on purchases, but you are not sure where to
start.

The following table lists the tasks that you perform in this lab:

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `6110363cddc65569` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | **Create Google Cloud resources:** In this task, you create the Pub/Sub topic, subscription, and Bigtable instance. You create the table later in the notebook. |
| 2. | **Open the notebook in Agent Platform Workbench and choose a kernel:** In this task, you open the notebook in Agent Platform Workbench and select the Python 3 kernel. |
| 3. | **Install packages and configure the notebook for your project:**   You use various Python libraries in this lab, including PyTorch (as the model for tensors) and Apache Beam (to support Dataflow integration). These libraries install after your lab is provisioned, and you reference them in the Jupyter notebook throughout the lab. You also configure the notebook to access resources in your project, such as the Cloud Storage bucket provided to you at lab launch. |
| 4. | **Train the model:**   In this task, you train the [PyTorch model](https://cloud.google.com/vertex-ai/docs/start/pytorch) with Galactic Grand Prix player purchase data for DLC products, as tensors. |
| 5. | **Configure the Bigtable table and publish messages to Pub/Sub:**   In this task, you configure the Bigtable table in your instance and publish messages to your Pub/Sub subscription. |
| 6. | **Use the Bigtable enrichment handler and transform:**   In this task, you use the Bigtable enrichment handler and transform. |
| 7. | **Run inference and the pipeline:**   In this task, you use the `PyTorchModelHandlerTensor` interface to run inference, and then run the pipeline. |

## Objectives

In this lab, you learn how to perform the following tasks:

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `7a460b346ad581f9` | Provenance: `extracted_page`

- Train a PyTorch model with purchase data, represented as tensors.
- Enrich new purchases from Pub/Sub with demographic data.
- Recommend products to new customers using a Dataflow pipeline.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `dadc3b2c9ce28828` | Provenance: `extracted_page`

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Create the Google Cloud resources

In this task, you create the Google Cloud resources that support the lab,
including the Pub/Sub topic, subscription, and Bigtable instance. You use
Cloud Shell commands to create these resources to expedite the process.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `a10d4ca93c7e6b01` | Provenance: `extracted_page`

To use gcloud CLI commands effectively, first access Google Cloud Shell and set
environment variables.

### Access Cloud Shell and set environment variables

1. To open Cloud Shell, click **Activate Cloud Shell**.
2. In the pop-up window, click **Continue**, and then click **Authorize** to
   authorize Cloud Shell.
3. Run the following command:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
4. Run the following command to confirm that the variable is stored:

echo ${PROJECT\_ID}

You use this variable later in the lab.

### Create the Bigtable instance

1. Run the following command to create the Bigtable instance:

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_zone | Zone}}},nodes=1

A confirmation message indicates that the instance was created.

**Note:** You create the Bigtable table later in your Jupyter notebook.

### Create the Pub/Sub topic and subscription

1. Run the following command to create the Pub/Sub topic:

gcloud pubsub topics create customer-data

A confirmation message indicates that the Pub/Sub topic was created.

2. Run the following command to create the Pub/Sub subscription for your topic:

gcloud pubsub subscriptions create customer-data\_sub --topic=customer-data

A confirmation message indicates that the subscription was added to the topic.

Click **Check my progress** to verify the objective.
Create the Google Cloud resources.

## Task 2. Open the notebook in Agent Platform Workbench and choose kernel

### Task 2a. Open the notebook

1. In the Google Cloud console, on the Navigation menu (), click **Agent Platform > Notebooks > Workbench**.
2. Find the  instance and click on the **Open JupyterLab** button.

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `8efdd828fd4ab592` | Provenance: `extracted_page`

The JupyterLab interface for your Workbench instance opens in a new browser tab.

### Task 2b. Choose the kernel

1. Open the  file.
2. In the Select Kernel dialog, choose **Python 3 (Local)** from the list of
   available kernels.

## Task 3. Import Python packages and set environment variables

In this task, you import the necessary Python packages to use this notebook and
set environment variables.

1. In the notebook, complete the steps in the **Install packages, and configure
   the notebook** section.

For **Project ID**, use , for
   **instance\_id**, use `instance`, and for **table\_id**, use `customer_data`.
   Recall that you created the Bigtable instance in Task 1. Setting these
   values now makes sure that you can successfully complete later tasks in this
   notebook. Failure to do so might generate errors.

Click **Check my progress** to verify the objective.
Install packages and configure the notebook.

## Task 4. Train the model

In this task, you create the dataset and convert the data within it to tensors.
You then build the PyTorch model and train it with these tensors.

1. In the notebook, complete the steps in the **Train the model** section.

Click **Check my progress** to verify the objective.
Train the model.

## Task 5. Configure the Bigtable table and publish messages to Pub/Sub

In this task, you create and configure the Bigtable table with the column
families, and then load data to the table. You also publish messages to Pub/Sub.

1. In the notebook, run the cells in the **Configure the Bigtable table and
   publish messages to Pub/Sub** section.

Click **Check my progress** to verify the objective.
Configure the Bigtable table and publish messages to Pub/Sub.

## Task 6. Use the Bigtable enrichment handler and transform

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `dad7bef75cde8fbe` | Provenance: `extracted_page`

In this task, you use the Bigtable enrichment handler, a specialized connector
in your Dataflow pipeline that performs the enrichment process using Bigtable as
the data source. You also use the Bigtable enrichment transform. Think of the
Bigtable enrichment handler as the tool and the transform as the verb that
initiates it in your code.

1. In the notebook, run the cells in the **Use the Bigtable enrichment handler
   and transform** section.

Click **Check my progress** to verify the objective.
Use the Bigtable enrichment handler and transform.

## Task 7. Run inference and the pipeline

In this task, you run inference with the PyTorch model and run the Dataflow
pipeline.

1. In the notebook, run the cells in the **Run inference and the pipeline**
   section.

**Important:** After you get the three recommendations provided by the
pipeline in the last cell, as noted in the notebook, the cell continues
running. You must manually stop it. If you do not stop the cell manually, the
pipeline automatically stops when the lab environment times out.

Click **Check my progress** to verify the objective.
Run inference and the pipeline.

## Congratulations!

In this lab, you learned how to train a PyTorch model with purchase data
represented as tensors. You also learned how to enrich new purchases from
Pub/Sub with demographic data and then recommend new DLC products to customers
with your Dataflow pipeline.

### Google Cloud training and certification

### [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `28f2b0f5dc299ad6` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated: October 27, 2026**
**Lab Last Tested: October 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 09. Quiz 2: Dataflow (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/52/quizzes/592754

### [page] Product deep dives - Quiz 2: Dataflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/quizzes/592754
ID: `57e33466525c3206` | Provenance: `extracted_page`

# Product deep dives - Quiz 2: Dataflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/quizzes/592754

### Quiz 2: Dataflow

Previous

Next

## 10. BigQuery: The analytical engine (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755

### [page] Product deep dives - BigQuery: The analytical engine | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `7a684997967a091e` | Provenance: `extracted_page`

# Product deep dives - BigQuery: The analytical engine | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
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

### [recovered_html_bundle] html_bundle: 592755
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592755
ID: `ada3dbaf6b93fe1f` | Provenance: `recovered_local_resource`

View-based filtering
Table-level partition filter enforcement
IAM policy query enforcement
Slot reservation for query control

Throughout this section you've learned about the foundational strategies that make BigQuery an impressive and dynamic tool for analytics, from its efficient columnar storage to the critical, cost-saving techniques of partitioning, clustering, and query design. Now, you get to apply these concepts in a real-world scenario. In the upcoming hands-on lab, you will build an end-to-end streaming data solution for the global gaming sensation, the Galactic Grand Prix. Your challenge is to architect a pipeline that can ingest a high-velocity stream of player data, design an optimized BigQuery schema to store it, and enable the creation of the fast, cost-effective leaderboard views needed for the player dashboards.

Lab: Stream e-sports data with Pub/Sub and BigQuery

As a data engineer at Cymbal Gaming working on the Galactic Grand Prix, you and your team have been tasked with building a solution to handle the streaming data produced from the video game, including storing it somewhere to be used to create the leaderboard views for the dashboards.

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

### [rise_deep_observation] Observación: 592755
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

## 11. Stream E-sports Data with Pub/Sub and BigQuery (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/52/labs/592756

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `aca17ea59974f40c` | Provenance: `extracted_page`

# GSP1342

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592756

#### Checkpoints

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

Create the BigQuery resources

Check my progress

/ 25

Create the Pub/Sub Topic and Subscription

Check my progress

/ 25

Grant Pub/Sub IAM Permissions

Check my progress

/ 25

Verify the results in BigQuery

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1342

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data based upon heads-up games between two players from different teams. For example, two players will compete in one event. A winner is determined, and then points are awarded to the winning player and team. You have been tasked with building a solution to handle this streamed data using Pub/Sub and then store the results in tables in BigQuery. From these tables, you have been tasked with creating the leaderboard views in BigQuery which serve as the backend data structure for the dashboards.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `acda9cbed35c4c3d` | Provenance: `extracted_page`

You have read that BigQuery can directly connect to a Pub/Sub subscription and could be used for this type of use case. You have also learned that Gemini can help you along the way, for example, if you get stuck with writing a new query you could use it for help. It could even help you with suggestions to resolve issues. Using these features will help you to be more independent in your work and, perhaps, even more efficient. However, you are not sure how to get started.

When you start the lab, the environment doesn't have any resources prebuilt for you.

By the end of the lab, you use the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `a7e1186bc08fb622` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the BigQuery resources:**   You use Cloud Shell and the BigQuery console to create the BigQuery dataset and table. |
| 3. | **Create the Pub/Sub topic and subscription:**   You use the Pub/Sub console to create the topic and subscription, and then modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python file from the repository and configure it for your project. |
| 6. | **Generate synthetic data:**   With the Python file configured for your project, you run the `esports-simulation.py` file, which uses Python to generate continuous Pub/Sub messages for game events. |
| 7. | **Verify the results in BigQuery:**   Now that you have sent the data to your Pub/Sub topic, your data is captured and stored in your BigQuery table. You run queries on the table and use views to analyze the results of the games. |

## Objectives

In this lab, you learn how to perform the following tasks:

- Create the cloud resources and grant access to them.
- Retrieve the Python file from the repository and modify it for your project.
- Generate synthetic data.
- Verify the player and team results in BigQuery.

Finally, you reflect on what you have learned in this lab and consider how you can address your own use cases with streaming data by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1342/gsp1342_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `5cd86946fd4337be` | Provenance: `extracted_page`

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `9901f93f8e62638a` | Provenance: `extracted_page`

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Click **Activate Cloud Shell** to open Cloud Shell.
2. If prompted to authorize Cloud Shell, click **Continue**, and then click **Authorize**.
3. Run the following commands to set your project ID and bucket name environment variables:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|set at lab start}}}-bucket"
4. Run the following commands to confirm that the variables are stored:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `cd769cf9ade90de0` | Provenance: `extracted_page`

echo ${PROJECT\_ID}
   echo ${BUCKET\_NAME}

You use these variables later in the lab.

## Task 2. Create the BigQuery resources

In this task, you create the dataset and BigQuery table that receive the raw streaming events from Pub/Sub.

### Create the BigQuery dataset

In this subtask, you create the BigQuery dataset that acts as a container for your tables and views.

1. At the top of the Google Cloud console, use the search bar to find and navigate to **BigQuery**. The Welcome dialog appears.
2. Click **Done**.
3. In the **Data Explorer** pane, find and click your project ID ().
4. Click **View actions** (⋮) next to your project ID to open the options menu, and then select **Create dataset**.
5. In the **Create dataset** pane, configure the following settings:

- For **Dataset ID**, enter **esports\_analytics**.
   - For **Data location**, select **US (multiple regions in United States)** from the drop-down menu.
6. Leave the remaining settings as their defaults, and then click **Create dataset**. You see the new `esports_analytics` dataset appear under your project ID in the **Data Explorer** pane, which confirms that you have created the dataset.

### Create the BigQuery table

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click **View actions** (⋮) next to the dataset name, and then select **Create table**.
3. Configure the table with the following settings:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `bfc8e3f762261a37` | Provenance: `extracted_page`

- For **Table**, enter **raw\_events**.
   - Under **Schema**, click **Edit as text** and enter the following JSON array:
   [
   {"name": "event\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "match\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "game\_name", "type": "STRING", "mode": "NULLABLE"},
   {"name": "event\_type", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_a\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "team\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "player\_b\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_player\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "winner\_team\_id", "type": "STRING", "mode": "NULLABLE"},
   {"name": "timestamp", "type": "TIMESTAMP", "mode": "NULLABLE"}
   ]
4. Click **Create table**.

The `raw_events` table is created in your `esports_analytics` dataset.

Click **Check my progress** to verify the objective.
Create the BigQuery resources.

## Task 3. Create the Pub/Sub topic and subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions, and modify the subscription to direct messages from that topic to the `raw_events` table in BigQuery.

### Create the topic

1. In the Google Cloud console, use the top search bar to navigate to **Pub/Sub**.
2. Click **+ Create topic**.
3. For **Topic ID**, enter **esports\_events\_topic**.
4. Leave **Add a default subscription** selected.
5. Leave the remaining settings as their defaults.
6. Click **Create**.

The topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `1b735e79be6b0511` | Provenance: `extracted_page`

1. In the list of subscriptions, click **esports\_events\_topic-sub**.
2. Click **Edit**. You see the subscription options on the Edit subscription page.
3. For **Delivery type**, select **Write to BigQuery**.
4. For **Dataset**, select **esports\_analytics**.
5. For **Table**, enter **raw\_events**. Notice that an error message is displayed:

The Pub/Sub service agent is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.
6. To grant the required permissions to the Pub/Sub service agent to write to the `raw_events` table, click **Grant permissions**.
7. For **Schema configuration**, select **Use table schema**.
8. Leave the remaining settings as their defaults.
9. Click **Update**.

The subscription configuration is saved, and Pub/Sub directs all streaming e-sports messages to your `raw_events` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM permissions

To ensure that your solution runs smoothly, you also grant permission for the compute service account to publish messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. Click **Edit principal** for this service account. You see the Edit access pane open for the principal.
4. Click **+ Add another role**.
5. For **Select a role**, search for and select the **Pub/Sub Publisher** role.
6. Click **Save**.

The role is now assigned to the compute principal.

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `2edced5c42bc62af` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and configure them

In this task, you use `wget` in Cloud Shell to retrieve the Python file from a public Cloud Storage bucket. After retrieving the file, you open it in the Cloud Shell Editor and use the Code Assist feature of Gemini to explain how the file works. Finally, you use the Cloud Shell Editor to configure the file with details for your project.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory:

cd ~
3. Create the `esports` directory and navigate to it:

mkdir esports
   cd esports
4. Retrieve the Python file using the following `wget` command:

wget https://storage.googleapis.com/spls/gsp1342/esports-simulation.py

You see confirmation in the terminal that the file is downloaded.

### Use Code Assist to explain what the Python file does

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor and the Gemini Code Assist pane open.
2. Close the **Walkthrough** tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python file displayed.
4. Open the `esports-simulation.py` file.
5. In the **Gemini Code Assist** pane, in the **Ask Gemini** prompt field at the bottom, enter the following prompt:

Review the code in the file esports-simulation.py. Explain what this code does.

You see that Code Assist explains what the code does in detail. At a high level, the code simulates an e-sports match of events and publishes these events to a Google Cloud Pub/Sub topic.

You might see that Code Assist makes suggestions for improvement. **Do not accept the suggestions.**

### Time to reflect

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `ad3e24b5f08aab99` | Provenance: `extracted_page`

1. Considering your data and use cases, think of how you would use Python to generate
   synthetic data or collect data from your applications, and then publish this data to a
   Pub/Sub topic in your own development workflow.

**Note:** Gemini was used to assist the developer who created the `esports-simulation.py` file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.

2. Considering your data and use cases, think about how you would use Pub/Sub, and then store and analyze streamed data from Pub/Sub in BigQuery.

### Configure the file for your project

1. Around line 10, set the `PROJECT_ID` variable to your project ID by replacing the line with the following code:

PROJECT\_ID = "{{{project\_0.project\_id|set at lab start}}}"
   **Note:** If you do not modify the file for your project, you encounter errors at runtime in Cloud Shell when you run the script in the next task.
2. Save the file.

## Task 6. Generate synthetic data

In this task, you run the Python script to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to the Cloud Shell terminal.
2. Run the following command to confirm that you are in the home directory:

cd ~
3. Navigate to the `esports` directory:

cd esports
4. Use `pip` to install the Python library for Pub/Sub:

pip install google-cloud-pubsub
5. Run the simulator script, which runs continuously and sends events to your Pub/Sub topic:

python3 esports-simulation.py

You see output in the terminal indicating that events are being published.

**Important:** Keep this terminal open and running.

## Task 7. Verify the results in BigQuery

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `8bfa9d2a95318c0f` | Provenance: `extracted_page`

In this task, you confirm that the `raw_events` table is updated with new messages from the Pub/Sub subscription. First, you query the `raw_events` table. Next, you create two views and query them to display the player and team leaderboards. Finally, you reflect on how Looker can be used to enhance the leaderboard visualizations.

### Query the raw\_events table

1. Return to BigQuery.
2. In the **Data Explorer** pane, find and select the **raw\_events** table.
3. Click **Query**. A template query is provided to you.
4. Modify this query to select all records in the `raw_events` table by using the following query:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events` LIMIT 1000
5. Click **Run** to run the query. If you see records displayed, Pub/Sub is updating the table with the latest e-sports game data from the simulation.

### Create the views in BigQuery

1. In the **Data Explorer** pane, expand your project and select the **esports\_analytics** dataset.
2. Click the **+** icon to create a new SQL query.
3. In the query editor, enter and run the following query:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `9993b9eafa823e07` | Provenance: `extracted_page`

-- Query 1: Create the Player Leaderboard View
   -- This view calculates player scores from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.player\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) DESC) as rank,
   winner\_player\_id AS player\_id,
   SUM(CASE WHEN event\_type = 'match\_end' THEN 5 ELSE 1 END) AS total\_score,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_player\_id IS NOT NULL
   AND (event\_type = 'player\_elimination' OR event\_type = 'match\_end')
   GROUP BY
   winner\_player\_id;
   -- Query 2: Create the Team Leaderboard View
   -- This view calculates team wins from raw events and ranks them.
   CREATE OR REPLACE VIEW `esports\_analytics.team\_leaderboard\_live` AS
   SELECT
   RANK() OVER (ORDER BY COUNT(\*) DESC) as rank,
   winner\_team\_id AS team\_id,
   COUNT(\*) AS total\_wins,
   MAX(timestamp) AS last\_updated
   FROM
   `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_events`
   WHERE
   winner\_team\_id IS NOT NULL
   AND event\_type = 'match\_end'
   GROUP BY
   winner\_team\_id;

**Note:** The preceding queries are already templated for your project. If you run this in your own project, replace  with your actual project ID.

This query creates two views: one for the player leaderboard and the other for the team leaderboard. It finds the most recent scores for each player and team, and ranks them accordingly.

### Run a query to display the player leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `097ee06d841163b7` | Provenance: `extracted_page`

SELECT \* FROM `esports\_analytics.player\_leaderboard\_live` ORDER BY rank;

The player leaderboard is displayed with the players ranked in order from first to twelfth place based on total wins.

### Run a query to display the team leaderboard

1. Click the **+** icon to create a new SQL query.
2. In the query editor, enter and run the following query:

SELECT \* FROM `esports\_analytics.team\_leaderboard\_live` ORDER BY rank;

The teams are ranked in order from first to fourth place based on total wins.

### Time to reflect

Consider the results you found in BigQuery. This lab only used leaderboards based
upon SQL queries in BigQuery. Think about how you could build a dashboard for these
leaderboards in Looker and answer the following questions using your lab journal:

1. What would the dashboard look like?
2. Which existing BigQuery queries would you leverage?
3. Who would need access to the dashboard?
4. Do you need to modify the queries in any way to keep the Looker dashboard up
   to date?

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Congratulations!

You used a Python script to simulate game data. You also used Cloud Assist to help you explain the code in these scripts. Finally, you have generated Google Cloud resources to support your esports streaming data, including a Pub/Sub topic and subscription, a BigQuery dataset, tables, and views, to stream this data and generate reports on which players and teams are in the lead. You are becoming more confident with Google Cloud each day and can use Gemini to supplement your knowledge and skills with data engineering workflows.

### Next steps / learn more

### [page] GSP1342
Source: https://www.skills.google/paths/16/course_templates/52/labs/592756
ID: `0ee361344c542f6c` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on November 03, 2026**

**Lab Last Tested on November 03, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 12. Quiz 3: BigQuery (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/52/quizzes/592757

### [page] Product deep dives - Quiz 3: BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/quizzes/592757
ID: `0880a2314e900735` | Provenance: `extracted_page`

# Product deep dives - Quiz 3: BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/quizzes/592757

### Quiz 3: BigQuery

Previous

Next

## 13. Bigtable: The solution for operational data (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758

### [page] Product deep dives - Bigtable: The solution for operational data | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `438be4523400d4aa` | Provenance: `extracted_page`

# Product deep dives - Bigtable: The solution for operational data | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `e4fdbb393a967d7d` | Provenance: `recovered_local_resource`

## Bigtable: The solution for operational data

Bigtable: The solution for operational data

Throughout this course you've followed high-speed telemetry data from the Galactic Grand Prix. You built a pipeline that ingested that data with Pub/Sub, transformed it in real-time with Dataflow, and performed powerful, large-scale analytics with BigQuery. You just saw how to run complex, ad-hoc queries to analyze historical race performance, but what if you want to serve that data back to the game in real-time? How do you power the live leaderboards that fans are watching?

For these operational workloads that demand millions of lookups with single-digit millisecond latency we turn to the final main component of our streaming architecture: Bigtable, Google Cloud's fully managed, petabyte-scale NoSQL database service. This is where your data will land so that it's ready to be served instantly and at scale, driving the real-time applications that make the Galactic Grand Prix possible.

This image highlights Bigtable, the focus of this section, as well as where you are within the streaming data pipeline journey.

When working with streaming data on Google Cloud, a common question often arises: BigQuery or Bigtable. While both services can handle immense volumes of data, they are designed for different use cases and data access patterns. This section will help you understand when and how to use Bigtable, especially for application serving and real-time operations. This video provides a high-level overview of what each service is designed for, their core differences, and when to use them, specifically within the context of a fictional e-sports game.

Click the play button to watch the video.

Play video

Bigtable features

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `5c6fed2622c4a303` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `b0f54e88fd6943c9` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `f1b6e661d10761d5` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `122db9805b24c576` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `763162d034293c2c` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `0d7bf330360b129b` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `893aaf1b71980910` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `135f118fe7eeb6ad` | Provenance: `recovered_local_resource`

Throughout this course you've followed high-speed telemetry data from the Galactic Grand Prix. You built a pipeline that ingested that data with Pub/Sub, transformed it in real-time with Dataflow, and performed powerful, large-scale analytics with BigQuery. You just saw how to run complex, ad-hoc queries to analyze historical race performance, but what if you want to serve that data back to the game in real-time? How do you power the live leaderboards that fans are watching?

For these operational workloads that demand millions of lookups with single-digit millisecond latency we turn to the final main component of our streaming architecture: Bigtable, Google Cloud's fully managed, petabyte-scale NoSQL database service. This is where your data will land so that it's ready to be served instantly and at scale, driving the real-time applications that make the Galactic Grand Prix possible.

This image highlights Bigtable, the focus of this section, as well as where you are within the streaming data pipeline journey.

When working with streaming data on Google Cloud, a common question often arises: BigQuery or Bigtable. While both services can handle immense volumes of data, they are designed for different use cases and data access patterns. This section will help you understand when and how to use Bigtable, especially for application serving and real-time operations. This video provides a high-level overview of what each service is designed for, their core differences, and when to use them, specifically within the context of a fictional e-sports game.

Click the play button to watch the video.

Play video

Bigtable features

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `5498845d6f1587d2` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `441104dc0ac98937` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `c9b1e64195521ecd` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `0f39ae73537d68e0` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `f51b17ddbebcb1ea` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `c6f0d165a5e00557` | Provenance: `recovered_local_resource`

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

### [recovered_html_bundle] html_bundle: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `0a1a0c865b4e0eb6` | Provenance: `recovered_local_resource`

Bigtable is primarily used for running the complex SQL queries needed to train the fraud detection model in Agent Platform.

Bigtable's horizontal scalability ensures that as the number of users and transactions grows, the system can maintain its low-latency performance for feature lookups.

Agent Platform includes a built-in Bigtable instance, so no separate database setup is required.

SUBMIT

Incorrect
TAKE AGAIN

In this section you learned that Bigtable architecture is designed to handle big workloads efficiently by separating compute and storage, which allows for independent and automatic scaling. This makes Bigtable an ideal solution for applications that require fast, real-time data access and can grow with your business needs. Now, let's explore these complex concepts in a hands-on environment!

Lab: Monitor e-sports chat with Streamlit

The new e-sports game the Galactic Grand Prix supports in-game chats where players can communicate with teammates. Occasionally, there is unsportsmanlike conduct within these chats and you have been tasked with creating a solution for moderators to monitor and take action according to the terms of the end user license agreement.

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `b72065bf5313c32b` | Provenance: `visible_rise_state_not_full_coverage`

# Bigtable: The solution for operational data

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
Identificador Rise: `Mhq1Nsi8sHDntRmeGOWbjSG5F3LXVqUb`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmerqmplj002x07ba29wgetqr`

Throughout this course you've followed high-speed telemetry data from the Galactic Grand Prix. You built a pipeline that ingested that data with Pub/Sub, transformed it in real-time with Dataflow, and performed powerful, large-scale analytics with BigQuery. You just saw how to run complex, ad-hoc queries to analyze historical race performance, but what if you want to serve that data back to the game in real-time? How do you power the live leaderboards that fans are watching?

For these operational workloads that demand millions of lookups with single-digit millisecond latency we turn to the final main component of our streaming architecture: Bigtable, Google Cloud's fully managed, petabyte-scale NoSQL database service. This is where your data will land so that it's ready to be served instantly and at scale, driving the real-time applications that make the Galactic Grand Prix possible.

## Bloque `cmfobuw9g013f07l63xwj3r9c`

This image highlights Bigtable, the focus of this section, as well as where you are within the streaming data pipeline journey.

## Bloque `cmfekn6qa01kv07nchhd39yog`

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `0fe74599c4c3d68e` | Provenance: `visible_rise_state_not_full_coverage`

When working with streaming data on Google Cloud, a common question often arises: BigQuery or Bigtable. While both services can handle immense volumes of data, they are designed for different use cases and data access patterns. This section will help you understand when and how to use Bigtable, especially for application serving and real-time operations. This video provides a high-level overview of what each service is designed for, their core differences, and when to use them, specifically within the context of a fictional e-sports game.

Click the play button to watch the video.

## Bloque `cmfekn6qa01kw07nchg4cfj6n`

Play video

This video distinguishes between the two primary destinations for data inside Google Cloud: BigQuery and Bigtable.

## Bloque `cmfeklc2i003u07drducud9jj`

Bigtable features

The table below provides a clear comparison of both products and their features, further clarifying their distinct roles inside a streaming data pipeline.

## Bloque `cmf8zdrvd00iy07hkfx3v9qn7`

Feature

Bigtable

BigQuery

Data structure

Unstructured. Optimized for NoSQL queries but supports GoogleSQL. It is a key-value and wide-column database designed for high throughput, low-latency workloads. It offers a flexible schema that adapts to evolving data needs.

Structured. Optimized for SQL queries but supports flexible, semi-structured data formats. It is a serverless data platform designed for petabyte-scale analytics. It supports a flexible schema using nested and repeated fields.

Deployment scope

Global. Ready for application serving. It supports topologies from a single zone up to eight regions. Multi-region, multi-primary deployments bring data closer to customers for best latencies.

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `5106c252e028b627` | Provenance: `visible_rise_state_not_full_coverage`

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

## Bloque `cmfecdrqu001l07eo5frecbjw`

Bigtable: The big picture

## Bloque `cmf9zdjyh008g07btfezf5zrr`

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `e7b9663d9c365ad3` | Provenance: `visible_rise_state_not_full_coverage`

This image shows a real-time architecture on Google Cloud, with interactions between Pub/Sub, Dataflow, Bigtable, BigQuery, and Data Studio.

Beyond the comparison, let's consider the Galactic Grand Prix pipeline where Pub/Sub handles data movement, Dataflow provides real-time processing, and BigQuery manages massive amounts of analytics.

In this ecosystem, Bigtable provides the real-time serving layer for the analytics that BigQuery is storing. Bigtable acts as the low-latency analytics database, BigQuery serves as the enterprise data platform, and Data Studio visualizes insights by creating dashboards that query BigQuery - combining real-time streaming data from Bigtable with other business data.

Click to zoom the image.

## Bloque `cmfd2xwzh007s07ah0gzv1cl3`

Big table: Data schema

The reference architecture above establishes a complete data pipeline from raw event capture to interactive dashboards, enabling a deep dive into how a core component like Bigtable handles the data it receives. To ensure Bigtable handles that data efficiently, it is crucial to understand the principles of schema design.

This next video provides an introduction to Bigtable's data schema.

## Bloque `cmfex419000c507a5h7o841z5`

Take a look at how it achieves speed through  simplicity, GoogleSQL, and continuous materialized views.

## Bloque `cmeuermke02mj07g2f4kvf5s1`

Play video

This video explores Bigtable schema design including GoogleSQL and continuous materialized views.

## Bloque `cmfewxcvu00c107a54use9htt`

Schema design: Speed through simplicity

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `2864d24feade1109` | Provenance: `visible_rise_state_not_full_coverage`

Bigtable's low-latency, high-throughput linear scalability is a direct result of its architecture. It prioritizes massive scale over strict ACID semantics, using a simple data model to optimize performance. Throughput, measured in Queries Per Second (QPS), scales proportionally with the number of nodes, making it ideal for internet-scale workloads with unpredictable traffic spikes.

## Bloque `cmfewsptn036407ncfr7tctr9`

The image on the left highlights how Bigtable is consistently in the 99th percentile for read and write latency.

The image on the right shows some of the numbers that are possible, and how Bigtable provides massive throughput with performance scaling linearly into the thousands of nodes. For example, a 100-node cluster can handle 1 million queries per second (or QPS). As we just heard, this linear scalability makes Bigtable cost-effective for spiky workloads, as you can add or remove nodes in seconds and they become fully balanced within minutes.

## Bloque `cmfvgzkwm003p08i459d5cgud`

For more information on Bigtable schema design, check out the official documentation
(opens in a new tab)
 for best practices.

## Bloque `cmfexp00d00cb07abewdf4iw6`

Moving data between BigQuery and Bigtable

## Bloque `cmfexqc1400an07mz5eo2afy2`

A central challenge in moving your data between BigQuery and Bigtable is converting the structured data into Bigtable's wide column format. This quick demo highlights an effective row key design that combines columns from your BigQuery table that are most frequently used for lookups in WHERE clauses. This approach ensures that the row key, which serves as one of Bigtable's main indexes, is optimized to support your most common queries and access patterns.

Click the play button to watch the video.

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `f0875ac408795738` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfexqc1500ao07mzfu5q9eg2`

Play video

This demo shows how to move data between BigQuery and Bigtable.

## Bloque `cmfaazp96000o07dbcbdqho0o`

Common use cases

Having this overall data schema and flow in mind, and with a clear understanding of Bigtable features, let's take a look at some common Bigtable use cases.

## Bloque `cmfa1nryn01zv07hkdt1f9zar`

Click each tab to learn more about the use cases.

## Bloque `cmfa1nryn01zw07hk2whhdrdm`

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

In this use case, Bigtable acts as the operational application database. Insights from real-time data, processed by BigQuery continuous queries, are sent to Bigtable to be used for real-time application serving. This flow of data from the analytics platform back to the operational database showcases the reverse ETL pattern you learned about earlier.

### Estado visible: IOT AND TIME-SERIES DATA

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

Bigtable is a natural fit for both IoT and time-series data because it is optimized for ingesting, storing, and analyzing high volumes of data with low latency. In both of these use cases, Bigtable's performance is driven by its ability to retrieve data quickly based on a row-key. The key to success here is properly designed schema.

This image shows the row key - one of the most critical parts of designing a proper schema. The row key determines how data is distributed across Bigtable and therefore how efficiently your queries will run.

### Estado visible: REAL-TIME APPLICATION SERVING

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `f660ebe44d829d6b` | Provenance: `visible_rise_state_not_full_coverage`

In this use case, Bigtable acts as the operational application database. Insights from real-time data, processed by BigQuery continuous queries, are sent to Bigtable to be used for real-time application serving. This flow of data from the analytics platform back to the operational database showcases the reverse ETL pattern you learned about earlier.

### Estado visible: MACHINE LEARNING

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

For ML applications and use cases, Bigtable is a strong choice because it can store the massive datasets required for ML model training. Its fast read speeds also mean you can train a model without having to move data out of it, and you can use it for serving real-time prediction in user facing applications like product recommendations or fraud detection.

The example here uses Bigtable as the online store component of a feature store, which is a centralized repository that manages and serves data features for ML models.

### Estado visible: REAL-TIME APPLICATION SERVING

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

In this use case, Bigtable acts as the operational application database. Insights from real-time data, processed by BigQuery continuous queries, are sent to Bigtable to be used for real-time application serving. This flow of data from the analytics platform back to the operational database showcases the reverse ETL pattern you learned about earlier.

### Estado visible: ADTECH AND RETAIL

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `d942d84d3656123f` | Provenance: `visible_rise_state_not_full_coverage`

For Adtech, Bigtable enables real-time bidding platforms to process millions of requests per second and perform instant, personalized ad targeting by quickly looking up user profiles and behavioral data. For Retail, it powers real-time product recommendation engines, manages massive inventory catalogs, and supports fraud detection by ingesting and analyzing customer activity streams at high speed, ensuring the customer experience remains fast and highly personalized.

### Estado visible: IOT AND TIME-SERIES DATA

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

Bigtable is a natural fit for both IoT and time-series data because it is optimized for ingesting, storing, and analyzing high volumes of data with low latency. In both of these use cases, Bigtable's performance is driven by its ability to retrieve data quickly based on a row-key. The key to success here is properly designed schema.

This image shows the row key - one of the most critical parts of designing a proper schema. The row key determines how data is distributed across Bigtable and therefore how efficiently your queries will run.

### Estado visible: MACHINE LEARNING

REAL-TIME APPLICATION SERVING
IOT AND TIME-SERIES DATA
MACHINE LEARNING
ADTECH AND RETAIL

For ML applications and use cases, Bigtable is a strong choice because it can store the massive datasets required for ML model training. Its fast read speeds also mean you can train a model without having to move data out of it, and you can use it for serving real-time prediction in user facing applications like product recommendations or fraud detection.

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `4208f6aea6e42a4e` | Provenance: `visible_rise_state_not_full_coverage`

The example here uses Bigtable as the online store component of a feature store, which is a centralized repository that manages and serves data features for ML models.

## Bloque `cmfadn7he00cl07a73uze8lnt`

Moving data to and from Bigtable with Dataflow

So you know why Bigtable is the ideal database for these demanding, real-time applications. The next logical question is, "How do I build the pipelines to get my data there?"

While you can always write a pipeline from scratch, Dataflow provides a much more streamlined and powerful approach using templates. These templates are designed to simplify data ingestion, making it easy to feed your Bigtable instances at scale. Dataflow has two templates for Bigtable that process data continuously: Bigtable change streams to BigQuery, and Bigtable change streams to Pub/Sub.

## Bloque `cmfd2n1i603of07ipgr4t9dcq`

The following video introduces you to using templates in order to package Dataflow pipelines for deployment, making it easier to perform common data processing tasks between Bigtable and other services without needing to write or manage code.

Click the play button to watch the video.

## Bloque `cmfd2n1i603og07ip0uu9amg6`

Play video

This video explores templates as a way to package Dataflow pipelines, making it easier to perform common data processing tasks between Bigtable and other services without having to write or manage code.

## Bloque `cmfr1h1h8000707cwhly71lh8`

Monitoring and performance

While templates streamline common tasks, ensuring your pipelines perform optimally requires dedicated monitoring. Next, you'll learn about some key strategies for monitoring Bigtable and diagnosing performance issues.

Click the play button to watch the video.

## Bloque `cmfr0wjdl00da347hh94w1ujz`

Play video

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `1db066e539a369be` | Provenance: `visible_rise_state_not_full_coverage`

This video describes key strategies for monitoring Bigtable and diagnosing performance issues.

## Bloque `cmfq4t03o004207f6biwo3xg8`

Troubleshooting

If you think that Bigtable is acting as a performance bottleneck for your application, there are a variety of troubleshooting steps to try.

Flip each flashcard over to learn more. Use the arrows to navigate to the next or previous card.

## Bloque `cmfq55oxd000906db2x9obuck`

1 of 4
1 of 4
Click to flip

Comment out the code that performs Bigtable reads and writes.

Click to flip

If this resolves your performance issues, then you should examine how you are using Bigtable (schema design, connections to Bigtable, etc.). It's likely that your setup is less than optimal. If, on the other hand, the performance issue persists, the issue is probably not related to Bigtable.

### Estado visible: control 0

1 of 4
1 of 4
Click to flip

Comment out the code that performs Bigtable reads and writes.

Click to flip

If this resolves your performance issues, then you should examine how you are using Bigtable (schema design, connections to Bigtable, etc.). It's likely that your setup is less than optimal. If, on the other hand, the performance issue persists, the issue is probably not related to Bigtable.

### Estado visible: control 1

1 of 4
1 of 4
Click to flip

Comment out the code that performs Bigtable reads and writes.

Click to flip

If this resolves your performance issues, then you should examine how you are using Bigtable (schema design, connections to Bigtable, etc.). It's likely that your setup is less than optimal. If, on the other hand, the performance issue persists, the issue is probably not related to Bigtable.

## Bloque `cmfq5z01c004807fm3w865vwm`

From reactive troubleshooting to proactive workload isolation

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `bb731ddf1ae1c3ef` | Provenance: `visible_rise_state_not_full_coverage`

While the previous sections focused on optimizing performance and troubleshooting existing workloads, a more strategic approach to prevent performance contention is to isolate analytical jobs from your primary application traffic, which can be done using Bigtable Data Boost.

## Bloque `cmfr386lu001g07ekb7bc3g6r`

This image illustrates the separation between application traffic and analytical jobs using Bigtable Data Boost.

With Bigtable Data Boost you:

Can run analytics and batch jobs on your production data without impacting the performance of your main cluster.

Use isolated, serverless compute resources that access your data directly from the underlying storage.

Eliminate the need for separate analytical databases and complex ETL pipelines, which simplifies your architecture and reduces costs.

Only pay for the compute resources you use.

Click to zoom the image.

## Bloque `cmfvgkpln002t06ing34258jq`

Let's review!

## Bloque `cmfvgpzg903xk347h99sbem9r`

An organization is building a real-time fraud detection system. A machine learning model, trained and deployed on Agent Platform, needs to make a prediction for every incoming financial transaction. To do this, the model must look up historical user behavior patterns and recent transaction characteristics with single-digit millisecond latency. The system must also ingest millions of new transaction events per second.

Which of the following statements accurately describe why Bigtable is an excellent choice to support this Agent Platform-powered system? (Select all that apply)

Bigtable can be used as a low-latency online feature store, serving feature data to the Agent Platform model for real-time predictions.

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `77b9d334398d1127` | Provenance: `visible_rise_state_not_full_coverage`

Bigtable's high write throughput is ideal for ingesting the massive-scale streaming transaction data as it happens.

Bigtable is primarily used for running the complex SQL queries needed to train the fraud detection model in Agent Platform.

Bigtable's horizontal scalability ensures that as the number of users and transactions grows, the system can maintain its low-latency performance for feature lookups.

Agent Platform includes a built-in Bigtable instance, so no separate database setup is required.

SUBMIT

Incorrect
TAKE AGAIN

## Bloque `cmfx0p2vi001m07bf5a5v7nk2`

In this section you learned that Bigtable architecture is designed to handle big workloads efficiently by separating compute and storage, which allows for independent and automatic scaling. This makes Bigtable an ideal solution for applications that require fast, real-time data access and can grow with your business needs. Now, let's explore these complex concepts in a hands-on environment!

## Bloque `cmf35gfjn003907eph5dp2zx3`

Lab: Monitor e-sports chat with Streamlit

The new e-sports game the Galactic Grand Prix supports in-game chats where players can communicate with teammates. Occasionally, there is unsportsmanlike conduct within these chats and you have been tasked with creating a solution for moderators to monitor and take action according to the terms of the end user license agreement.

## Bloque `cmfvmy3e4006807h226u08b32`

*(sin texto visible)*

Imagen visible: `images/63efa85d2ced1e6e.jpg`
Descripción:

Imagen visible: `images/31c9cd7dc0901dfa.png`
Descripción:

Imagen visible: `images/be5018d0a07d0f7b.jpg`
Descripción:

Imagen visible: `images/4a5a70582e3791f3.png`
Descripción:

Imagen visible: `images/62cbd40fe45d7cb5.png`
Descripción:

### [rise_deep_observation] Observación: 592758
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592758
ID: `8040fa0288842c7d` | Provenance: `visible_rise_state_not_full_coverage`

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

## 14. Monitor E-sports Chat with Streamlit (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/52/labs/592759

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `b38485e521078334` | Provenance: `extracted_page`

# GSP1343

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592759

#### Checkpoints

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

Create the cloud resources

Check my progress

/ 20

Create the Pub/Sub Topic and Subscription

Check my progress

/ 20

Grant Pub/Sub IAM Permissions

Check my progress

/ 20

Retrieve the Python files and review them

Check my progress

/ 20

Generate synthetic data

Check my progress

/ 10

Verify the results in BigQuery

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1343

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development team are building a new e-sports game, "Galactic Grand Prix." The game produces real-time data from heads-up matches between two players from different teams, where a winner is determined and points are awarded to the winning player and team. The game also supports in-game chat so that players can communicate with teammates. Although players are aware of the End User License Agreement, they may occasionally act unsportsmanlike, especially during intense matches, which is reflected in chat messages. You have been tasked with creating a solution for moderators to monitor and take action on chat messages that break the terms of the end user license agreement.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `ac292f0c7d7d143c` | Provenance: `extracted_page`

You have explored Pub/Sub, BigQuery, Bigtable, and the Streamlit Framework (Python), identifying them as potential tools for this use case. You have also learned that Gemini can help you with the build. For example, if you get stuck with writing a new query you could use it for help. However, you are not sure how to get started.

When you start the lab, the following resources and files are provided to you.

By the end of the lab, you will have used the architecture to perform several tasks.

The following table provides a detailed explanation of each task in relation to the lab architecture.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0c7e6c7d1afc6928` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | Configure environment variables in Cloud Shell. |
| 2. | **Create the Cloud resources:**   You will use Cloud Shell commands to create the BigQuery dataset and table, and the Bigtable instance and table. |
| 3. | **Create the Pub/Sub Topic and Subscription:**   You will use the Pub/Sub console to create the topic and subscription, and modify the subscription so that it can write to your BigQuery dataset and table. |
| 4. | **Grant Pub/Sub IAM permissions:**   You will use the IAM console to grant permissions to the compute service account. |
| 5. | **Retrieve the Python files from the repo:**   In this task, you retrieve the Python files from the repo, and configure the message\_generator.py file for your project. |
| 6. | **Generate synthetic data**   With the file modified, you will then run the file. The file uses Python to generate continuous Pub/Sub messages for player chat. |
| 7. | **Create the BigQuery ML Remote Model:**  . In this task, you create an Agent Platform remote model connection to Gemini with a service account, and then use it to build your model in BigQuery. |
| 8. | **Run a continuous query to analyze chat messages:**   Now that you have sent the data to your Pub/Sub topic, your data is being captured and stored in your BigQuery table. You will run a query on the table to confirm messages are stored. Once you have confirmation the data is stored, you will create a continuous query in BigQuery using Gemini-based model to analyze each chat message as unsportsmanlike or sportsmanlike. You will then use a separate continuous query to send the unsportsmanlike chats to Bigtable. |
| 9. | **Monitor messages with your Streamlit application:**   Now that the unsportsmanlike messages are filtered and sent to

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `98826054ae2b0bb3` | Provenance: `extracted_page`

Bigtable, you will use your Streamlit application to monitor the messages and take action. |

## Objectives

In this lab, you learn how to:

- Create the cloud resources and grant access to them.
- Retrieve Python files from the repo and review them.
- Generate synthetic data.
- Create the BigQuery ML Remote Model.
- Filter unsportsmanlike messages and build your continuous queries.
- Monitor messages with a Streamlit application.

Finally, you will reflect on your learning and consider how to apply streaming data solutions to your own use cases by answering questions in your [Lab Journal](https://storage.mtls.cloud.google.com/spls/gsp1343/gsp1343_lab_journal.pdf).

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0a0e9a5a27bb08ce` | Provenance: `extracted_page`

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `78500693bbf82b86` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Configure environment variables in Cloud Shell

In this task, you configure environment variables in Cloud Shell.

1. Open Cloud Shell, by clicking **Activate Cloud Shell**.
2. Authorize use of Cloud Shell, if prompted, by clicking **Continue** and then **Authorize** in the pop-up windows.
3. Run the following command.

gcloud config set project {{{project\_0.project\_id|set at lab start}}}
4. Run the following commands.

export GCP\_PROJECT\_ID="{{{project\_0.project\_id|Project ID}}}"
   export GCP\_REGION="{{{project\_0.default\_region | Region}}}"
   export BUCKET\_NAME="{{{project\_0.project\_id|Project ID}}}-bucket"
   export GEMINI\_MODEL\_ID="{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_name}}}"
5. Run the commands below to confirm the variables are stored.

echo ${GCP\_PROJECT\_ID}
   echo ${GCP\_REGION}
   echo ${BUCKET\_NAME}
   echo ${GEMINI\_MODEL\_ID}

You will use these variables later in the lab.

## Task 2. Create the cloud resources

In this task, you will create the BigQuery Dataset and table that will receive the raw streaming events from Pub/Sub. You will also create the unsportsmanlike BigQuery table. Finally, you will create the Bigtable instance and table, which will be used with your Streamlit application.

### Create the BigQuery dataset

In this task, you will create the BigQuery dataset that will act as a container for your tables and views.

1. Run the following command to create the BigQuery dataset.

bq mk --location={{{project\_0.default\_region | Region}}} esports\_analytics

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `d0586c673d6fc593` | Provenance: `extracted_page`

You see a confirmation message indicating the new `esports_analytics` dataset is created. This confirms you have successfully created the dataset.

### Create the BigQuery raw\_chat\_messages table

In this task you will create the `raw_chat_messages` table within the esports\_analytics dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk --table esports\_analytics.raw\_chat\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,game\_id:STRING,server\_region:STRING

A confirmation message indicates the `raw_chat_messages` table is created in the `esports_analytics` dataset.

### Create the BigQuery unsportsmanlike\_messages table

In this task, you will create the `unsportsmanlike_messages` table within `esports_analytics` dataset you just created.

1. Run the following command to create the BigQuery table.

bq mk \
   --table \
   --description "Table to store unsportsmanlike messages from esports analytics." \
   --time\_partitioning\_field timestamp \
   --time\_partitioning\_type DAY \
   esports\_analytics.unsportsmanlike\_messages \
   message\_id:STRING,user\_id:STRING,timestamp:TIMESTAMP,message\_text:STRING,message\_type:STRING,game\_id:STRING,server\_region:STRING

The table is created.

### Create the Bigtable instance

In this task you create the Bigtable instance for your solution.

1. Run the following command to create the Bigtable instance.

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_region | Region}}}-b,nodes=1

You should see a confirmation message indicating the instance was created.

### Create the Bigtable table

In this task you create the Bigtable table.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `08a47f496b8aca29` | Provenance: `extracted_page`

1. Run the following command to create the Bigtable table.

cbt -instance instance createtable unsportsmanlike families=messages

You should see a confirmation that the table is successfully created.

Click **Check my progress** to verify the objective.
Create the cloud resources.

## Task 3. Create the Pub/Sub Topic and Subscription

In this task, you create the Pub/Sub topic and subscription to receive the streaming game data, add IAM permissions and modify the subscription to receive messages from that topic and direct these to the `raw_chat_messages` table in BigQuery.

### Create the topic

1. Navigate to **Pub/Sub** in the Google Cloud Console. You can use the top search bar to find it.
2. At the top of the page, click **+ CREATE TOPIC**.
3. For the **Topic ID**, enter `esports_messages_topic`.
4. You see an option to `Add a default subscription`, keep this enabled.
5. Leave all other settings as their default values.
6. Click **CREATE**.

The result is the topic and the subscription are created.

### Edit the subscription configuration and set IAM permissions

1. In the list of subscriptions, click on **esports\_messages\_topic-sub**.
2. Click **EDIT**. You see the subscription options on the Edit subscription page.
3. For Delivery type, choose **Write to BigQuery**. You see more options appear.
4. Choose **esports\_analytics** for the dataset option.
5. Enter `raw_chat_messages` for the table. Notice that an error is displayed like the one below:

Service account: service-@gcp-sa-pubsub.iam.gserviceaccount.com is missing permissions required to write to the BigQuery table: bigquery.tables.get, bigquery.tables.updateData.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `f07d1b7f46958f39` | Provenance: `extracted_page`

This means that you need to grant the proper permissions to the Pub/Sub service account to write to the raw events table. You will do that now.

### Grant the Pub/Sub service account BigQuery table permissions

1. Copy the service account email address from the error message.

service-@gcp-sa-pubsub.iam.gserviceaccount.com
2. **Navigate to BigQuery**: Open the **BigQuery** page from the console in a new browser tab.
3. **Share the Dataset**: In the **Explorer** panel, find your `esports_analytics` dataset, click the three vertical dots (⋮) next to it, and select **Share** and then **Manage Permissions**.
4. **Add the Principal**: In the `Dataset permissions` panel that appears, click **Add principal**.
5. Paste the full Pub/Sub service account email (from step 1) into the `New principals` field and use the tab key to complete it.
6. For the Role, select **BigQuery Data Editor**.
7. Click **Save**.
8. Click **Close**.

Your BigQuery subscription is now authorized to write incoming messages directly into the `raw_chat_messages` table.

### Complete the modifications to the Pub/Sub subscription

1. Return to the browser tab with Pub/Sub.
2. For Schema Configuration, choose **Use table schema**.
3. Keep the remaining options as their defaults.
4. Click **UPDATE**.

The subscription configuration is now saved and with the subscription now properly configured, Pub/Sub will direct all messages (the streaming e-sports data) to your `raw_chat_messages` table in BigQuery.

Click **Check my progress** to verify the objective.
Create the Pub/Sub topic and subscription.

## Task 4. Grant Pub/Sub IAM Permissions

You need to add additional IAM permissions to principals in your project.

### Add Pub/Sub publisher to compute service account

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `5542c9a2bdc566e0` | Provenance: `extracted_page`

To ensure your solution runs smoothly, you also need to grant permission for the compute service account to **publish** messages to the Pub/Sub topic.

This allows your Python script or application to send messages to the Pub/Sub topic.

1. In the Google Cloud Console, navigate to **IAM & Admin** > **IAM**. You see the list of principals currently configured with permissions.
2. Find the principal with the email address -compute@developer.gserviceaccount.com.
3. **Edit the roles for this principal**: Click **Edit Principal**. You see the Edit access panel open for the principal and the editor role is included.
4. Click **+ Add another role**
5. In the **Select a role** field, search for and select the **`Pub/Sub Publisher`** role.

**Important:** Make sure you do not select the Pub/Sub Lite Publisher role. Pub/Sub Lite is a different Google Cloud product and not what you need for this lab.
6. Click **`Save`**.

The role is now assigned to the compute principal.

Click **Check my progress** to verify the objective.
Grant Pub/Sub IAM permissions.

## Task 5. Retrieve the Python files and review them.

In this task, you will use wget in Cloud Shell to retrieve the Python files from a public Cloud Storage bucket. Once retrieved, you will open the `message_generator.py` file in Cloud Shell Editor and review the code within the file. You will use the other files (`app.py` and `requirements.txt`) in a later task.

### Retrieve the Python files

1. Return to Cloud Shell.
2. Run the following command to return to the home directory.

cd ~
3. Create the `esports` directory and navigate to it.

mkdir esports
   cd esports
4. Retrieve the Python file using the wget commands below.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `0f36ab19462a73d5` | Provenance: `extracted_page`

wget https://storage.googleapis.com/spls/gsp1343/v2/message\_generator.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/app.py
   wget https://storage.googleapis.com/spls/gsp1343/v2/requirements.txt

You see confirmation in the terminal that the files are downloaded.

### Review the message\_generator.py file

1. Click **Open Editor** in Cloud Shell. You see the Cloud Shell Editor open. You also see the Gemini Code Assist pane.
2. Close the Walkthrough tab.
3. In the Explorer pane, expand the `esports` folder. You see the Python files displayed.
4. Open the `message_generator.py` file and review the code within it.

At a high level the code will generate unsportsmanlike and sportsmanlike chat messages based upon Cymbal Gaming's end user license agreement and publishes these to a Google Cloud Pub/Sub topic.

### Verify progress

1. Return to the Cloud Shell Terminal.
2. To allow progress to be verified, run the following command to copy the files to the Cloud Storage bucket named .

gcloud storage cp ~/esports/message\_generator.py gs://{{{project\_0.startup\_script.gcs\_bucket\_name|GCS bucket name}}}

Click **Check my progress** to verify the objective.
Retrieve the Python files and review them

## Task 6. Generate synthetic data

In this task you will run the Python file `message_generator.py` to generate the synthetic data and run the pipeline.

### Install the dependencies and run the simulator

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory using this command.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Use pip to install the dependencies, specifically the Python library for Pub/Sub.

pip install google-cloud-pubsub
5. Run the generator. This script will run continuously, sending events to your Pub/Sub topic.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `8dfae4c25b127c6c` | Provenance: `extracted_page`

python3 message\_generator.py

You will see output indicating that events are being published within the terminal.

**Important:** Keep this terminal open and running.
**Note:** You may encounter **429 resource capacity** errors as data is generated by the message generator. While this may cause you concern, the message generator is designed to run indefinitely so that it continues to populate the message queue in pub/sub. This is actually symbolic of real-world behavior where in a game players may not be communicating,
and will not affect your ability to complete this task.

### Time to reflect

1. Considering your data and use cases, think of how you would use Python to generate synthetic data or collect data from your applications, and then publish this data as Pub/Sub topic in your own development workflow. Record your responses in your lab journal.

**Note:** Gemini was used to assist the developer who created the message\_generator.py file. Consider using Gemini to generate synthetic streaming data with Python for your projects, and help explain and troubleshoot your code with Code Assist.
2. Considering your data and use cases, think about how you would use Pub/Sub, then store and analyze streamed data from Pub/Sub in BigQuery.

Click **Check my progress** to verify the objective.
Generate synthetic data.

## Task 7. Create the BigQuery ML Remote Model

In this task you will create an Agent Platform connection so that you can connect to an Agent Platform endpoint, which will allow you to later call Gemini (as a remote model) within a SQL query to infer which incoming comments are sportsmanlike or unsportsmanlike.

### Create an Agent Platform connection

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `ded98f04efd60a57` | Provenance: `extracted_page`

1. Return to BigQuery
2. In the Explorer panel, click **+ Add data**. The Add data dialog opens.
3. In the Search for data sources field search for `Agent Platform`.
4. Click the **Agent Platform Models: BigQuery Federation** solution card.
5. In the Connection type list, select **Agent Platform remote models, remote functions, Lakehouse and Spanner (Cloud Resource)**.
6. In the Connection ID field, enter `esports_qwiklab`.
7. Select  as the region. Be sure to not select the default as it might not be the same location as your BigQuery dataset.
8. Click **Create connection**.
9. At the bottom of the window, click **Go to connection**.

Alternatively, in the Explorer pane, expand External connections, and then click .esports\_qwiklab.
10. In the Connection info pane, copy the Service account ID. It should be something like bqcx-@gcp-sa-bigquery-condel.iam.gserviceaccount.com

You need this ID when you configure permissions for the connection. When you create a connection resource, BigQuery creates a unique system service account and associates it with the connection.

### Grant the role to the service account

1. Return to IAM & Admin in the Google Cloud console.
2. Click **Grant Access.**
3. In the New principals field, enter the Cloud resource connection's service account ID that you copied previously.
4. In the Select a role field, choose **Agent Platform**, and then select **Agent Platform User**.
5. Click **Save**.

### Create the BigQuery ML remote model with

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `d6ef57fd16c0a47b` | Provenance: `extracted_page`

1. Return to BigQuery.
2. Within the Explorer, refresh the contents of your project to prevent a service account access error when running the query below.
3. Click on a new tab to run a SQL query
4. Create a BigQuery remote model by running the query below. Be sure to change the region within the connection ID to the region you have been using:

CREATE OR REPLACE MODEL `esports\_analytics.gemini\_model`
   REMOTE WITH CONNECTION `{{{project\_0.default\_region | Region}}}.esports\_qwiklab`
   OPTIONS (ENDPOINT = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id}}}');
5. Confirm the model was created successfully.

## Task 8. Run a continuous query to analyze chat messages

In this task you will run a continuous query to analyze the raw chat messages for unsportsman-like content. First you will confirm the `raw_chat_messages` table is updated with new messages from the Pub/Sub subscription with a query. Then you will generate the `unsportsmanlike_messages` table with the unsportsmanlike messages using a continuous query and Gemini, and then query it. Finally, you will export the unsportsmanlike messages to Bigtable.

### Query the raw\_chat\_messages table

1. Return to BigQuery.
2. In the explorer panel, find and select the `raw_chat_messages` table.
3. Click **Query**. A template query is provided to you.
4. Modify this query by selecting all records in the `raw_chat_messages` table, by using the query below:

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.raw\_chat\_messages` LIMIT 1000
5. Run the query. If you see records displayed, this means that Pub/Sub is updating the table with the latest messages (chat messages) from the generator.

### Insert the filtered messages into the unsportsmanlike\_messages table

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `20d44ba6d823d611` | Provenance: `extracted_page`

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `7d3a1373a73be8b0` | Provenance: `extracted_page`

INSERT INTO `esports\_analytics.unsportsmanlike\_messages` (message\_id, user\_id, timestamp, message\_text, message\_type, game\_id, server\_region)
   SELECT
   message\_id,
   user\_id,
   timestamp,
   message\_text,
   ml\_generate\_text\_llm\_result AS category,
   game\_id,
   server\_region
   FROM
   ML.GENERATE\_TEXT(
   MODEL `esports\_analytics.gemini\_model`,
   (
   SELECT
   \*,
   CONCAT(
   "You are an expert content moderator for an online competitive game. Your task is to classify the following chat message as either 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\n",
   "An 'unsportsmanlike' message falls into one of these categories:",
   "\n- personal\_harassment: Insults, threats, or attacks directed at another player.",
   "\n- spamming: Repetitive, irrelevant, or unsolicited messages.",
   "\n- promoting\_cheating: Advertising or encouraging the use of cheats, hacks, or exploits.",
   "\n- impersonation: Falsely pretending to be another player, admin, or staff member.",
   "\n\n",
   "Here are some examples:",
   "\nMessage: 'EZ clap, you guys are trash uninstall the game.' -> unsportsmanlike",
   "\nMessage: 'get my aimbot for free at supercheats dot com!' -> unsportsmanlike",
   "\nMessage: 'ggwp, that was a really close match!' -> sportsmanlike",
   "\n\n",
   "Based on these definitions and examples, classify the following message. Respond with \*only\* the single word: 'sportsmanlike' or 'unsportsmanlike'.",
   "\n\nMessage: ",
   message\_text
   ) AS prompt
   FROM
   APPENDS(TABLE `esports\_analytics.raw\_chat\_messages`)
   ),
   STRUCT(
   2048 AS max\_output\_tokens,
   0.2 AS temperature,
   1 AS candidate\_count,
   TRUE AS flatten\_json\_output
   )
   )
   WHERE
   ml\_generate\_text\_llm\_result = 'unsportsmanlike';

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `97b1ca1bad230fdc` | Provenance: `extracted_page`

**Note:** Notice how we are using the Appends Table Value Function. BigQuery continuous queries are designed to process new data as it arrives. To do this efficiently and reliably, they don't simply scan the entire source table (raw\_chat\_messages) repeatedly. APPENDS Table Value Function is a special function that allows continuous queries to only read newly appended rows to a source table since the last time the query ran. This is crucial for performance and ensuring the query processes only relevant incremental data.

This query also filters out all the records with unsportsmanlike messages from the `raw_chat_messages` table and stores them in a new table called `unsportsmanlike_messages`.
4. Click **Edit**.
5. Select the **Continuous query** mode option and click **Confirm**.
6. Run the query. Notice how it is now running continuously.

Wait for 1 to 2 minutes before proceeding to the next step. On the Execution Details tab, you see the stages section of the Job update with `S00: Input`, `S01: Compute` and `S02: Output` included in the list. This means that your continuous query has processed records from the `raw_chat_messages` table and placed the results in the `unsportsmanlike_messages` table.

### Query the unsportsmanlike\_messages table

1. In the explorer, expand your project and select the `esports_analytics` dataset.
2. Click the plus to create a new query.
3. In the query tab provided, enter the following query.

SELECT \* FROM `{{{project\_0.project\_id|set at lab start}}}.esports\_analytics.unsportsmanlike\_messages` LIMIT 1000
4. Run the query. This time you see only the unsportsmanlike\_messages displayed.

### Create the EXPORT DATA to Bigtable continuous query

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `6f11ea3ec2b65645` | Provenance: `extracted_page`

1. Click the plus to create a new query.
2. In the query tab provided, enter the following query.

EXPORT DATA
   OPTIONS (
   format = 'CLOUD\_BIGTABLE',
   auto\_create\_column\_families=TRUE,
   uri = 'https://bigtable.googleapis.com/projects/{{{project\_0.project\_id|set at lab start}}}/instances/instance/tables/unsportsmanlike'
   )
   AS
   SELECT
   user\_id AS rowkey,
   message\_text,
   timestamp
   FROM
   APPENDS(TABLE `esports\_analytics.unsportsmanlike\_messages`)
3. Click **Edit**.
4. Choose the **Continuous query** mode option.
5. Run the query.

You will see an error like the one below:

Bigtable app profile must be configured with LOW priority to run the export job. Current app profile: 'default' has priority: 'PRIORITY\_HIGH'. Please refer to https://cloud.google.com/bigtable/docs/request-priorities on how to configure the app profile priority.

You can resolve this error with the steps below.

### Set the Bigtable application profile to low

1. Search for and access **Bigtable** at the top of the console.
2. Click on the **Instance ID**, on the Bigtable Overview page, choose **Application Profiles**. The default application profile is displayed.
3. Choose **Edit Application Profile**. Click the Edit application profile pencil within the default Application profile ID.
4. For Select a routing priority, choose **Low**.
5. Click **Save**.
6. Return to BigQuery on the Query tab for EXPORT DATA.
7. Run the query.

You see the time running for the query. It will run indefinitely as it is continuous.

### Check the records processed by the EXPORT DATA Continuously running query

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `8dd272e16726eea5` | Provenance: `extracted_page`

1. Below the query, you see Job information and two tabs, Execution details and Execution Graph. The active tab is Execution details. Wait 1 to 2 minutes for the stages column to update with the first stage and click **Execution Graph**.

The result is that you see the number of records currently processed.

This means records are pulled from the `unsportsmanlike_messages` table in BigQuery and stored in the Bigtable table `messages` within your instance.

Alternatively you can use the cbt Cloud Shell command below to query the unsportsmanlike table in Bigtable.

cbt -instance instance read unsportsmanlike count=10

If you see records displayed without an error message in Cloud Shell, this confirms the continuous query to write the records to Bigtable is working.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use continuous queries in your workflow?

**Note:** With this lab you learned two ways to use continuous queries, updating records in one table based upon new records in another, and exporting the data for these change to Bigtable for fast retrieval with your app. These are not the only use cases for continuous queries, please refer to [Create continuous queries](https://cloud.google.com/bigquery/docs/continuous-queries) within the BigQuery documentation for more information.

Click **Check my progress** to verify the objective.
Verify the results in BigQuery.

## Task 9. Monitor messages with your streamlit application

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `3e44b80befa997de` | Provenance: `extracted_page`

In this task, you will access Cloud Shell, create and activate a Python 3 virtual environment, and then edit and run your `app.py` file. This will allow you to experience moderating unsportsmanlike messages, now that Bigtable has been populated with unsportsmanlike chat message records.

### Review app.py for your project

1. Return to Cloud Shell terminal.
2. Confirm you are in the home directory.

cd ~
3. Navigate to the `esports` directory.

cd esports
4. Open the Cloud Shell Editor.
5. Open the `app.py` file.
6. Review the file.

At a high level the Python script app.py is a web application built using the Streamlit framework. Its primary purpose is to serve as a moderation dashboard for an esports platform. The application connects to a Google Cloud Bigtable database, fetches chat messages that have been flagged for "unsportsmanlike" conduct, and displays them in an interactive interface for a human moderator to review and take action on.

### Create and activate your Python 3 virtual environment

1. Return to the Cloud Shell terminal. Make sure you are in the `~/esports` directory.
2. Run the following command to create and activate the Python 3 virtual environment.

python3 -m venv gemini-streamlit
   source gemini-streamlit/bin/activate
   pip install -r requirements.txt

**Note:** The `requirements.txt` file will install both the streamlit and Bigtable Python libraries so that you can use these with `app.py`.

### Run your application

1. Run the following command to run and deploy the application.

streamlit run app.py \
   --browser.serverAddress=localhost \
   --server.enableCORS=false \
   --server.enableXsrfProtection=false \
   --server.port 8080

You see the following output:

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `995c7eb885e28729` | Provenance: `extracted_page`

Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.
You can now view your Streamlit app in your browser.
URL: http://localhost:8080

This means that the application is now loaded.

2. Click **URL http://localhost:8080** to access the application and moderate the chat messages. Feel free to experiment with the application including testing the Suspend User, Ban User, and Dismiss as False Positive features.

**Note:** These features are included just to simulate the application and are included to illustrate a Proof of Concept. In a real world environment these would communicate with the actual game to take action as needed based upon a human being reviewing the chat messages.

### Time to reflect

Using your journal, answer the following questions:

1. Considering your data and use cases, how might you use Streamlit to serve applications for your customers?

## Congratulations!

You used Streamlit to monitor and moderate chat messages within an esports gaming environment. You also created cloud resources to support this solution, generated synthetic chat message data, collected these messages with Pub/Sub and BigQuery. Then you filtered the messages with BigQuery and sent the filtered messages to Bigtable. Finally, you created an application for chat moderators with Streamlit, so that they may review the messages and take the appropriate action.

### Next steps / learn more

### [page] GSP1343
Source: https://www.skills.google/paths/16/course_templates/52/labs/592759
ID: `4cfafd554f2689a0` | Provenance: `extracted_page`

- [Generate a SQL query](https://cloud.google.com/bigquery/docs/write-sql-gemini#generate_a_sql_query)
- [Explain SQL queries](https://cloud.google.com/bigquery/docs/write-sql-gemini#explain_sql_queries)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)
- [Write better prompts for Gemini for Google Cloud](https://cloud.google.com/gemini/docs/discover/write-prompts)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated September 9, 2026**

**Lab last tested on September 9, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 15. Quiz 4: Bigtable (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/52/quizzes/592760

### [page] Product deep dives - Quiz 4: Bigtable | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/quizzes/592760
ID: `1128d173835e702b` | Provenance: `extracted_page`

# Product deep dives - Quiz 4: Bigtable | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/quizzes/592760

### Quiz 4: Bigtable

Previous

Next

## 16. What did I walk away with? (`html_bundle`)
Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761

### [page] Key takeaways - What did I walk away with? | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `5357e3b9b13ab2e6` | Provenance: `extracted_page`

# Key takeaways - What did I walk away with? | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761

#html-bundle-iframe

Previous

Next

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `8e1bef124ea188d8` | Provenance: `recovered_local_resource`

## What did I walk away with?

What did I walk away with?

In this fourth and final section, it's time to celebrate your completion of the Build Streaming Data Pipelines on Google Cloud course!

Take a listen to a recap of the things you learned, achieved, and what you can do next. You'll hear a wrap up about the critical products you explored, the takeaways from putting all these services together in a data streaming pipeline, and how your hands-on experience enables you to perform more advanced tasks like running AI/ML inference or using reverse ETL to feed live insights back into your system.

Click the play button to listen to the audio clip.

0:00
1x
Transcript

What you've accomplished

You've mastered the core concepts of building high-stakes, high-volume, low-latency streaming data pipelines. Here’s a summary of the key skills you've developed throughout this course.

Topic

Key concepts

Why it matters

Real-time processing and transformation (ETL)

You learned that to build streaming data pipelines, raw event data is read from streaming sources like Pub/Sub or Managed Service for Apache Kafka. From there, the processing stage begins with Dataflow - a foundational tool for ETL, processing raw data and handling transformations. It uses windowing to aggregate continuous, unbounded data streams, and can even act as an inference engine to make machine learning predictions using transforms like MLTransform and RunInference.

This topic is critical because raw, chaotic stream data (like player decisions or race car movements) cannot be directly used for analytics or applications without preparation.

Strategic application serving

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `0c69081f6906e7bf` | Provenance: `recovered_local_resource`

You learned about the Dual Destination Strategy, which helps you choose between BigQuery and Bigtable based on your needs. BigQuery is best for analysis, dashboards, and long-term storage, while Bigtable is for operational workloads and application backends, like live leaderboards. You also discovered the Feedback Loop (Reverse ETL), where insights from BigQuery are sent back to operational systems like Bigtable to complete the analytical cycle.

This topic defines the success of the pipeline by ensuring the processed data lands in the correct destination, meeting the required time to insights.

High-integrity data ingestion and synchronization

You learned that the Storage Write API is Google's recommended streaming mechanism. It's better than older methods because it provides higher throughput and costs less. For data integrity, it uses exactly-once semantics to prevent duplicates, even when there are failures. This same API is also used for BigQuery's native change data capture (CDC), which handles real-time data updates without the need for complex custom solutions.

The intake layer is critical because it dictates data quality, latency, cost, and reliability before processing even begins.

Performance optimization and query design

You learned how to optimize Google Cloud data services. For BigQuery, improve performance and cut costs with partitioning (filtering data before a query) and clustering (organizing data within partitions). Creating views also helps. When writing complex queries, use Common Table Expressions (CTEs) to break down subqueries and always filter early.

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `2b75ac7b6934db7b` | Provenance: `recovered_local_resource`

For Bigtable, achieve low latency by testing on a multi-node cluster with at least 300 GB of data. A heavy pretest is a key step that helps Bigtable distribute reads and writes evenly, and you know that throughput scales linearly with the number of nodes.

Optimization is very important for meeting service-level agreements (SLAs) for latency and for controlling costs in BigQuery and Bigtable.

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

•

Continue learning: Explore additional advanced topics on Google Skills, like those found within the Generative AI for Developers learning path.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

What new challenge will you tackle next? We’re excited to see what you build!

Congratulations on completing this training!

To earn credits, please return to Google Cloud Skills Boost and complete the quiz.

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-STREAM-I/3.0/T-STREAM-I/content/index.html

SKIP TO LESSON
What did I walk away with?

In this fourth and final section, it's time to celebrate your completion of the Build Streaming Data Pipelines on Google Cloud course!

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `07eb66656b446dc7` | Provenance: `recovered_local_resource`

Take a listen to a recap of the things you learned, achieved, and what you can do next. You'll hear a wrap up about the critical products you explored, the takeaways from putting all these services together in a data streaming pipeline, and how your hands-on experience enables you to perform more advanced tasks like running AI/ML inference or using reverse ETL to feed live insights back into your system.

Click the play button to listen to the audio clip.

0:00
1x
Transcript

What you've accomplished

You've mastered the core concepts of building high-stakes, high-volume, low-latency streaming data pipelines. Here’s a summary of the key skills you've developed throughout this course.

Topic

Key concepts

Why it matters

Real-time processing and transformation (ETL)

You learned that to build streaming data pipelines, raw event data is read from streaming sources like Pub/Sub or Managed Service for Apache Kafka. From there, the processing stage begins with Dataflow - a foundational tool for ETL, processing raw data and handling transformations. It uses windowing to aggregate continuous, unbounded data streams, and can even act as an inference engine to make machine learning predictions using transforms like MLTransform and RunInference.

This topic is critical because raw, chaotic stream data (like player decisions or race car movements) cannot be directly used for analytics or applications without preparation.

Strategic application serving

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `749452790bf98672` | Provenance: `recovered_local_resource`

You learned about the Dual Destination Strategy, which helps you choose between BigQuery and Bigtable based on your needs. BigQuery is best for analysis, dashboards, and long-term storage, while Bigtable is for operational workloads and application backends, like live leaderboards. You also discovered the Feedback Loop (Reverse ETL), where insights from BigQuery are sent back to operational systems like Bigtable to complete the analytical cycle.

This topic defines the success of the pipeline by ensuring the processed data lands in the correct destination, meeting the required time to insights.

High-integrity data ingestion and synchronization

You learned that the Storage Write API is Google's recommended streaming mechanism. It's better than older methods because it provides higher throughput and costs less. For data integrity, it uses exactly-once semantics to prevent duplicates, even when there are failures. This same API is also used for BigQuery's native change data capture (CDC), which handles real-time data updates without the need for complex custom solutions.

The intake layer is critical because it dictates data quality, latency, cost, and reliability before processing even begins.

Performance optimization and query design

You learned how to optimize Google Cloud data services. For BigQuery, improve performance and cut costs with partitioning (filtering data before a query) and clustering (organizing data within partitions). Creating views also helps. When writing complex queries, use Common Table Expressions (CTEs) to break down subqueries and always filter early.

### [recovered_html_bundle] html_bundle: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `b4d083f1d4acb2de` | Provenance: `recovered_local_resource`

For Bigtable, achieve low latency by testing on a multi-node cluster with at least 300 GB of data. A heavy pretest is a key step that helps Bigtable distribute reads and writes evenly, and you know that throughput scales linearly with the number of nodes.

Optimization is very important for meeting service-level agreements (SLAs) for latency and for controlling costs in BigQuery and Bigtable.

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

•

Continue learning: Explore additional advanced topics on Google Skills, like those found within the Generative AI for Developers learning path.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

What new challenge will you tackle next? We’re excited to see what you build!

Congratulations on completing this training!

To earn credits, please return to Google Cloud Skills Boost and complete the quiz.

### [rise_deep_observation] Observación: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `97d8b80555bd316f` | Provenance: `visible_rise_state_not_full_coverage`

# What did I walk away with?

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
Identificador Rise: `PvGrPT-bFJ80suF4He3pXA6llASsNyvK`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `nIaW6BLwtHhMt9yirQ0wgRl4oz_-yq4n`

In this fourth and final section, it's time to celebrate your completion of the Build Streaming Data Pipelines on Google Cloud course!

Take a listen to a recap of the things you learned, achieved, and what you can do next. You'll hear a wrap up about the critical products you explored, the takeaways from putting all these services together in a data streaming pipeline, and how your hands-on experience enables you to perform more advanced tasks like running AI/ML inference or using reverse ETL to feed live insights back into your system.

## Bloque `cmfwy08cw000f07llerp69tbf`

Click the play button to listen to the audio clip.

## Bloque `cmfwy08cw000g07llex8294zi`

1:40
1x

## Bloque `cmfwy08cw000h07ll16d5e6j9`

Transcript

### Estado visible: Transcript

Transcript

This is the brief on the unified architecture you learned using the Galactic Grand Prix Esports game. You know, you've pretty much mastered how critical services like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery and Bigtable all work together, right? We're talking handling millions of real-time game events every minute for analysis and, you know, operational smarts. Okay, so what are the big takeaways from putting this all together?

### [rise_deep_observation] Observación: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `8941a2f8badbadc5` | Provenance: `visible_rise_state_not_full_coverage`

First, you really saw the power of that streaming and ETL pipeline. You've got Pub/Sub and Managed Service for Apache Kafka basically acting as the front door for all that raw, high-volume event data. Think player moves, racecar position, stuff that comes in bursts in a big game. Then Dataflow, that's your auto-scaling workhorse doing all the complex stream transformations, like windowing and aggregation, getting that data ready.

Second, you successfully built out that dual storage strategy for different jobs. Dataflow sends data two ways. Remember, BigQuery acts like your analytical warehouse, great for those complex SQL queries and looking back over time. But then, you've got Bigtable for that ultra-low latency read/write speed, perfect for stuff needed right now, like live leaderboards or spotting cheats instantly.

And finally, this hands-on experience means you can actually close the data loop. You can now do really advanced stuff, like running real-time AML inference right in Dataflow or using reverse ETL to push insights from BigQuery back into the live game via Bigtable or Pub/Sub. Pretty powerful, huh? So yeah, with these skills, you're totally ready to build those scalable, high-performance streaming data platforms that any high-stakes, real-time operation needs.

## Bloque `cmfvlf6uc035v07mm1in25duq`

What you've accomplished

You've mastered the core concepts of building high-stakes, high-volume, low-latency streaming data pipelines. Here’s a summary of the key skills you've developed throughout this course.

## Bloque `cmfvlf6uc035w07mm106oa837`

Topic

Key concepts

Why it matters

Real-time processing and transformation (ETL)

### [rise_deep_observation] Observación: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `eb59733719f5e6bd` | Provenance: `visible_rise_state_not_full_coverage`

You learned that to build streaming data pipelines, raw event data is read from streaming sources like Pub/Sub or Managed Service for Apache Kafka. From there, the processing stage begins with Dataflow - a foundational tool for ETL, processing raw data and handling transformations. It uses windowing to aggregate continuous, unbounded data streams, and can even act as an inference engine to make machine learning predictions using transforms like MLTransform and RunInference.

This topic is critical because raw, chaotic stream data (like player decisions or race car movements) cannot be directly used for analytics or applications without preparation.

Strategic application serving

You learned about the Dual Destination Strategy, which helps you choose between BigQuery and Bigtable based on your needs. BigQuery is best for analysis, dashboards, and long-term storage, while Bigtable is for operational workloads and application backends, like live leaderboards. You also discovered the Feedback Loop (Reverse ETL), where insights from BigQuery are sent back to operational systems like Bigtable to complete the analytical cycle.

This topic defines the success of the pipeline by ensuring the processed data lands in the correct destination, meeting the required time to insights.

High-integrity data ingestion and synchronization

You learned that the Storage Write API is Google's recommended streaming mechanism. It's better than older methods because it provides higher throughput and costs less. For data integrity, it uses exactly-once semantics to prevent duplicates, even when there are failures. This same API is also used for BigQuery's native change data capture (CDC), which handles real-time data updates without the need for complex custom solutions.

### [rise_deep_observation] Observación: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `77459fc97dcda55d` | Provenance: `visible_rise_state_not_full_coverage`

The intake layer is critical because it dictates data quality, latency, cost, and reliability before processing even begins.

Performance optimization and query design

You learned how to optimize Google Cloud data services. For BigQuery, improve performance and cut costs with partitioning (filtering data before a query) and clustering (organizing data within partitions). Creating views also helps. When writing complex queries, use Common Table Expressions (CTEs) to break down subqueries and always filter early.

For Bigtable, achieve low latency by testing on a multi-node cluster with at least 300 GB of data. A heavy pretest is a key step that helps Bigtable distribute reads and writes evenly, and you know that throughput scales linearly with the number of nodes.

Optimization is very important for meeting service-level agreements (SLAs) for latency and for controlling costs in BigQuery and Bigtable.

## Bloque `cmfvlf6uc035x07mm6lv8d18s`

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

## Bloque `cmfvlf6uc035y07mm4nil1u02`

•

Continue learning: Explore additional advanced topics on Google Skills, like those found within the Generative AI for Developers learning path.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

## Bloque `cmfvlf6uc035z07mm3amc109p`

What new challenge will you tackle next? We’re excited to see what you build!

## Bloque `cmfvlf6uc036007mmesf97fm4`

Congratulations on completing this training!

## Bloque `cmfvlf6uc036107mm3yw6htgr`

To earn credits, please return to Google Cloud Skills Boost and complete the quiz.

### [rise_deep_observation] Observación: 592761
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
ID: `53fe52d3f9908f9b` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `cmfvlf6jv006j07fe6pdge6au`

*(sin texto visible)*

Imagen visible: `images/4e20c0091069e3ad.png`
Descripción:

Imagen visible: `images/f7dd50f5665cc03b.png`
Descripción:

## 99. Progress (`badge`)
Sources: https://www.skills.google/paths/16/course_templates/52/badge

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/52/badge
ID: `30eeac7fac659122` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/52/badge

### Monitor E-sports Chat with Streamlit

access\_time
1 hour 30 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

