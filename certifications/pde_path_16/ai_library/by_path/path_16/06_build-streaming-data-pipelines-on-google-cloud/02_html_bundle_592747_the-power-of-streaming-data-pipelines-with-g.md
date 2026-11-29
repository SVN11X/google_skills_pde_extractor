# The power of streaming data pipelines with Google Cloud products

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `html_bundle_592747` (kind: `html_bundle`, order: 2)
- Chunks: 18 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747

## [page] Streaming use cases and reference architectures - The power of streaming data pipelines with Google Cloud products | Google Skills
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `475474091697fe35` | Provenance: `extracted_page`

# Streaming use cases and reference architectures - The power of streaming data pipelines with Google Cloud products | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [recovered_html_bundle] html_bundle: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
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

## [rise_deep_observation] Observación: 592747
Source: https://www.skills.google/paths/16/course_templates/52/html_bundles/592747
ID: `756652d460e67fbe` | Provenance: `visible_rise_state_not_full_coverage`

Now that you know more about the different use cases and reference architectures for streaming data on Google Cloud, the next step is to explore some of the key products that bring these architectures to life: Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery, and Bigtable.

## Bloque `cmfvmuftx006w08c39mx3dp2y`

*(sin texto visible)*

Imagen visible: `images/70ee5cf3ceccb70d.png`
Descripción:

